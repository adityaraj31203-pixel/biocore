# Milestone 02 — Scientific Literature Review: Sequence Analysis and 3D Visualization

Status: external research findings, verified against cited primary/tool sources. No fabricated citations.

## 1. Amino-acid composition and sequence statistics

- **Verified fact (biochemistry):** proteins are polymers of 20 standard amino acids; composition statistics (counts, frequencies, mole fractions) are standard descriptive descriptors of a sequence. Ubiquitin (1UBQ, 76 residues) is a compact, globular protein dominated by hydrophobic and polar residues — composition will be computed as descriptive statistics, not as a predictor of function. *(External research finding applied as methodology.)*
- **Methodology sources:** standard residue-counting and one-letter-code conventions are implemented via Biopython (`Bio.SeqUtils.seq1`, `Bio.PDB.Polypeptide.is_aa`), already exercised and verified in Milestone 01.

## 2. Molecular-weight calculation

- **Verified fact:** protein molecular weight is computed from residue masses. Two standard conventions exist:
  - **Average (chemical) masses** — used for routine biochemical estimates.
  - **Monoisotopic masses** — based on the most abundant isotope of each element; used in mass-spectrometry contexts and gives slightly lower values.
- **Methodology decision (hypothesis, for approval):** compute both, using Biopython's residue-mass tables (`Bio.SeqUtils.molecular_weight` with `seq` and appropriate `monoisotopic` flag). Differences between the two conventions will be reported explicitly. *(To be validated against the tool's documented tables during implementation.)*

## 3. Secondary-structure assignment — DSSP / mkdssp

- **DSSP** (Database of Secondary Structure Assignments) was designed by **Wolfgang Kabsch and Chris Sander** to standardize secondary-structure assignment for PDB entries. **Verified from tool documentation (PDB-REDO/dssp, mkdssp man pages):**
  - `mkdssp` **calculates** DSSP entries from PDB entries — it **does not predict** secondary structure; it requires a full, valid 3D structure.
  - The algorithm computes H-bond energies between atoms and uses the best two H-bonds per atom to assign the most likely secondary-structure class per residue.
  - Since version 4.0, mkdssp also assigns **PPII (polyproline II) helices**.
  - Current `mkdssp` output is an **annotated mmCIF** file storing assignments in the `_struct_conf` category (the original DSSP program wrote a fixed-format text file).
- **Caveat (verified):** PDB is a "working format," not a deposition format; mmCIF is the deposition format. DSSP output in mmCIF is therefore the better interchange for downstream annotation.

## 4. 3D visualization — Mol\* vs NGL Viewer

**Verified from current sources (Bioinformatics Stack Exchange; tool documentation):**

| Criterion | Mol\* | NGL Viewer |
|---|---|---|
| Status | Current viewer used by RCSB PDB; collaboration with PDBe | Former RCSB PDB viewer |
| Scale | Handles very large complexes | Solid, browser-first WebGL engine |
| Documentation | Less documented, newer | Better documented; larger gallery of examples |
| Python integration | Not the primary target | `nglview` package for Jupyter |
| Rendering caveat | — | Cartoon rendering benefits from explicit HELIX/SHEET records; PDB-format corner cases (LINK/SSBOND) limited — CONECT handled |
| Authorship lineage | Built by Alex Rose (same lineage as NGL) | Built by Alex Rose |

- **Reviewer-practice note (external finding):** choosing NGL over Mol\* for a new project may attract "why the older tool?" criticism, since Mol\* is now the RCSB standard.
- **Preliminary recommendation (hypothesis, for approval):** Mol\* for repository-hosted interactive visualization (RCSB-aligned standard); NGL/`nglview` only if Jupyter-notebook integration is the priority. Final decision deferred to the architecture review.

## 5. Classification of statements

- **Verified facts:** DSSP authorship, H-bond-based algorithm, "does not predict," PPII since 4.0, mmCIF `_struct_conf` output; Mol\*/NGL status and lineage as stated in cited sources.
- **External research findings:** the visualization comparison table contents; the reviewer-practice note.
- **Hypotheses/assumptions:** the composition/MW methodology choices and the Mol\* recommendation — all subject to architecture approval.
- **Known limitations:** PDB-format parsing corner cases for viewers; mirror-based 1UBQ input in the sandbox.

## References

1. PDB-REDO/dssp — mkdssp documentation: https://github.com/PDB-REDO/dssp/blob/trunk/doc/mkdssp.md
2. mkdssp man page (mankier): https://www.mankier.com/1/mkdssp
3. mkdssp man page (Ubuntu): https://manpages.ubuntu.com/manpages/focal/man1/mkdssp.1.html
4. Bioinformatics Stack Exchange — "What tool RCSB and AlphaFold use to visualize 3D structures?": https://bioinformatics.stackexchange.com/questions/18286
5. Bioinformatics Stack Exchange — "How to draw a 3d structure using 3d coordinates from pdb file?": https://bioinformatics.stackexchange.com/questions/15676
