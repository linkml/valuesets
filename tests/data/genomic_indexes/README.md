# Genomic index fixtures

The files below are byte-for-byte copies from the `formats/` directory of
[DNALinux/biosamples at f94a0c4774dde9d746bc6cb296feabb6bc45dda0](https://github.com/DNALinux/biosamples/tree/f94a0c4774dde9d746bc6cb296feabb6bc45dda0/formats).
Each upstream format directory contains its own provenance notes. The collection
ships under the included [MIT license](LICENSE).

| Upstream path under `formats/` | SHA-256 |
| --- | --- |
| bam/range.bam | `e15d14e3994027d433431c960bf1c5f2d6939f26b5094cd5a86bc6229a5b2661` |
| bam/range.bam.bai | `f06ef0c00e8ee31d23c16ff78db7e022baec70e430dcb5e0888c6aa94435364b` |
| bam/index.bam.csi | `058f24a6fa124531a9c8b0eccf3956c93bb6a71709d9ba469dc58d9cff45ada6` |
| bcf/ex2.bgzf.bcf.csi | `789afe5158ccb8d0f8cc91376cf3c45462884fab571379b3596bff189f5430b9` |
| cram/range.cram | `ea9217f5a0dd7e57c0f2a94d55d6285d1e8d35cc741de53f12c19eecd0e84326` |
| cram/range.cram.crai | `fb03d738f4cf48a8cb0469796d6901d3541bfd60a93005607a8fa1abc1b94336` |
| vcf/test.vcf.bgz | `891ecb09dd8e988f9927d03329341e735c2a0746468c03b96de6e46244388f4f` |
| vcf/test.vcf.bgz.tbi | `c6f343bcd8cb593fdbbb35298db0657be570ebca4f8e3dd1ef43b9c837799c00` |
| fasta/c1.fa | `1b683e5bc52ea60c21d29161a3ccce7a0d15ac1c927dbc00496bf6c5526dd360` |
| fasta/c1.fa.fai | `8c0b6165b7bb7bf8eb02d6ec75ce5179974e3ca8f367ec72e78578fa0ee43e88` |

The BAM, CRAM and FASTA files and their indexes also match blobs in the
[HTSlib test directory](https://github.com/samtools/htslib/tree/0ce6f9fce842e6108b759b88b48efdf25ca43af4/test).
See the included [HTSlib license](LICENSE.htslib). The VCF pair and BCF index
match the [HTSJDK variant fixtures](https://github.com/samtools/htsjdk/tree/0c954897a52fd826d1a214531a47225b4629d94a/src/test/resources/htsjdk/variant).
See [HTSJDK licensing information](https://github.com/samtools/htsjdk/blob/0c954897a52fd826d1a214531a47225b4629d94a/README.md#licensing-information)
and its [variant package MIT notice](LICENSE.htsjdk).

Run `uv run --offline pytest tests/test_genomic_index_type.py` after installing
the project dependencies. The tests follow a raw BAI chunk to a BAM alignment,
a BGZF-compressed TBI chunk to a VCF record, and gzip-compressed CRAI rows to
slice headers. The plain-text FAI provides a subsequence from a single-line FASTA.
Both BGZF-compressed CSI files have usable headers and bins. Their named BAM and
BCF primaries are absent from the pinned collection. These checks sample index
structure and locations. They do not certify every record or establish freshness.
