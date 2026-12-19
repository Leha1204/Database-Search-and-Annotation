# Protein Sequence Database Search and Annotation

## 1. Objective
To identify similar protein sequences using NCBI BLASTp and interpret the significant database matches.

## 2. Query Sequence
- Protein: Magainin-2
- Sequence length: 23 amino acids
- Database: NCBI non-redundant (nr)

## 3. Search Methodology
- Tool: NCBI BLASTp
- Database: nr (Non-redundant protein database)
- Query ID: Query_10256186
- Search RID: JDEE8EBE014

The search results were evaluated using query coverage, percentage identity, E-value and bit score.

Detailed algorithm settings should be referred to in the original NCBI BLAST report.
## How to Run

1. Open the NCBI BLAST website.
2. Select BLASTp.
3. Open `query/magainin2.fasta`.
4. Copy the FASTA sequence into the BLASTp query box.
5. Select the NCBI nr protein database.
6. Run the BLASTp search.
7. Review the results using query coverage, percentage identity, E-value and bit score.
8. Compare the results with `query/annotation/annotation_table.csv`.

## 4. Results
The BLASTp search identified multiple matching database records.

The leading matches included:
- 100% query coverage
- 100% sequence identity
- Highly significant E-values.

These results indicate strong sequence similarity between the query and the matching database records.

## 5. Interpretation
The results suggest that the Magainin-2 query sequence has highly similar matches in the NCBI database.

Some accessions contain multiple high-scoring segment pairs (HSPs). These repeated alignment regions should not automatically be interpreted as independent proteins.

Structural chain identifiers and protein accessions are also distinguished in the annotation table.

## 6. Repository Structure

```text
Database-Search-and-Annotation/
├── README.md
├── blast_results.csv
└── query/
    ├── magainin2.fasta
    └── annotation/
        ├── annotation_table.csv
        └── documentation/
            └── search_parameters.md
```

## 7. Tools Used
- NCBI BLASTp
- NCBI Protein Database
- GitHub

## 8. Conclusion
BLASTp successfully identified highly similar protein sequences in the NCBI nr database. The results provide a basis for further protein identification and functional annotation.
