"""Resolve exported mapping identifiers using only the SSSOM TSV header."""

import csv
import sys
from functools import partialmethod
from itertools import chain
from pathlib import Path

import yaml
from curies import Converter
from linkml_runtime import SchemaView

from valuesets.generators.sssom_generator import main


def export(input_path, output_path, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["gen-sssom", str(input_path), "-o", str(output_path), "--no-labels"])
    assert main() == 0
    with output_path.open(newline="") as stream:
        header = []
        for line in stream:
            if line.startswith("#"):
                header.append(line[1:])
            else:
                # This first non-comment line contains the column names.
                rows = list(csv.DictReader(chain([line], stream), delimiter="\t"))
                break
        else:
            raise AssertionError("Missing SSSOM column header")
        converter = Converter.from_prefix_map(yaml.safe_load("".join(header))["curie_map"])
    return converter, rows


def test_imported_specimen_and_publication_ids(tmp_path, monkeypatch):
    schema = Path(__file__).resolve().parents[1] / "src/valuesets/schema/valuesets.yaml"
    converter, rows = export(schema, tmp_path / "valuesets.tsv", monkeypatch)
    expected = {
        "SpecimenCollectionMethodEnum.SWAB": "http://purl.obolibrary.org/obo/OBI_0002600",
        "SpecimenTypeEnum.SWEAT": "http://purl.obolibrary.org/obo/OBI_0002509",
        "SpecimenTypeEnum.BLOOD": "http://snomed.info/id/258580003",
        "SpecimenTypeEnum.MUCUS": "http://snomed.info/id/258483004",
        "PublicationType.POSTPRINT": "http://purl.org/coar/version/c_ab4af688f83e57aa",
        "PublicationType.PUBLISHED_VERSION": "http://purl.org/coar/version/c_970fb48d4fbd8a85",
        "COARVersionType.AM": "http://purl.org/coar/version/c_ab4af688f83e57aa",
        "COARVersionType.AO": "http://purl.org/coar/version/c_b1a7d7d4d402bcce",
        "COARVersionType.CVoR": "http://purl.org/coar/version/c_e19f295774971610",
        "COARVersionType.EVoR": "http://purl.org/coar/version/c_dc82b40f9837b551",
        "COARVersionType.NA": "http://purl.org/coar/version/c_be7fb7dd8ff6fe43",
        "COARVersionType.P": "http://purl.org/coar/version/c_fa2ee174bc00049f",
        "COARVersionType.SMUR": "http://purl.org/coar/version/c_71e4c1898caa6e32",
        "COARVersionType.VoR": "http://purl.org/coar/version/c_970fb48d4fbd8a85",
    }
    view = SchemaView(str(schema))
    version_type = view.get_enum(view.get_slot("publication_version").range)
    assert {f"{version_type.name}.{code}" for code in version_type.permissible_values} == {
        name for name in expected if name.startswith("COARVersionType.")
    }
    for name, object_iri in expected.items():
        [row] = [
            row for row in rows
            if row["subject_id"] == f"valuesets:{name}" and row["predicate_id"] == "skos:exactMatch"
        ]
        assert converter.expand(row["subject_id"]) == f"https://w3id.org/valuesets/{name}"
        assert converter.expand(row["object_id"]) == object_iri
    [blood_broader] = [
        row for row in rows
        if row["subject_id"] == "valuesets:SpecimenTypeEnum.BLOOD" and row["predicate_id"] == "skos:broadMatch"
    ]
    assert converter.expand(blood_broader["object_id"]) == "http://purl.obolibrary.org/obo/OBI_0000655"


