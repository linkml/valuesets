"""Spatial transcriptomics assay and platform access through the public schema."""

from pathlib import Path

import pytest
from linkml_runtime import SchemaView


@pytest.fixture(scope="module")
def schema():
    return SchemaView(str(Path(__file__).resolve().parents[1] / "src/valuesets/schema/valuesets.yaml"))


def test_spatial_transcriptomics_meaning(schema):
    slot = schema.get_slot("sequencing_assay")
    assert slot.range == "SequencingAssayEnum"
    assay = schema.get_enum(slot.range).permissible_values["SPATIAL_TRANSCRIPTOMICS"]
    assert assay.meaning == "EFO:0008994"
    assert schema.expand_curie(assay.meaning) == "http://www.ebi.ac.uk/efo/EFO_0008994"


def test_imaging_system_platforms(schema):
    slot = schema.get_slot("imaging_system_platform")
    assert slot.range == "ImagingSystemPlatformEnum"
    platforms = schema.get_enum(slot.range).permissible_values
    assert {"VISIUM_10X", "NANOSTRING_COSMX", "NANOSTRING_GEOMX"} <= platforms.keys()
