"""Check the LinkML snapshots and optionally compare them to downloaded releases."""

import csv
import json
import os
import re
from pathlib import Path
from runpy import run_path

import pytest
from linkml_runtime.utils.schemaview import SchemaView
from rdflib import Graph, Namespace, OWL, RDF, RDFS, URIRef

from valuesets.generators.modular_rich_generator import ModularRichEnumGenerator
from valuesets.utils.mapping_utils import extract_all_mappings


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = SchemaView(str(ROOT / "src/valuesets/schema/data/data_use.yaml"))
FHIR = json.loads((ROOT / "docs/terminology/ValueSet-healthcare-research.json").read_text())
SYSTEM = "http://terminology.hl7.org/CodeSystem/v3-ActReason"
OBO = Namespace("http://purl.obolibrary.org/obo/")
OIO = Namespace("http://www.geneontology.org/formats/oboInOwl#")


def values(name):
    return SCHEMA.get_enum(name).permissible_values


def test_official_shorthands_and_legacy_values():
    for name, official, legacy in [
        ("DataUsePermissionEnum", "GRU HMB DS POA NRES", {"NO_RESTRICTION": "DUO:0000004"}),
        ("DataUseModifierEnum", "RS NMDS GSO NPUNCU PUB COL IRB GS MOR TS US PS IS RTN CC NPOA NPU NCU",
         {"NRES": "DUO:0000004", "NPO": "DUO:0000045"}),
    ]:
        pvs = values(name)
        assert {key for key, pv in pvs.items() if not pv.deprecated} == set(official.split())
        assert {key: pv.meaning for key, pv in pvs.items() if pv.deprecated} == legacy
    assert SCHEMA.expand_curie(values("DataUseModifierEnum")["NPOA"].meaning) == str(OBO.DUO_00000044)


def test_generated_legacy_and_canonical_values(tmp_path):
    schema_dir = ROOT / "src/valuesets/schema"
    generator = ModularRichEnumGenerator(schema_dir, tmp_path)
    generator.process_schema_file(schema_dir / "data/data_use.yaml")
    module = run_path(str(tmp_path / "data/data_use.py"))
    permission = module["DataUsePermissionEnum"]
    modifier = module["DataUseModifierEnum"]
    assert permission.from_meaning(permission("NO_RESTRICTION").get_meaning()) is permission.NRES
    assert permission.from_meaning(modifier("NRES").get_meaning()) is permission.NRES
    assert modifier.from_meaning(modifier("NPO").get_meaning()) is modifier.NPU
    assert module["Hl7ResearchPurposeEnum"]("BIORCH").value == "BIORCH"


def test_research_purpose_mappings():
    hl7 = values("Hl7ResearchPurposeEnum")
    duo = {pv.meaning for pv in values("DuoResearchPurposeEnum").values()}
    assert len(duo) == 10
    assert set(hl7) == set("HRESCH BIORCH CLINTRCH CLINTRCHPC CLINTRCHNPC PRECLINTRCH DSRCH POARCH TRANSRCH".split())
    mappings = {
        (key, predicate, target)
        for key, pv in hl7.items()
        for target, predicate, _ in extract_all_mappings(pv, include_meaning=False)
    }
    assert mappings == {
        ("BIORCH", "skos:closeMatch", "DUO:0000037"),
        ("DSRCH", "skos:closeMatch", "DUO:0000040"),
        ("POARCH", "skos:closeMatch", "DUO:0000033"),
    }
    assert all(target in duo for _, _, target in mappings)
    include, = FHIR["compose"]["include"]
    enum = SCHEMA.get_enum("Hl7ResearchPurposeEnum")
    assert include["system"] == enum.code_set == SYSTEM
    assert include["version"] == enum.code_set_version == "3.1.0"
    assert include["filter"] == [{"property": "concept", "op": "is-a", "value": "HRESCH"}]
    for code, pv in hl7.items():
        assert SCHEMA.expand_curie(pv.meaning) == f"{SYSTEM}#{code}"


def test_meanings_use_declared_prefixes():
    for enum in SCHEMA.schema.enums.values():
        for pv in enum.permissible_values.values():
            prefix, local_id = pv.meaning.split(":")
            assert prefix in SCHEMA.schema.prefixes
            if prefix == "DUO":
                assert re.fullmatch(r"[0-9]{7}|00000044", local_id)
            else:
                assert prefix == "ActReason" and local_id == pv.text


@pytest.fixture
def release_dir():
    path = os.getenv("VALUESETS_RELEASE_DIR")
    if not path:
        pytest.skip("Set VALUESETS_RELEASE_DIR as described in docs/how-to-guides/data-use.md")
    return Path(path)


def test_tagged_duo_classes(release_dir):
    graph = Graph().parse(release_dir / "duo.owl")
    with (release_dir / "duo.csv").open() as stream:
        rows = {row["shorthand"]: row for row in csv.DictReader(stream) if row["shorthand"]}
    shorthands = set()
    for name, root in [
        ("DataUsePermissionEnum", OBO.DUO_0000001),
        ("DataUseModifierEnum", OBO.DUO_0000017),
        ("DuoResearchPurposeEnum", OBO.OBI_0000066),
    ]:
        members = {URIRef(SCHEMA.expand_curie(pv.meaning)): key
                   for key, pv in values(name).items() if not pv.deprecated}
        descendants = {s for s in graph.subjects(RDFS.subClassOf * "+", root)
                       if str(s).startswith(str(OBO) + "DUO_") and (s, RDF.type, OWL.Class) in graph}
        assert members.keys() == descendants
        for subject, key in members.items():
            assert values(name)[key].title == str(graph.value(subject, RDFS.label))
            if root != OBO.OBI_0000066:
                assert str(graph.value(subject, OIO.shorthand)) == key
                assert rows[key]["label"] == values(name)[key].title
                assert rows[key]["id"] == str(graph.value(subject, OIO.id))
                assert rows[key]["id"] == ("DUO:0000044" if key == "NPOA" else values(name)[key].meaning)
                shorthands.add(key)
    assert shorthands == rows.keys()


def test_expand_published_hl7_hierarchy(release_dir):
    system = json.loads((release_dir / "CodeSystem-v3-ActReason.json").read_text())
    purpose = json.loads((release_dir / "ValueSet-v3-PurposeOfUse.json").read_text())
    include, = FHIR["compose"]["include"]
    assert (system["url"], system["version"]) == (include["system"], include["version"])
    assert system["content"] == "complete" and system["hierarchyMeaning"] == "is-a"
    assert purpose["compose"]["include"] == [
        {"system": system["url"], "filter": [{"property": "concept", "op": "is-a", "value": "PurposeOfUse"}]}
    ]
    concepts = {c["code"]: c for c in system["concept"]}
    parents = {
        code: {p["valueCode"] for p in c.get("property", []) if p["code"] == "subsumedBy"}
        for code, c in concepts.items()
    }
    root = include["filter"][0]["value"]
    assert "PurposeOfUse" in parents[root]
    expanded = {root}
    while children := {code for code, ps in parents.items() if ps & expanded} - expanded:
        expanded.update(children)
    snapshot = values("Hl7ResearchPurposeEnum")
    assert expanded == snapshot.keys()
    for code in expanded:
        assert snapshot[code].title == concepts[code]["display"]
        assert snapshot[code].description == concepts[code]["definition"]
        expected_parents = {snapshot[code].is_a} if snapshot[code].is_a else set()
        assert parents[code] & expanded == expected_parents
