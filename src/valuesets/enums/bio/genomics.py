"""
Genomics Value Sets

Value sets related to genomics and sequencing

Generated from: bio/genomics.yaml
"""

from __future__ import annotations

from valuesets.generators.rich_enum import RichEnum

class GenomicFileCompression(RichEnum):
    """
    File-level compression used to store genomic data such as FASTQ or VCF.
    """
    # Enum members
    UNCOMPRESSED = "UNCOMPRESSED"
    GZIP = "GZIP"
    BGZF = "BGZF"

# Set metadata after class creation
GenomicFileCompression._metadata = {
    "UNCOMPRESSED": {'description': 'The file stores its payload directly without compression.', 'meaning': 'NCIT:C190381'},
    "GZIP": {'description': 'Ordinary gzip compression, excluding the BGZF subtype.'},
    "BGZF": {'description': 'A gzip-compatible sequence of independently decompressible blocks. Each block has a BC extra subfield recording the total block size minus one. Standard gzip readers can decode the stream sequentially. Block offsets support random access. To build a tabix index, the input records must also be in a supported tab-delimited format and sorted by genomic coordinate.'},
}

class GenomicIntervalConvention(RichEnum):
    """
    Numbering of bases and interpretation of the start and end of a genomic interval.
    """
    # Enum members
    ZERO_BASED_HALF_OPEN = "ZERO_BASED_HALF_OPEN"
    ONE_BASED_CLOSED = "ONE_BASED_CLOSED"

# Set metadata after class creation
GenomicIntervalConvention._metadata = {
    "ZERO_BASED_HALF_OPEN": {'description': 'The first base is numbered 0. The start is included and the end is excluded.'},
    "ONE_BASED_CLOSED": {'description': 'The first base is numbered 1 and both endpoints are included. An ordinary feature with equal endpoints covers one base. For a zero-length feature such as an insertion site, GFF3 instead uses equal endpoints to identify the boundary immediately after that base in the direction of the landmark.'},
}

class GenomicIndexType(RichEnum):
    """
    Format of a genomic random-access index. Index availability, association with a specific primary file, and freshness are separate properties.
    """
    # Enum members
    BAI = "BAI"
    CSI = "CSI"
    CRAI = "CRAI"
    TBI = "TBI"
    FAI = "FAI"

# Set metadata after class creation
GenomicIndexType._metadata = {
    "BAI": {'description': 'BAM index using fixed hierarchical bins and a linear index for region queries on coordinate-sorted BAM or BGZF-compressed SAM alignments.', 'meaning': 'EDAM:format_3327'},
    "CSI": {'description': 'Coordinate-sorted index with configurable binning depth and minimum bin size, used for coordinate-sorted BAM, BCF and BGZF-compressed text such as VCF, BED and SAM.'},
    "CRAI": {'description': 'CRAM index mapping reference intervals to containers and slices in a coordinate-sorted CRAM alignment file.'},
    "TBI": {'description': 'Tabix index for interval queries on position-sorted, BGZF-compressed, tab-delimited genomic data such as VCF, BED and GFF.', 'meaning': 'EDAM:format_3616'},
    "FAI": {'description': 'Faidx text index recording sequence names, lengths, offsets and line widths for random access to FASTA sequences or FASTQ sequences and qualities.'},
}

class AlignmentSortOrder(RichEnum):
    """
    Primary alignment order declared in the SAM/BAM header. Verifying the order requires inspecting the alignment records.
    """
    # Enum members
    UNKNOWN = "unknown"
    UNSORTED = "unsorted"
    QUERYNAME = "queryname"
    COORDINATE = "coordinate"

# Set metadata after class creation
AlignmentSortOrder._metadata = {
    "UNKNOWN": {'description': 'Order is unknown. This is the default when the @HD line or its SO tag is absent.'},
    "UNSORTED": {'description': 'The header explicitly declares the alignments unsorted.'},
    "QUERYNAME": {'description': 'Alignments are ordered by query name using a consistent comparison throughout the file.'},
    "COORDINATE": {'description': 'Alignments are ordered by reference sequence in @SQ header order, then by leftmost position. Records without a reference name follow all named references.'},
}

class CdsPhaseType(RichEnum):
    """
    For features of type CDS (coding sequence), the phase indicates where the feature begins with reference to the reading frame. The phase is one of the integers 0, 1, or 2, indicating the number of bases that should be removed from the beginning of this feature to reach the first base of the next codon.
    """
    # Enum members
    PHASE_0 = "PHASE_0"
    PHASE_1 = "PHASE_1"
    PHASE_2 = "PHASE_2"

