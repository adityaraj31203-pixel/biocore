# Testing, Validation and Verification Reports — Milestone 01

Status: actual executed tests; successful, failed, and not-performable checks are clearly distinguished. No test results are fabricated.

## Test environment

- Python 3.11.2; virtualenv-based install (system pip is externally managed — PEP 668)
- Biopython 1.88 (satisfies `biopython>=1.83`); NumPy 2.4.6
- Two execution contexts: (A) the development workspace, (B) a fresh clone of the committed repository from GitHub with a new virtualenv

## Integration validation (context A)

| # | Check | Command | Result |
|---|---|---|---|
| 1 | Syntax validation | `python -m compileall src` | ✅ PASS |
| 2 | Dependency install | `pip install -r requirements.txt` | ❌ **FAILED as shipped** (literal `\n` in file) → ✅ PASS after fix |
| 3 | PDB download from official RCSB | script download path | ⚠️ **Not performable in sandbox** — `files.rcsb.org` blocked; script raises `URLError` and writes no partial file |
| 4 | Full analysis run (local verified input) | `python src/analyze_1ubq.py` | ✅ PASS — 1 chain, 76 residues, 602 atoms |
| 5 | TXT report generation | inspect `reports/1ubq_report.txt` | ✅ PASS |
| 6 | JSON report generation | inspect `reports/1ubq_report.json` | ✅ PASS |

## Independent post-integration verification (fresh clone, context B)

| # | Check | Result |
|---|---|---|
| 1 | Commit `4c62b55546877658035a8dcb87a443c5cdaa0e79` present locally and on remote branch `arena/c40231c6-biocore` | ✅ Confirmed (`git ls-remote` + GitHub API) |
| 2 | Remote file tree equals reported 8 files | ✅ Exact match |
| 3 | Committed `requirements.txt` valid newline + declaration | ✅ 16 bytes, real `\n`, `biopython>=1.83`; local and remote blobs identical |
| 4 | Fresh-clone dependency install from committed file | ✅ `biopython-1.88 numpy-2.4.6` |
| 5 | Official RCSB download attempt in fresh environment | ⚠️ Blocked by sandbox network policy (`URLError: TLS/SSL connection has been closed (EOF)`); **mirror/local input used instead** |
| 6 | Fresh-env analysis run (local input) | ✅ PASS — identical outputs |
| 7 | Chain count vs independent raw-record recomputation | ✅ 1 = 1 |
| 8 | Residue count vs independent recomputation | ✅ 76 = 76 |
| 9 | Protein atom count vs independent recomputation | ✅ 602 = 602 |
| 10 | Extracted sequence vs independent SEQRES recomputation | ✅ exact match |
| 11 | Mean C-alpha B-factor vs independent recomputation | ✅ 10.583684210526314 = 10.583684210526314 |

**Independent recomputation method:** the five quantities were recomputed directly from the raw PDB text columns in a standalone script (no Biopython), then compared to the generated JSON report.

## Summary

- **Passed:** all validation and verification checks that were performable in the sandbox.
- **Failed and fixed:** the malformed `requirements.txt` (packaging defect, not scientific).
- **Not performable here:** the official RCSB download path (network restriction). To be exercised by the maintainer in an unrestricted environment.

## Test provenance classification

- **Official RCSB download tests:** not performed (sandbox-blocked); exact error recorded above.
- **Mirror/local-file tests:** all analysis and verification runs in this sandbox used the verified local input (SHA-256 in `experimental-results.md`).
