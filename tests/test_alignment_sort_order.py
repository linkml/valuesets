"""Check SAMv1 declarations against two offline, pinned BAM fixtures."""

import gzip
import struct
from pathlib import Path

from linkml_runtime import SchemaView

ROOT = Path(__file__).resolve().parents[1]


def read_fixture(filename):
    """Read BAM header text, reference dictionary and length-prefixed record bodies."""
    with gzip.open(ROOT / "tests/data/bam" / filename, "rb") as stream:
        def read_int():
            return struct.unpack("<i", stream.read(4))[0]

        assert stream.read(4) == b"BAM\x01"
        header = stream.read(read_int()).decode().splitlines()
        references = [(stream.read(read_int()), read_int()) for _ in range(read_int())]
        records = []
        while size_bytes := stream.read(4):
            size, = struct.unpack("<i", size_bytes)
            record = stream.read(size)
            assert len(record) == size
            records.append(record)
    return header, references, records


def sort_order(header):
    for line in header:
        tag, *fields = line.split("\t")
        if tag == "@HD":
            return dict(field.split(":", 1) for field in fields).get("SO", "unknown")
    return "unknown"


def test_alignment_sort_order():
    schema = SchemaView(str(ROOT / "src/valuesets/schema/valuesets.yaml"))
    slot = schema.get_slot("alignment_sort_order")
    assert slot.range == "AlignmentSortOrder"
    assert slot.ifabsent == "AlignmentSortOrder(unknown)"
    values = schema.get_enum(slot.range).permissible_values
    assert set(values) == {"unknown", "unsorted", "queryname", "coordinate"}

    header, references, records = read_fixture("bam1.bam")
    sorted_header, sorted_references, sorted_records = read_fixture("bam1_sorted.bam")
    assert not any(line.startswith("@HD\t") for line in header)
    assert sorted_header[0] == "@HD\tVN:1.3\tSO:coordinate"
    for lines, expected in [(header, "unknown"), (["@HD\tVN:1.6"], "unknown"), (sorted_header, "coordinate")]:
        declared = sort_order(lines)
        assert declared == expected
        assert declared in values

    assert references == sorted_references
    assert len(records) == 200
    assert records == sorted_records
