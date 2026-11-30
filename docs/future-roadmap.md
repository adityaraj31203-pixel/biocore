# Future Improvements and Research Recommendations — BIOCORE

Status: recommendations derived from Milestone 01 findings. Clearly marked as plans/hypotheses, not completed work.

## Confirmed roadmap (from project README)

1. ✅ **Milestone 01 — Static PDB parsing and reports** (complete and verified).
2. ⏭ **Milestone 02 — Sequence analysis, secondary-structure annotation and 3D visualization.** Build on the verified 1UBQ foundation: secondary-structure assignment (e., DSSP), sequence statistics, and lightweight 3D visualization — keeping the same report-generation pattern and the "static analysis only" scientific framing.
3. ⏭ **Milestone 03 — Molecular-system preparation and GROMACS feasibility** on supported hardware (research/evaluation phase).
4. ⏭ **Milestone 04 — Short, validated molecular-dynamics workflow** on a suitable environment (only after Milestone 03 feasibility is established; MD results must never be confused with static analysis).

## Technical recommendations (hypotheses — to be validated, not claims)

- **Per-chain B-factor reporting:** add chain-level mean C-alpha B-factor to the reports; low cost, improves interpretability for multi-chain entries.
- **Reproducibility harness:** a small script/CI step that re-runs the pipeline and compares outputs to stored reference values (except the timestamped field).
- **Download-path CI coverage:** exercise the official RCSB download in an unrestricted environment to close the one check that could not be performed in the development sandbox.
- **Citation discipline:** keep `docs/references-citations.md` current; every new method must cite its source.
- **Documentation sync discipline:** with each milestone, update `BIOCORE_RESEARCH_INDEX.md`, commit repository docs, and archive the same documents to the Google Drive `BIOCORE` folder.

## Research recommendations (hypotheses — for future investigation)

- Compare 1UBQ B-factor-derived flexibility descriptors against ensemble/NMR entries to illustrate the limits of static B-factors (educational, clearly labeled as methodology study, not MD).
- Evaluate secondary-structure assignment tools for Milestone 02 and document method choices in `docs/scientific-method.md`.
