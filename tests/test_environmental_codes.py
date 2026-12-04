"""Protect source codes that differ from display labels, category codes or YAML scalars."""

from pathlib import Path

import pytest
import yaml


SCHEMA = Path(__file__).resolve().parents[1] / "src" / "valuesets" / "schema"


def enum_values(module, name):
    with (SCHEMA / module).open() as stream:
        return yaml.safe_load(stream)["enums"][name]["permissible_values"]


def test_darwin_core_codes_and_categories():
    module = "bio/darwin_core_establishment.yaml"
    means = enum_values(module, "DarwinCoreEstablishmentMeans")
    degree = enum_values(module, "DarwinCoreDegreeOfEstablishment")
    assert means["native"]["meaning"] == "dwcem:e001"
    assert degree["native"]["meaning"] == "dwcdoe:d001"
    assert means["introducedAssistedColonisation"]["meaning"] == "dwcem:e004"
    assert degree["widespreadInvasive"]["meaning"] == "dwcdoe:d011"
    assert degree["widespreadInvasive"]["annotations"]["blackburn_category"] == "E"
    assert {pv["annotations"]["blackburn_category"] for pv in degree.values()}.isdisjoint(degree)


@pytest.mark.parametrize(
    "name,codes",
    [
        ("CanadianSoilDrainageClass", {"VR", "R", "W", "MW", "I", "P", "VP", "-"}),
        ("CanadianSoilWaterTableClass", {"YB", "YG", "YN", "YU", "NO", "-"}),
    ],
)
def test_soil_codes_are_literal_strings(name, codes):
    values = enum_values("earth_science/canadian_soil_water.yaml", name)
    assert set(values) == codes
    assert values["-"]["title"] == "Not applicable"
    if "NO" in values:
        assert values["NO"]["title"] == "Never"
