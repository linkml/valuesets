"""Protect source codes that differ from display labels, category codes or YAML scalars."""

from pathlib import Path
from runpy import run_path

import pytest
import yaml

from valuesets.generators.modular_rich_generator import ModularRichEnumGenerator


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
    # The harvested example used Blackburn categories as Darwin Core wire values.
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


def test_generated_soil_sentinels(tmp_path):
    module = Path("earth_science/canadian_soil_water.yaml")
    generator = ModularRichEnumGenerator(SCHEMA, tmp_path)
    generator.process_schema_file(SCHEMA / module)
    enums = run_path(str(tmp_path / module.with_suffix(".py")))
    water_table = enums["CanadianSoilWaterTableClass"]
    assert water_table("NO").value == "NO"
    assert water_table("-").value == "-"
    assert enums["CanadianSoilDrainageClass"]("-").value == "-"
