"""Exercise the public schema against selected NCBI report rows (sources beside the TSV)."""

import csv
import re
from pathlib import Path

from linkml_runtime import SchemaView

ROOT = Path(__file__).resolve().parents[1]


def test_sequence_identifiers_by_release():
    schema = SchemaView(str(ROOT / "src/valuesets/schema/valuesets.yaml"))
    builds = schema.get_enum(schema.get_slot("human_genome_build").range).permissible_values
    conventions = schema.get_enum(schema.get_slot("sequence_identifier_convention").range)
    columns = {
        code: value.annotations["assembly_report_column"].value
        for code, value in conventions.permissible_values.items()
    }
    accession_pattern = schema.get_slot("reference_assembly_accession").pattern
    with (ROOT / "examples/reference_assemblies/sequences.tsv").open() as report:
        rows = list(csv.DictReader(report, delimiter="\t"))

    # These curated rows have known RefSeq targets; full reports can contain "na".
    # Index known identifiers by exact release and declared convention.
    resolved = {}
    for row in rows:
        build = builds[row["human_genome_build"]]
        if row["release"] != build.title:
            assert row["release"] not in build.aliases
            assert row["reference_assembly_accession"] != build.annotations["refseq_accession"].value
        accession = row["reference_assembly_accession"]
        assert re.fullmatch(accession_pattern, accession)
        if row["RefSeq-Accn"] == "na":
            continue
        for convention, column in columns.items():
            if row[column] == "na":
                continue
            key = (accession, convention, row[column])
            assert key not in resolved
            resolved[key] = row["RefSeq-Accn"]

    assert resolved["GCF_000001405.25", "UCSC", "chr1"] == "NC_000001.10"
    assert resolved["GCF_000001405.40", "UCSC", "chr1"] == "NC_000001.11"
    assert resolved["GCF_000001405.40", "ASSEMBLY_SEQUENCE_NAME", "1"] == "NC_000001.11"
    assert resolved["GCF_000001405.40", "UCSC", "chrM"] == "NC_012920.1"
    assert resolved["GCF_000001405.40", "ASSEMBLY_SEQUENCE_NAME", "MT"] == "NC_012920.1"
    assert resolved["GCF_009914755.1", "GENBANK_ACCESSION", "CP068277.2"] == "NC_060925.1"
    assert resolved["GCF_009914755.1", "REFSEQ_ACCESSION", "NC_060925.1"] == "NC_060925.1"