# Set metadata after class creation
CdsPhaseType._metadata = {
    "PHASE_0": {'description': 'Zero bases from reading frame to feature start.'},
    "PHASE_1": {'description': 'One base from reading frame to feature start.'},
    "PHASE_2": {'description': 'Two bases from reading frame to feature start.'},
}

class ContigCollectionType(RichEnum):
    """
    The type of the contig set; the type of the 'omics data set. Terms are taken from the Genomics Standards Consortium where possible. See the GSC checklists at https://genomicsstandardsconsortium.github.io/mixs/ for the controlled vocabularies used.
    """
    # Enum members
    ISOLATE = "ISOLATE"
    MAG = "MAG"
    METAGENOME = "METAGENOME"
    METATRANSCRIPTOME = "METATRANSCRIPTOME"
    SAG = "SAG"
    VIRUS = "VIRUS"
    MARKER = "MARKER"

# Set metadata after class creation
ContigCollectionType._metadata = {
    "ISOLATE": {'description': 'Sequences assembled from DNA of isolated organism. Bacteria/Archaea: https://genomicsstandardsconsortium.github.io/mixs/0010003/ Euk: https://genomicsstandardsconsortium.github.io/mixs/0010002/ Virus: https://genomicsstandardsconsortium.github.io/mixs/0010005/ Organelle: https://genomicsstandardsconsortium.github.io/mixs/0010006/ Plasmid: https://genomicsstandardsconsortium.github.io/mixs/0010004/'},
    "MAG": {'description': 'Sequences assembled from DNA of mixed community and binned. MAGs are likely to represent a single taxonomic origin. See checkm2 scores for quality assessment.', 'meaning': 'mixs:0010011', 'aliases': ['Metagenome-Assembled Genome']},
    "METAGENOME": {'description': 'Sequences assembled from DNA of mixed community.', 'meaning': 'mixs:0010007'},
    "METATRANSCRIPTOME": {'description': 'Sequences assembled from RNA of mixed community. Currently not represented by GSC.'},
    "SAG": {'description': 'Sequences assembled from DNA of single cell.', 'meaning': 'mixs:0010010', 'aliases': ['Single Amplified Genome']},
    "VIRUS": {'description': 'Sequences assembled from uncultivated virus genome (DNA/RNA).', 'meaning': 'mixs:0010012'},
    "MARKER": {'description': 'Sequences from targeted region of DNA; see protocol for information on targeted region. specimen: https://genomicsstandardsconsortium.github.io/mixs/0010009/ survey: https://genomicsstandardsconsortium.github.io/mixs/0010008/'},
}

class StrandType(RichEnum):
    """
    The strand that a feature appears on relative to a landmark. Also encompasses unknown or irrelevant strandedness.
    """
    # Enum members
    NEGATIVE = "NEGATIVE"
    POSITIVE = "POSITIVE"
    UNKNOWN = "UNKNOWN"
    UNSTRANDED = "UNSTRANDED"

# Set metadata after class creation
StrandType._metadata = {
    "NEGATIVE": {'description': 'Represented by "-" in a GFF file; the strand is negative wrt the landmark.'},
    "POSITIVE": {'description': 'Represented by "+" in a GFF file; the strand is positive with relation to the landmark.'},
    "UNKNOWN": {'description': 'Represented by "?" in a GFF file. The strandedness is relevant but unknown.'},
    "UNSTRANDED": {'description': 'Represented by "." in a GFF file; the feature is not stranded.'},
}

class SequenceType(RichEnum):
    """
    The type of sequence being represented.
    """
    # Enum members
    NUCLEIC_ACID = "NUCLEIC_ACID"
    AMINO_ACID = "AMINO_ACID"

# Set metadata after class creation
SequenceType._metadata = {
    "NUCLEIC_ACID": {'description': 'A nucleic acid sequence, as found in an FNA file.'},
    "AMINO_ACID": {'description': 'An amino acid sequence, as would be found in an FAA file.'},
}

__all__ = [
    "GenomicFileCompression",
    "GenomicIntervalConvention",
    "GenomicIndexType",
    "AlignmentSortOrder",
    "CdsPhaseType",
    "ContigCollectionType",
    "StrandType",
    "SequenceType",
]