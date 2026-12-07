"""Check the MPPD v3.04 reporting vocabulary through the public schema."""

from pathlib import Path

import pytest
from linkml_runtime import SchemaView


@pytest.fixture(scope="module")
def schema():
    return SchemaView(Path(__file__).resolve().parents[1] / "src/valuesets/schema/valuesets.yaml")


@pytest.mark.parametrize(
    "slot, labels",
    [
        ("respiratory_dosimetry_reporting_level",
         ["individual", "lobe", "respiratory region", "airway generation", "individual airway"]),
        ("inhalation_route_detail", ["nasal", "oral", "oronasal", "endotracheal"]),
        ("airway_path_model_type", ["single-path", "multiple-path"]),
    ],
)
def test_mppd_membership(schema, slot, labels):
    enum = schema.get_enum(schema.get_slot(slot).range)
    assert enum.source == "https://www.ara.com/mppd/"
    assert enum.annotations["source_version"].value == "MPPD v3.04"
    assert {code: pv.title for code, pv in enum.permissible_values.items()} == {
        label.upper().replace(" ", "_").replace("-", "_"): label for label in labels
    }
