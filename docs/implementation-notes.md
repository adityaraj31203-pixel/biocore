# Implementation Notes and Source Code Documentation — Milestone 01

Status: source-code documentation of the actual committed implementation (`src/analyze_1ubq.py`, commit `4c62b55`).

## Module: `src/analyze_1ubq.py`

Purpose: static analysis of ubiquitin PDB 1UBQ; emits chain-wise residue/atom counts, sequences, and mean C-alpha B-factor as TXT and JSON reports.

### Constants

| Constant | Value | Role |
|---|---|---|
| `ROOT` | `Path(__file__).resolve().parents[1]` | repository root, independent of CWD |
| `PDB_ID` | `"1UBQ"` | entry identifier |
| `PDB_URL` | `https://files.rcsb.org/download/1UBQ.pdb` | official RCSB download source |
| `PDB_FILE` | `data/structures/1ubq.pdb` | local coordinate cache |

### Functions

- **`download_structure()`** — creates `data/structures/`; reuses an existing file > 1000 bytes; otherwise fetches `PDB_URL` via `urllib.request` with a `BIOCORE/1.0` User-Agent and a 30 s timeout; validates `b"ATOM"` appears in the first 10 000 bytes; raises `RuntimeError` otherwise. No partial file is written on failure.
- **`analyze_structure()`** — parses with `PDBParser(QUIET=True)`; selects model index 0; filters residues by `residue.id[0] == " "` (blank hetero flag) and `is_aa(residue, standard=True)`; builds one-letter sequences with `seq1(residue.resname, custom_map={"UNK": "X"})`; counts represented atoms per residue; collects `float(residue["CA"].get_bfactor())` for residues containing a CA atom. Returns the full result dictionary including model count, chain list, totals, and the limitations block.
- **`save_reports(result)`** — writes `reports/1ubq_report.json` (indented JSON) and `reports/1ubq_report.txt` (sectioned plain-text summary).
- **`main()`** — orchestrates download → analysis → save; prints a completion summary.

### Implementation details worth noting

- Atom counting uses `len(list(residue.get_atoms()))` — atoms *represented* in the file, not a chemically complete model. No missing atoms are rebuilt.
- The mean C-alpha B-factor is computed over all chains combined; with the single-chain 1UBQ entry this is unambiguous.
- The JSON report self-documents its limitations, so downstream consumers see the method's scope with the data.

### Bug found during audit and fix applied

- **`requirements.txt` shipped with a literal two-character `\n` escape** (17 bytes: `biopython>=1.83\n` as text) instead of a real newline; pip rejected it with `Invalid requirement: 'biopython>=1.83\\n'`. **Fix:** rewrote the file with a real trailing newline (16 bytes, `biopython>=1.83`). No scientific calculation was affected.
