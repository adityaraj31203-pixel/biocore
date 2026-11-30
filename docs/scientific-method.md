# Scientific method — Milestone 01

## Research question
What basic structural information can be extracted reproducibly from the first coordinate model of ubiquitin structure 1UBQ?

## Input
RCSB Protein Data Bank entry 1UBQ: https://www.rcsb.org/structure/1UBQ  
Coordinate download: https://files.rcsb.org/download/1UBQ.pdb

## Procedure
1. Download the coordinate file if a usable local copy is absent.
2. Parse it with Biopython `PDBParser`.
3. Select the first coordinate model.
4. Retain standard amino-acid residues with blank hetero flags.
5. Extract one-letter sequences and count represented atoms.
6. Calculate the arithmetic mean of available C-alpha B-factors.
7. Write JSON and TXT reports.

## Definitions
- **Residue count:** selected standard amino-acid residues.
- **Atom count:** atoms represented in the selected coordinate records.
- **Mean C-alpha B-factor:** arithmetic mean of B-factor fields for residues containing a C-alpha atom.

## Limitations
This is static coordinate-file analysis, not molecular dynamics. Crystallographic B-factors are influenced by experimental and model factors; they are not a direct substitute for MD RMSF. The script does not repair missing atoms/residues, infer unobserved coordinates, add hydrogens or solvent, assign protonation states or force fields, or prepare a simulation system.

Only the first coordinate model is analyzed. Results depend on the exact coordinate file. Keep the input and generated JSON report when documenting a run.
