"""Check the public compression vocabulary against the bytes of pinned files."""

import gzip
import struct
from pathlib import Path

import pytest
from linkml_runtime import SchemaView
from puretabix.tabix import TabixIndexedFile

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "tests/data/genomic_compression"
VCF = ROOT / "tests/data/genomic_indexes/test.vcf.bgz"


@pytest.fixture(scope="module")
def compression_values():
    schema = SchemaView(str(ROOT / "src/valuesets/schema/valuesets.yaml"))
    slot = schema.get_slot("genomic_file_compression")
    assert slot.range == "GenomicFileCompression"
    values = schema.get_enum(slot.range).permissible_values
    assert set(values) == {"UNCOMPRESSED", "GZIP", "BGZF"}
    return values


def compression_of(data):
    """Identify the fixture encoding from its first member header."""
    if not data.startswith(b"\x1f\x8b"):
        return "UNCOMPRESSED"
    assert data[2] == 8  # gzip uses DEFLATE
    if data[3] & 4:  # FEXTRA
        extra_size, = struct.unpack_from("<H", data, 10)
        end = 12 + extra_size
        assert end <= len(data)
        pos = 12
        while pos < end:
            assert pos + 4 <= end
            tag, size = struct.unpack_from("<2sH", data, pos)
            pos += 4
            assert pos + size <= end
            if tag == b"BC" and size == 2:
                bsize, = struct.unpack_from("<H", data, pos)
                assert end + 8 <= bsize + 1 <= len(data)
                # BSIZE includes the member header, compressed payload and trailer.
                gzip.decompress(data[:bsize + 1])
                return "BGZF"
            pos += size
    return "GZIP"


@pytest.mark.parametrize(("filename", "expected"), [
    ("example.fastq", "UNCOMPRESSED"),
    ("example.fastq.gz", "GZIP"),
    ("example.fastq.bgz", "BGZF"),
])
def test_fastq_compression(compression_values, filename, expected):
    data = (DATA / filename).read_bytes()
    kind = compression_of(data)
    assert kind == expected and kind in compression_values
    payload = data if kind == "UNCOMPRESSED" else gzip.decompress(data)
    assert len(payload) == 234
    assert payload == (DATA / "example.fastq").read_bytes()


def test_gzip_with_unrelated_extra_subfield():
    member = gzip.compress(b"reads", mtime=0)
    # BC inside the data of another subfield is ordinary gzip.
    extra = b"XY\x02\x00BC"
    header = member[:3] + b"\x04" + member[4:10]
    data = header + struct.pack("<H", len(extra)) + extra + member[10:]
    assert gzip.decompress(data) == b"reads"
    assert compression_of(data) == "GZIP"


def test_bgzf_indexed_region(compression_values):
    assert compression_of(VCF.read_bytes()) == compression_values["BGZF"].text
    with VCF.open("rb") as data, VCF.with_suffix(".bgz.tbi").open("rb") as index:
        tabix = TabixIndexedFile.from_files(data, index)
        record, = tabix.fetch_lines("20", 1110696, 1110696)
    assert record.split("\t")[:5] == ["20", "1110696", "rs6040355", "A", "G,T"]
