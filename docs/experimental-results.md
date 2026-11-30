# Experimental Results and Data Analysis — Milestone 01

Status: **experimentally obtained results** from executed runs; provenance of the input is stated explicitly.

## Input

| Property | Value |
|---|---|
| PDB entry | 1UBQ (ubiquitin, 1.8 Å X-ray structure) |
| Source URL (declared by the script) | `https://files.rcsb.org/download/1UBQ.pdb` |
| Actual input file used | verified local copy of the official coordinates, fetched from a GitHub-hosted mirror (`github.com/geohot/corona`, `proteins/1ubq.pdb`) |
| File size | 79,623 bytes |
| SHA-256 | `1f46555ed47a7dd49b648d24ba63bfd23c5f0b74e974808b53defd1f23f0a838` |

> **Input provenance (important):** the official RCSB download could not be exercised in the development sandbox because outbound network access to `files.rcsb.org` is blocked by the sandbox policy (the script fails cleanly with `URLError: TLS/SSL connection has been closed (EOF)`). The mirror copy was validated against the canonical 1UBQ header (title, authors, journal, chain) before use. The results below are therefore from a **mirror/local input**, not from a direct RCSB download.

## Raw file composition (verified from the input file)

- ATOM records: **602** — all chain A
- HETATM records: **58** (waters; correctly excluded from protein counts)
- MODEL records: 0 (single coordinate model); TER records: 1
- Residue numbering: 1–76, 76 distinct residue numbers

## Analysis results (experimentally obtained)

| Quantity | Value |
|---|---|
| Protein chains | **1** (chain A) |
| Protein residues | **76** |
| Protein atoms (represented) | **602** |
| Mean C-alpha B-factor | **10.583684210526314** (n = 76 CA atoms) |
| Sequence (chain A) | `MQIFVKTLTGKTITLEVEPSDTIENVKAKIQDKEGIPPDQQRLIFAGKQLEDGRTLSDYNIQKESTLHLVLRLRGG` |

The sequence matches the file's SEQRES records exactly and is the canonical 76-residue human ubiquitin sequence.

## Reproducibility

Results were produced twice in independent environments: (1) the development workspace, and (2) a fresh GitHub clone of the committed code with a newly created virtualenv. Both runs produced identical values. See `testing-validation-verification.md`.

## Analysis caveats

- 602 atoms are the atoms **represented** in the coordinate file; hydrogens are absent from this X-ray entry and no atoms were rebuilt.
- B-factors reflect crystallographic model quality, not dynamics (no MD was run — see method documentation).
