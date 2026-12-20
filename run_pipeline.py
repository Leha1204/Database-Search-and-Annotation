import csv
from pathlib import Path

# =================================
# PARAMETERS
# =================================

QUERY_FILE = Path("query/magainin2.fasta")
BLAST_FILE = Path("blast_results.csv")

RESULTS_DIR = Path("results")
ANNOTATION_FILE = Path(
    "query/annotation/annotation_table.csv"
)

TOP_HITS = 10
MAX_EVALUE = 1e-5


# =================================
# STEP 1: VALIDATE FASTA
# =================================

def validate_fasta():

    if not QUERY_FILE.exists():
        raise FileNotFoundError(QUERY_FILE)

    lines = QUERY_FILE.read_text().splitlines()

    if not lines or not lines[0].startswith(">"):
        raise ValueError("Invalid FASTA format")

    sequence = "".join(lines[1:]).replace(" ", "").upper()

    allowed = set("ACDEFGHIKLMNPQRSTVWY")

    if not sequence or not set(sequence).issubset(allowed):
        raise ValueError("Invalid protein sequence")

    RESULTS_DIR.mkdir(exist_ok=True)

    (RESULTS_DIR / "validated_query.fasta").write_text(
        lines[0] + "\n" + sequence + "\n"
    )

    print("FASTA validation completed")

    return len(sequence)


# =================================
# STEP 2: PROCESS BLAST RESULTS
# =================================

def process_blast():

    if not BLAST_FILE.exists():
        raise FileNotFoundError(BLAST_FILE)

    hits = {}

    with BLAST_FILE.open() as file:

        reader = csv.reader(file)

        for row in reader:

            if len(row) < 13:
                continue

            try:
                accession = row[1]
                coverage = float(row[2])
                identity = float(row[12])
                evalue = float(row[10])
                bitscore = float(row[11])

            except ValueError:
                continue

            if evalue > MAX_EVALUE:
                continue

            hit = {
                "Accession": accession,
                "Query Coverage": coverage,
                "Percent Identity": identity,
                "E-value": evalue,
                "Bit Score": bitscore
            }

            if accession not in hits:
                hits[accession] = hit

            elif evalue < hits[accession]["E-value"]:
                hits[accession] = hit

    return hits


# =================================
# STEP 3: SAVE INTERMEDIATE FILE
# =================================

def save_intermediate(hits):

    RESULTS_DIR.mkdir(exist_ok=True)

    fields = list(next(iter(hits.values())).keys()) if hits else [
        "Accession",
        "Query Coverage",
        "Percent Identity",
        "E-value",
        "Bit Score"
    ]

    with (RESULTS_DIR / "grouped_hits.csv").open(
        "w", newline=""
    ) as file:

        writer = csv.DictWriter(file, fieldnames=fields)

        writer.writeheader()
        writer.writerows(hits.values())

    print("Intermediate results saved")


# =================================
# STEP 4: GENERATE ANNOTATION
# =================================

def generate_annotation(hits):

    sorted_hits = sorted(
        hits.values(),
        key=lambda x: (x["E-value"], -x["Bit Score"])
    )

    selected = sorted_hits[:TOP_HITS]

    ANNOTATION_FILE.parent.mkdir(
        parents=True, exist_ok=True
    )

    fields = [
        "Rank",
        "Accession",
        "Query Coverage",
        "Percent Identity",
        "E-value",
        "Bit Score",
        "Interpretation"
    ]

    with ANNOTATION_FILE.open("w", newline="") as file:

        writer = csv.DictWriter(file, fieldnames=fields)

        writer.writeheader()

        for rank, hit in enumerate(selected, 1):

            interpretation = "Sequence similarity detected"

            if (
                hit["Query Coverage"] == 100
                and hit["Percent Identity"] == 100
            ):
                interpretation = "Exact full-length sequence match"

            writer.writerow({
                "Rank": rank,
                "Accession": hit["Accession"],
                "Query Coverage": hit["Query Coverage"],
                "Percent Identity": hit["Percent Identity"],
                "E-value": hit["E-value"],
                "Bit Score": hit["Bit Score"],
                "Interpretation": interpretation
            })

    print("Annotation table generated")


# =================================
# MAIN PIPELINE
# =================================

def main():

    print("Starting Magainin-2 pipeline")

    length = validate_fasta()

    hits = process_blast()

    save_intermediate(hits)

    generate_annotation(hits)

    summary = (
        f"Query length: {length} amino acids\n"
        f"Unique accessions: {len(hits)}\n"
    )

    (RESULTS_DIR / "pipeline_summary.txt").write_text(summary)

    print(summary)
    print("PIPELINE COMPLETED SUCCESSFULLY")


if __name__ == "__main__":
    main()
