"""Resolve exported mapping identifiers using only the SSSOM TSV header."""

import csv
import sys
from itertools import chain
from pathlib import Path

import yaml
from curies import Converter

from valuesets.generators.sssom_generator import main


def export(input_path, output_path, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["gen-sssom", str(input_path), "-o", str(output_path), "--no-labels"])
    assert main() == 0
    with output_path.open(newline="") as stream:
        header = []
        for line in stream:
            if not line.startswith("#"):
                break
            header.append(line[1:])
        converter = Converter.from_prefix_map(yaml.safe_load("".join(header))["curie_map"])
        rows = list(csv.DictReader(chain([line], stream), delimiter="\t"))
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
    }
    for name, object_iri in expected.items():
        [row] = [row for row in rows if row["subject_id"] == f"valuesets:{name}"]
        assert converter.expand(row["subject_id"]) == f"https://w3id.org/valuesets/{name}"
        assert converter.expand(row["object_id"]) == object_iri
        assert row["predicate_id"] == "skos:exactMatch"


def test_conflicting_schema_prefixes_in_combined_export(tmp_path, monkeypatch):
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
            "id": f"https://example.org/{name}",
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
