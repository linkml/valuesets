# Reference assembly and sequence identifiers

A workflow can select a build and a particular FASTA together. For example, the GATK.GRCh37 configuration in [nf-core/sarek](https://github.com/nf-core/sarek/blob/master/conf/igenomes.config) selects `human_g1k_v37_decoy.fasta`. Record the FASTA distribution and checksum separately from its build.

**Migration for patch-name lookups.** Earlier versions listed `GRCh37.p13` and `GRCh38.p14` as aliases on the base builds. For these inputs use `GRCh37` with `GCF_000001405.25` or `GRCh38` with `GCF_000001405.40`, respectively. A build code alone leaves the FASTA distribution unspecified.

The TSV projects selected columns from NCBI assembly reports and adds the public build code, exact release name and versioned RefSeq assembly accession. The UCSC alias tables corroborate the sequence names on these rows.

- GRCh37.p13 · [NCBI assembly report](https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/001/405/GCF_000001405.25_GRCh37.p13/GCF_000001405.25_GRCh37.p13_assembly_report.txt) · [UCSC hg19 alias table](https://hgdownload.soe.ucsc.edu/goldenPath/hg19/bigZips/hg19.chromAlias.txt)
- GRCh38.p14 · [NCBI assembly report](https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/001/405/GCF_000001405.40_GRCh38.p14/GCF_000001405.40_GRCh38.p14_assembly_report.txt) · [UCSC hg38 alias table](https://hgdownload.soe.ucsc.edu/goldenPath/hg38/bigZips/hg38.chromAlias.txt)
- T2T-CHM13v2.0 · [NCBI assembly report](https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/009/914/755/GCF_009914755.1_T2T-CHM13v2.0/GCF_009914755.1_T2T-CHM13v2.0_assembly_report.txt) · [UCSC hs1 alias table](https://hgdownload.soe.ucsc.edu/goldenPath/hs1/bigZips/hs1.chromAlias.txt)

On GRCh37.p13 and GRCh38.p14 the label `chr1` is shared, but the assembly accessions and chromosome sequence versions differ. Within GRCh38.p14, `chr1` (UCSC) and `1` (assembly sequence name) resolve to NC_000001.11 on the same row. The corresponding mitochondrial names are `chrM` and `MT`. Use the report for the declared release to resolve each identifier. A single row cannot establish the identity of a FASTA or the compatibility of two sequence dictionaries.

Run `uv run pytest tests/test_reference_assemblies.py` from the repository root to exercise these examples offline.
