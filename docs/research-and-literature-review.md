# Scientific Research and Literature Review — Milestone 01

Status: external research findings compiled from verified primary sources; no fabricated content.

## Ubiquitin and 1UBQ (external research findings — verified against the PDB header)

- **Ubiquitin** is a highly conserved 76-amino-acid protein involved in targeted protein degradation and other regulatory processes across eukaryotes. *(External research finding; consistent with the 1UBQ entry.)*
- **1UBQ** is an X-ray crystal structure of human ubiquitin refined at 1.8 Å resolution, by S. Vijay-Kumar, C. E. Bugg, and W. J. Cook (1987).
  - Verified from the coordinate file header of 1UBQ:
    - `HEADER    CHROMOSOMAL PROTEIN   02-JAN-87   1UBQ`
    - `TITLE     STRUCTURE OF UBIQUITIN REFINED AT 1.8 ANGSTROMS RESOLUTION`
    - `COMPND   3 CHAIN: A`
    - `JRNL  TITL   STRUCTURE OF UBIQUITIN REFINED AT 1.8 A RESOLUTION.` — *J. Mol. Biol.* V. 194, 531, 1987; PMID 3041007; DOI 10.1016/0022-2836(87)90679-6.
  - The file contains a single protein chain (A), 76 residues (numbered 1–76), 602 protein ATOM records, and 58 HETATM records (waters).

## Crystallographic B-factors (external research finding — applied as documented method)

- The **B-factor** (Debye–Waller factor) in a crystallographic coordinate file quantifies the mean-square displacement of an atom from its average position; in practice it reflects a combination of true atomic mobility and experimental/model uncertainty.
- **Verified methodological caution:** a mean C-alpha B-factor derived from a static coordinate file is crystallographic metadata. It is **not** equivalent to an MD-derived RMSF and is not a direct measurement of protein flexibility. This project computes it as descriptive statistics only; no molecular dynamics is performed.

## PDB format and Biopython (technical background)

- The PDB coordinate format is a fixed-column text format. Biopython's `PDBParser` parses it into `Structure`/`Model`/`Chain`/`Residue`/`Atom` objects.
- `Bio.PDB.Polypeptide.is_aa(residue, standard=True)` identifies standard amino-acid residues; `Bio.SeqUtils.seq1` converts three-letter residue names to one-letter codes.

## Classification of statements in this document

- **Verified facts:** 1UBQ header metadata quoted above; file composition (602 ATOM, 58 HETATM, 76 residue numbers).
- **External research findings:** ubiquitin biology; B-factor physical interpretation; literature citation details.
- **Hypotheses/assumptions:** none beyond documented method assumptions (see `scientific-method.md`).
- **Known limitations:** see `errors-limitations-troubleshooting.md` and `scientific-method.md`.
