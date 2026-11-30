# Milestone 02 — Secondary-Structure Methodology (DSSP / mkdssp)

Status: proposed methodology for user approval. Not yet implemented.

## 1. Verified background (from tool documentation)

- **DSSP** was designed by **Wolfgang Kabsch and Chris Sander** to standardize secondary-structure assignment for PDB entries.
- **mkdssp calculates DSSP assignments from a 3D structure; it does not predict secondary structure.** A complete, valid coordinate file is required.
- The algorithm is based on **H-bond energy** calculations: the best two H-bonds per atom are used to assign the most likely secondary-structure class per residue.
- **Since version 4.0**, mkdssp also assigns **PPII helices**.
- Current mkdssp default output is an **annotated mmCIF** file with assignments in the `_struct_conf` category (legacy fixed-format text output is the older behavior).

## 2. Proposed method

1. **Input:** the parsed coordinate file (`data/structures/1ubq.pdb` or a downloaded mmCIF variant).
2. **Execution:** run `mkdssp` on the input to produce a DSSP-annotated mmCIF file.
3. **Parsing:** read the `_struct_conf` assignments back with Biopython's mmCIF parser (`MMCIFParser`), mapping per-residue secondary-structure classes (H = alpha-helix, E = beta-strand, C = coil, plus turn/bend classes and PPII where assigned) to the corresponding residues.
4. **Reporting:** per-chain secondary-structure content as counts and percentages (e.g., % helix, % strand, % coil), with the DSSP version recorded for provenance.

## 3. Decision points (for user approval)

- **Tool delivery:** `mkdssp` is a C-based binary (also available via conda `dssp` package). Implementation must pin an installation method and record the exact version in the report.
- **Input format:** PDB input is accepted by mkdssp; mmCIF is the more robust deposition format. Prefer mmCIF download for annotation if straightforward; fall back to the local PDB copy otherwise. Document the choice.
- **Residue mapping:** assignments are made on the annotated file's residue numbering; the report must state the mapping used between DSSP-assigned residues and the chain sequences reported in the sequence statistics.

## 4. Known limitations and cautions

- **Static annotation, not prediction:** DSSP assigns structure from coordinates; results depend entirely on the input coordinate file and its completeness (no rebuilding of missing atoms is performed).
- DSSP assignments reflect the **crystallographic model**, not dynamic behavior.
- Version-dependent behavior (e.g., PPII assignment since 4.0) must be pinned in the environment and recorded.
- If the official RCSB download remains unavailable in the sandbox, DSSP runs use the same verified mirror input (SHA-256 `1f46555e…f0a838`) — this will be stated in every affected report.

## 5. Validation hooks

- Ubiquitin is a well-characterized all-beta protein: the DSSP run's structural content (high beta-strand content) provides a qualitative sanity check against known ubiquitin topology. This is a **qualitative sanity check**, not a substitute for careful output inspection; results will be reviewed against the coordinate file before being reported.