def test_conflicting_schema_prefixes_in_combined_export(tmp_path, monkeypatch):
    # Simulate a view without injected provenance. Shared schema IDs alone
    # cannot tell which of the two local term bindings an enum used.
    monkeypatch.setattr(
        SchemaView, "imports_closure", partialmethod(SchemaView.imports_closure, inject_metadata=False)
    )
    for name in ("first", "second"):
        module = tmp_path / name
        module.mkdir()
        bindings = {
            "name": f"{name}_prefixes",
            "id": f"https://example.org/{name}/prefixes",
            "prefixes": {"term": f"https://{name}.example/", name: "https://shared.example/"},
        }
        (module / "prefixes.yaml").write_text(yaml.safe_dump(bindings))
        schema = {
            "name": name,
            "id": "https://example.org/shared-id",
            "imports": ["prefixes"],
            "prefixes": {"subject": f"https://example.org/{name}/"},
            "default_prefix": "subject",
            "enums": {name: {"permissible_values": {
                "VALUE": {"meaning": "term:1"}, "SHARED": {"meaning": f"{name}:2"},
            }}},
        }
        (module / "module.yaml").write_text(yaml.safe_dump(schema))
    root = {
        "name": "root",
        "id": "https://example.org/root",
        "imports": ["first/module", "second/module"],
        "prefixes": {"subject": "https://root.example/"},
        "default_prefix": "subject",
    }
    (tmp_path / "root.yaml").write_text(yaml.safe_dump(root))
    converter, rows = export(tmp_path, tmp_path / "combined.tsv", monkeypatch)
    assert {(converter.expand(r["subject_id"]), converter.expand(r["object_id"])) for r in rows} == {
        (subject + f"{name}.{code}", target)
        for name in ("first", "second")
        for subject in (f"https://example.org/{name}/", "https://root.example/")
        for code, target in (("VALUE", f"https://{name}.example/1"), ("SHARED", "https://shared.example/2"))
    }


def test_warn_once_for_unbound_prefixes_and_preserve_iris(tmp_path, monkeypatch, caplog):
    identifiers = {
        "WEB": "https://example.org/already-expanded",
        "URN": "urn:isbn:9780306406157",
        "FIRST": "unknown:1", "SECOND": "unknown:2", "THIRD": "other:1",
        "DECLARED": "term:1",
    }
    schema = {
        "name": "example", "id": "https://example.org/schema", "default_prefix": "s",
        "prefixes": {"s": "https://example.org/subject/", "term": "https://example.org/term/"},
        "enums": {"Example": {"permissible_values": {k: {"meaning": v} for k, v in identifiers.items()}}},
    }
    path = tmp_path / "example.yaml"
    path.write_text(yaml.safe_dump(schema))
    output = tmp_path / "example.tsv"
    converter, rows = export(path, output, monkeypatch)
    assert {r["object_id"] for r in rows} == set(identifiers.values())
    assert converter.expand("term:1") == "https://example.org/term/1"
    assert converter.expand("unknown:1") is None
    assert [m for m in caplog.messages if "undeclared CURIE prefixes" in m] == [
        f"{output} uses undeclared CURIE prefixes: other, unknown"
    ]


def test_nested_import_uses_root_prefix(tmp_path, monkeypatch):
    root = {
        "name": "root", "id": "https://example.org/root", "imports": ["child"],
        "prefixes": {"fixture": tmp_path.as_uri() + "/", "v": "https://v.example/"},
        "default_prefix": "v", "enums": {"Parent": {"permissible_values": {"B": {"meaning": "v:2"}}}},
    }
    child = {
        "name": "child", "id": "https://example.org/child", "imports": ["fixture:bindings"],
        "enums": {"Child": {"permissible_values": {"A": {"meaning": "term:1"}}}},
    }
    bindings = {"name": "bindings", "id": "https://example.org/bindings", "prefixes": {"term": "https://term.example/"}}
    for schema in (root, child, bindings):
        (tmp_path / f"{schema['name']}.yaml").write_text(yaml.safe_dump(schema))
    converter, rows = export(tmp_path / "root.yaml", tmp_path / "root.tsv", monkeypatch)
    assert {(converter.expand(r["subject_id"]), converter.expand(r["object_id"])) for r in rows} == {
        ("https://v.example/Parent.B", "https://v.example/2"),
        ("https://v.example/Child.A", "https://term.example/1"),
    }
