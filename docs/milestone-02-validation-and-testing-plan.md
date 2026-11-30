# Milestone 02 — Scientific Validation and Testing Plan

Status: proposed plan for user approval. No tests are claimed as passed before execution.

## 1. Principles

- Every check listed below will only be reported as **passed** after it is actually executed; otherwise it will be reported as **failed** or **not performed**, with the exact error.
- Tests distinguish:
  - tests using the **official RCSB download** (only possible in an unrestricted network),
  - tests using the **verified mirror/local input** (SHA-256 `1f46555e…f0a838`, 79,623 bytes).
- No scientific calculation is modified unless a reproducible defect is identified.

## 2. Planned checks

### A. Static analysis (sequence statistics)

| # | Check | Pass criterion |
|---|---|---|
| A1 | Composition counts sum to chain length | sum of 20 counts + "other" == sequence length |
| A2 | Frequencies are normalized | frequencies sum to 1.0 (± floating-point tolerance) |
| A3 | Independent recomputation | recompute composition from the raw PDB ATOM/SEQRES records without Biopython; values must match the report exactly |
| A4 | Known-composition sanity check on 1UBQ | ubiquitin's composition is dominated by its characteristic residues; results reviewed qualitatively against the literature |

### B. Molecular weight

| # | Check | Pass criterion |
|---|---|---|
| B1 | Average and monoisotopic masses both computed and labeled | both present in report |
| B2 | Monoisotopic < average | monoisotopic value strictly lower (standard convention) |
| B3 | Independent recomputation | recompute from residue-mass tables in a standalone script; values must match within stated tolerance |
| B4 | Version provenance | Biopython version recorded in the report |

### C. Secondary structure (DSSP/mkdssp)

| # | Check | Pass criterion |
|---|---|---|
| C1 | mkdssp runs and produces an annotated mmCIF | exit code 0; `_struct_conf` present |
| C2 | Assignment coverage | every standard residue of chain A has an assignment |
| C3 | Qualitative sanity check | ubiquitin's known all-beta topology is reflected in a high strand content |
| C4 | Version provenance | mkdssp version recorded |

### D. Visualization

| # | Check | Pass criterion |
|---|---|---|
| D1 | Selected viewer loads the 1UBQ structure in the target embedding | structure renders; no load errors |
| D2 | Documented embed snippet | a minimal, copy-pasteable usage example committed under `docs/` |

### E. Repository-level

| # | Check | Pass criterion |
|---|---|---|
| E1 | `python -m compileall src` | clean |
| E2 | Fresh-environment reproduction | fresh clone + venv reproduces all reported values |
| E3 | Generated artifacts git-ignored | `git status` clean after a run |

## 3. Environment notes

- Official RCSB download remains unverifiable in the restricted sandbox; all executions in the sandbox will use the verified mirror input and will state this in the report. The maintainer should re-run the official-download variant in an unrestricted environment.
- Any failure will be reported verbatim, with the exact command and error, and no work will be silently altered.
