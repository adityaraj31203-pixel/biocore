# Milestone 02 — Dependency and Environment Analysis

Status: analysis of the current environment and the proposed Milestone 02 dependency set. For user approval.

## 1. Current environment (verified)

| Component | Value | How verified |
|---|---|---|
| Python | 3.11.2 | `python3 --version` |
| Biopython | 1.88 | installed in project venv; satisfies `requirements.txt` (`biopython>=1.83`) |
| NumPy | 2.4.6 | Biopython dependency, installed |
| pip strategy | project virtualenv | system pip is externally managed (PEP 668); venv is the supported path |

## 2. Proposed Milestone 02 dependency set

| Dependency | Purpose | Status / risk |
|---|---|---|
| **biopython** (already required) | parsing, `seq1`, `molecular_weight`, mmCIF reading | present; version pinned as `>=1.83` |
| **mkdssp / dssp** | secondary-structure assignment | **New**: C binary; delivery options: conda package `dssp`, or system package. Must be pinned and its version recorded in reports. Not installable via plain pip — environment provisioning step required |
| **Mol\*** (if approved) | 3D visualization | browser-side library (no Python dependency); loaded via CDN or vendored assets in the embedding page |
| **NGL Viewer / nglview** (alternative) | 3D visualization or Jupyter integration | `nglview` would add a Python/Jupyter dependency if chosen |

## 3. Risks and mitigations

- **mkdssp availability:** the sandbox may not have `mkdssp` installed, and package installation may be restricted. Mitigation: document the exact provisioning command; if unavailable in the sandbox, mark DSSP checks as **not performed** rather than fabricating results.
- **mmCIF parsing:** Biopython's `MMCIFParser` is required for reading DSSP-annotated mmCIF output; it is part of Biopython (no new dependency) but must be exercised in testing.
- **Visualization embedding:** no new Python dependency if Mol\* is used via CDN; vendored assets keep the project self-contained (trade-off: repository size). Decision deferred to architecture approval.
- **Pinning:** exact versions of every tool used will be recorded in each report for reproducibility.

## 4. Recommendation (for approval)

Keep Python dependencies minimal: Biopython only for analysis; add `mkdssp` via a documented, version-pinned provisioning step; visualization as a browser-side asset with no new Python dependency. This mirrors the Milestone 01 philosophy of a minimal, reproducible dependency surface.
