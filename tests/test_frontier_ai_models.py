from pathlib import Path

from linkml_runtime import SchemaView


def test_public_frontier_model_families():
    schema = Path(__file__).parents[1] / "src/valuesets/schema/valuesets.yaml"
    values = SchemaView(str(schema)).get_enum("FrontierModelEnum").permissible_values
    for family, version, tiers in [
        ("GPT_6", "6", {"astra", "sol", "luna"}),
        ("GPT_6_1", "6.1", {"terra", "sol"}),
        ("GPT_6_2", "6.2", {"astra", "sol"}),
    ]:
        assert values[family].is_a == "OPENAI"
        children = {code for code, pv in values.items() if pv.is_a == family}
        assert children == {f"gpt-{version}-{tier}" for tier in tiers}
        for code in children:
            annotations = values[code].annotations
            assert annotations["cborg_underlying_model"].value == f"openai/{code}"
            assert annotations["max_input_tokens"].value < annotations["context_window"].value
    assert {"cloud-standard", "gpt-6.1-sol-high-flex", "gemini-3.1-pro"}.isdisjoint(values)
