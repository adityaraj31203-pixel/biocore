# Milestone 02 — 3D Visualization: Mol\* vs NGL Viewer Comparison

Status: comparative research for user approval. No viewer is implemented yet. Findings are external research findings verified against cited sources.

## 1. Verified facts about the two viewers

| Criterion | Mol\* | NGL Viewer |
|---|---|---|
| Role/status | Current standard viewer on the **RCSB PDB** website; joint development with **PDBe** | **Former** RCSB PDB viewer; mature and widely embedded |
| Engine | WebGL-based molecular-graphics engine | WebGL-based browser-first engine |
| Author lineage | Developed by Alex Rose | Developed by Alex Rose |
| Scale | Designed for very large complexes | Solid for typical entries; large complexes possible |
| Documentation | Newer, less documented, trickier docs | More documentation, extensive example galleries |
| Inputs | PDB and mmCIF | PDB and mmCIF |
| Python/Jupyter | Not the primary integration target | `nglview` package provides Jupyter integration |
| Rendering dependency | More tolerant | Cartoon rendering benefits from explicit HELIX/SHEET records; PDB-format corner cases (e.g., LINK/SSBOND beyond CONECT) are limited |
| Ecosystem risk | Actively maintained as the RCSB standard | Still maintained, but superseded at RCSB |

**Verified from sources:** RCSB's adoption of Mol\*; NGL's former RCSB role; the shared authorship lineage; NGL's `nglview` Python package; the HELIX/SHEET rendering caveat for PDB inputs.

## 2. Analysis

- **Alignment with the reference ecosystem:** Mol\* is the current RCSB PDB viewer. For a project whose data source is RCSB, Mol\* is the defensible default; using NGL for new development invites "why the older viewer?" questions. *(External research finding.)*
- **Integration effort:** NGL has more documentation and a mature Jupyter package (`nglview`); Mol\* is less documented, so implementation effort and trial-and-error may be higher, but it is the RCSB/PDBe-aligned choice.
- **Data-format caveat:** both handle PDB and mmCIF; the HELIX/SHEET caveat mainly affects NGL cartoon rendering of PDB files without those records. DSSP output in mmCIF (see `milestone-02-secondary-structure-dssp-methodology.md`) works well with both.

## 3. Recommendation (hypothesis — for user approval)

**Primary: Mol\*** — RCSB-aligned, current standard, suitable for repository-hosted interactive 3D viewing of 1UBQ.
**Alternative (only if Jupyter-notebook integration is a hard requirement): NGL Viewer via `nglview`.**

The final choice, and the exact embedding approach, will be confirmed in the approved implementation architecture. No code will be written until approval.

## 4. Scope boundary

Visualization in Milestone 02 is **rendering and inspection of the already-parsed 1UBQ structure**. It does not include MD trajectories, docking, or any dynamics-based rendering.
