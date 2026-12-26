"""Exercise the public index vocabulary with pinned DNALinux/biosamples fixtures."""

import gzip
import struct
import zlib
from pathlib import Path

import pytest
from linkml_runtime import SchemaView

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "tests/data/genomic_indexes"


@pytest.fixture(scope="module")
def index_types():
    schema = SchemaView(str(ROOT / "src/valuesets/schema/valuesets.yaml"))
    slot = schema.get_slot("genomic_index_type")
    assert slot.range == "GenomicIndexType"
    values = schema.get_enum(slot.range).permissible_values
    assert set(values) == {"BAI", "CSI", "CRAI", "TBI", "FAI"}
    return values


def bgzf_payload(data):
    """The pinned BGZF members have the standard BC extra subfield."""
    assert data[:4] == b"\x1f\x8b\x08\x04"
    assert data[10:16] == b"\x06\x00BC\x02\x00"
    return gzip.decompress(data)


def at_virtual_offset(filename, offset):
    """Read from the indicated BGZF block through the end of the tiny fixture."""
    block, within = divmod(offset, 1 << 16)
    data = (DATA / filename).read_bytes()
    return bgzf_payload(data[block:])[within:]


def test_bai_first_chunk(index_types):
    data = (DATA / "range.bam.bai").read_bytes()
    magic, n_ref, n_bin, bin_id, n_chunk, begin, end = struct.unpack_from("<4s4i2Q", data)
    assert magic == b"BAI\x01" and magic[:3].decode() in index_types
    assert (n_ref, n_bin, bin_id, n_chunk) == (7, 2, 4681, 1)
    assert begin < end
    record = at_virtual_offset("range.bam", begin)
    record_size, ref_id, pos = struct.unpack_from("<3i", record)
    assert (ref_id, pos) == (0, 913)
    assert 32 <= record_size <= len(record) - 4


@pytest.mark.parametrize("filename,depth,n_ref", [
    ("index.bam.csi", 2, 7),
    ("ex2.bgzf.bcf.csi", 6, 1),
])
def test_csi_first_bin(index_types, filename, depth, n_ref):
    data = bgzf_payload((DATA / filename).read_bytes())
    magic, min_shift, levels, aux_size, refs = struct.unpack_from("<4s4i", data)
    assert magic == b"CSI\x01" and magic[:3].decode() in index_types
    assert (min_shift, levels, aux_size, refs) == (14, depth, 0, n_ref)
    bins, bin_id, loffset, chunks, begin, end = struct.unpack_from("<iIQiQQ", data, 20)
    assert bins > 0 and bin_id < (8 ** (levels + 1) - 1) // 7
    assert chunks == 1 and loffset == begin < end


def test_crai_slice_locations(index_types):
    assert "CRAI" in index_types
    rows = gzip.decompress((DATA / "range.cram.crai").read_bytes()).splitlines()
    cram = (DATA / "range.cram").read_bytes()
    assert cram[:6] == b"CRAM\x03\x00"
    assert len(rows) == 6
    for row in rows:
        ref, start, span, container, landmark, size = map(int, row.split(b"\t"))
        assert 0 <= ref < 4 and start > 0 and span > 0
        # All three data containers in this CRAM 3.0 fixture have 23-byte
        # headers. Check the header CRC before using its end as the landmark base.
        header = cram[container:container + 23]
        assert zlib.crc32(header[:-4]) == struct.unpack_from("<I", header, 19)[0]
        container_size, = struct.unpack_from("<i", header)
        assert 0 <= landmark < landmark + size <= container_size
        slice_start = container + len(header) + landmark
        block = cram[slice_start:slice_start + size]
        assert len(block) == size and block[:3] == b"\x00\x02\x00"  # raw slice header, ID 0


def test_tbi_vcf_chunk(index_types):
    data = bgzf_payload((DATA / "test.vcf.bgz.tbi").read_bytes())
    magic, refs, preset, seq, beg, end, meta, skip, name_size = struct.unpack_from("<4s8i", data)
    assert magic == b"TBI\x01" and magic[:3].decode() in index_types
    assert (refs, preset, seq, beg, end, meta, skip) == (1, 2, 1, 2, 0, ord("#"), 0)
    names_end = 36 + name_size
    assert data[36:names_end] == b"20\x00"
    bins, bin_id, chunks, start, stop = struct.unpack_from("<3i2Q", data, names_end)
    assert bins > 0 and bin_id == 4681 and chunks == 1 and start < stop
    line = at_virtual_offset("test.vcf.bgz", start).splitlines()[0]
    assert line.split(b"\t")[:3] == [b"20", b"14370", b"rs6054257"]


def test_fai_sequence_lookup(index_types):
    assert "FAI" in index_types
    name, *fields = (DATA / "c1.fa.fai").read_bytes().rstrip().split(b"\t")
    length, offset, bases, width = map(int, fields)
    assert (name, length, bases, width) == (b"c1", 10, 10, 11)
    with (DATA / "c1.fa").open("rb") as fasta:
        assert fasta.readline().split() == [b">" + name]
        line, column = divmod(2, bases)  # zero-based start of c1:3-7
        fasta.seek(offset + line * width + column)
        assert fasta.read(5) == b"CCGCG"
