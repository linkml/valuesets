"""Resolve exported mapping identifiers using only the SSSOM TSV header."""

import csv
import sys
from itertools import chain
from pathlib import Path

import yaml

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
        prefixes = yaml.safe_load("".join(header))["curie_map"]
        rows = list(csv.DictReader(chain([line], stream), delimiter="\t"))
    return prefixes, rows


def expand(curie, prefixes):
    prefix, local_id = curie.split(":", 1)
    return prefixes[prefix] + local_id


def test_imported_specimen_and_publication_ids(tmp_path, monkeypatch):
    schema = Path(__file__).resolve().parents[1] / "src/valuesets/schema/valuesets.yaml"
    prefixes, rows = export(schema, tmp_path / "valuesets.tsv", monkeypatch)
    expected = {
        "SpecimenCollectionMethodEnum.SWAB": "http://purl.obolibrary.org/obo/OBI_0002600",
        "SpecimenTypeEnum.SWEAT": "http://purl.obolibrary.org/obo/OBI_0002509",
        "SpecimenTypeEnum.BLOOD": "http://snomed.info/id/258580003",
        "SpecimenTypeEnum.MUCUS": "http://snomed.info/id/258483004",
        "PublicationType.POSTPRINT": "http://purl.org/coar/version/c_ab4af688f83e57aa",
    }
    for name, object_iri in expected.items():
        [row] = [row for row in rows if row["subject_id"] == f"valuesets:{name}"]
        assert expand(row["subject_id"], prefixes) == f"https://w3id.org/valuesets/{name}"
        assert expand(row["object_id"], prefixes) == object_iri
        assert row["predicate_id"] == "skos:exactMatch"


def test_conflicting_schema_prefixes_in_combined_export(tmp_path, monkeypatch):
    for name in ("first", "second"):
        module = tmp_path / name
        module.mkdir()
        bindings = {
            "name": f"{name}_prefixes",
            "id": f"https://example.org/{name}/prefixes",
            "prefixes": {"term": f"https://{name}.example/"},
        }
        (module / "prefixes.yaml").write_text(yaml.safe_dump(bindings))
        schema = {
            "name": name,
            "id": f"https://example.org/{name}",
            "imports": ["prefixes"],
            "prefixes": {"subject": f"https://example.org/{name}/"},
            "default_prefix": "subject",
            "enums": {name: {"permissible_values": {"VALUE": {"meaning": "term:1"}}}},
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
    prefixes, rows = export(tmp_path, tmp_path / "combined.tsv", monkeypatch)
    assert {(expand(r["subject_id"], prefixes), expand(r["object_id"], prefixes)) for r in rows} == {
        (subject + f"{name}.VALUE", f"https://{name}.example/1")
        for name in ("first", "second")
        for subject in (f"https://example.org/{name}/", "https://root.example/")
    }
