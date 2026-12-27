# Genomic compression fixtures

These three files are byte-for-byte copies from the [pinned DNALinux/biosamples FASTQ directory](https://github.com/DNALinux/biosamples/tree/f94a0c4774dde9d746bc6cb296feabb6bc45dda0/formats/fastq).
They contain the same 234-byte payload and match the corresponding [Biopython test fixtures](https://github.com/biopython/biopython/tree/a8186738bec5b9ef488a0e2b014f45f231c270a9/Tests/Quality).
See the [collection's MIT license](../genomic_indexes/LICENSE) and the [Biopython license](LICENSE.biopython).

| File | SHA-256 |
| --- | --- |
| example.fastq | `10bc5b39327a363b0019193c9823bc424a6d5706197688fdbdd45023a1481a0c` |
| example.fastq.gz | `000a1525af793219c94207da3fcca82aa229ab198986b479a2fe434e504d34cd` |
| example.fastq.bgz | `f9e3eb8877ada77d7f1aa5866ac71f6cb96782628f736bc5be4c45f74bf7272e` |

The indexed region test reuses the [VCF and TBI from the same pinned collection](../genomic_indexes/README.md).
