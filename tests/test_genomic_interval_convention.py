"""Exercise the public coordinate conventions with pinned GFF3 and BED records."""

from pathlib import Path

import pytest
from linkml_runtime import SchemaView

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "tests/data/genomic_intervals"


@pytest.fixture(scope="module")
def conventions():
    schema = SchemaView(str(ROOT / "src/valuesets/schema/valuesets.yaml"))
    slot = schema.get_slot("genomic_interval_convention")
    assert slot.range == "GenomicIntervalConvention"
    values = schema.get_enum(slot.range).permissible_values
    assert set(values) == {"ZERO_BASED_HALF_OPEN", "ONE_BASED_CLOSED"}
    return values


def test_eden_binding_site_round_trip(conventions):
    assert any("gff3.md" in url for url in conventions["ONE_BASED_CLOSED"].see_also)
    features = {}
    for line in (DATA / "canonical.eden.sorted.gff3").read_text().splitlines():
        if not line or line.startswith("#"):
            continue
        chrom, _, kind, start, end, _, _, _, attributes = line.split("\t")
        attrs = dict(pair.split("=", 1) for pair in attributes.strip().split(";"))
        if kind in {"gene", "TF_binding_site"}:
            features[attrs["ID"]] = chrom, kind, int(start), int(end), attrs

    chrom, kind, start, end, attrs = features["tfbs00001"]
    assert (chrom, kind, features[attrs["Parent"]][4]["Name"]) == ("chr1", "TF_binding_site", "EDEN")
    assert (start, end) == (1000, 1012)
    bed_start, bed_end = start - 1, end
    assert f"{chrom} [{start}, {end}]" in {e.value for e in conventions["ONE_BASED_CLOSED"].examples}
    assert f"{chrom} [{bed_start}, {bed_end})" in {e.value for e in conventions["ZERO_BASED_HALF_OPEN"].examples}
    assert (bed_start, bed_end) == (999, 1012)
    assert bed_end - bed_start == end - start + 1 == 13
    assert (bed_start + 1, bed_end) == (start, end)


@pytest.mark.parametrize(("name", "chrom", "start", "end", "span"), [
    ("name1", "chr1", 10, 100, 90),
    ("name4", "chr2", 50, 50, 0),
])
def test_bed_span(conventions, name, chrom, start, end, span):
    assert "https://genome.ucsc.edu/FAQ/FAQformat.html#format1" in conventions["ZERO_BASED_HALF_OPEN"].see_also
    # The upstream BED file mixes tabs and spaces.
    rows = (line.split() for line in (DATA / "bigbedtest.bed").read_text().splitlines())
    record, = (row for row in rows if row[3] == name)
    left, right = map(int, record[1:3])
    assert (record[0], left, right) == (chrom, start, end)
    bed_examples = {e.value for e in conventions["ZERO_BASED_HALF_OPEN"].examples}
    assert f"{chrom} [{left}, {right})" in bed_examples
    assert right - left == span
    if left == right:
        # GFF3 uses the preceding base number for an interbase site. The same
        # endpoint pair on an ordinary feature covers the preceding base itself.
        assert f"{chrom} [{left}, {right}]" in {e.value for e in conventions["ONE_BASED_CLOSED"].examples}
        assert f"{chrom} [{left - 1}, {right})" in bed_examples
        assert right - (left - 1) == 1
