# Milestone 02 — Sequence Analysis Methodology

Status: proposed methodology for user approval. Not yet implemented. Distinguishes verified facts from design choices.

## 1. Amino-acid composition

**Objective:** characterize the 1UBQ sequence by standard amino-acid composition.

**Method:**
1. Obtain the protein sequence per chain from the parsed structure (Milestone 01's `seq1` extraction, reused unchanged).
2. Count occurrences of each of the 20 standard amino acids.
3. Compute frequency (count / total residues) and percentage per residue type.
4. Report counts, frequencies, and percentages in the JSON report; summarize the most/least abundant residues in the TXT report.

**Verified-basis:** 20 standard amino acids; descriptive statistics only. Composition is **not** a function predictor — this will be stated in the report limitations.

**Edge cases to handle:**
- Non-standard residues (e.g., MSE, SEC) are excluded from the 20-letter composition but reported separately as "other" if present (1UBQ has none among standard chains, but the code must not silently drop them).
- Empty chain guard.

## 2. Molecular-weight calculation

**Objective:** compute the protein's molecular weight deterministically and reproducibly.

**Method:**
1. Compute molecular weight from the chain sequence using Biopython's `Bio.SeqUtils.molecular_weight`.
2. Report **both** conventions, explicitly labeled:
   - **average** mass (chemical/average atomic weights),
   - **monoisotopic** mass (most-abundant isotopes).
3. Include the method/parameter used in the JSON report so results are traceable.

**Verified-basis:** the two-convention distinction is standard. **Hypothesis to validate at implementation time:** verify the exact masses returned by the installed Biopython version against its documented residue-mass tables, and record the version in the report.

**Edge cases:** sequence with non-standard codes — Biopython's helper defines behavior for `X`/unknown; the report must state how unknowns were treated (not silently assigned).

## 3. Sequence statistics

**Objective:** basic descriptive statistics for each chain sequence.

**Method — compute and report:**
- Length (number of residues).
- Counts of each amino acid (feeds composition above).
- Hydrophobic vs. polar vs. charged group counts, using the standard grouping:
  - **Hydrophobic:** A, V, L, I, F, W, M, P (grouping is a convention — will be documented as such).
  - **Polar/uncharged:** G, S, T, C, Y, N, Q.
  - **Charged (+/-):** K, R, H (basic); D, E (acidic).
- Sequence identifier and source (PDB ID, model index) for provenance.

**Classification:** group counts are convention-based descriptive statistics — labeled as convention in the report, not as a physicochemical measurement.

## 4. Output contract

All three analyses produce a single JSON report plus a human-readable TXT report, following the Milestone 01 pattern:
- `reports/1ubq_sequence_report.json` / `reports/1ubq_sequence_report.txt`.
- Every numeric value traceable to the input file; timestamps and method versions included.

## 5. Scope boundary

This milestone performs **sequence-level descriptive analysis only**. It does not predict secondary structure from sequence, does not perform alignment, and does not run dynamics. Structural annotation is handled separately via DSSP (see `milestone-02-secondary-structure-dssp-methodology.md`), and visualization via the approved viewer choice (see `milestone-02-visualization-molstar-vs-ngl.md`).
