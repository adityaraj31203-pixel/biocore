# References, Citations and Source Links — Milestone 01

Status: actual sources used; no citations were invented.

## Primary data source

1. **RCSB Protein Data Bank — 1UBQ entry page**
   - URL: https://www.rcsb.org/structure/1UBQ
2. **1UBQ coordinate file download (official)**
   - URL: https://files.rcsb.org/download/1UBQ.pdb
   - Used as the declared source by `src/analyze_1ubq.py` (`PDB_URL` constant).

## Primary literature (cited in the 1UBQ header)

3. **Vijay-Kumar, S., Bugg, C. E., & Cook, W. J. (1987).** *Structure of ubiquitin refined at 1.8 Å resolution.* Journal of Molecular Biology, 194(3), 531–544.
   - Verified from the coordinate file header: PMID 3041007; DOI 10.1016/0022-2836(87)90679-6.

## Software and documentation

4. **Biopython** — PDB parsing (`Bio.PDB.PDBParser`, `Bio.PDB.Polypeptide.is_aa`, `Bio.SeqUtils.seq1`).
   - Project: https://biopython.org
   - Requirement: `biopython>=1.83` (validated with 1.88).

## Tools and data used during development

5. **GitHub-hosted mirror of the official 1UBQ coordinates** — used as the verified local input in the sandbox because `files.rcsb.org` was network-blocked.
   - URL: https://github.com/geohot/corona/blob/master/proteins/1ubq.pdb
   - Validated against the canonical 1UBQ header metadata before use; SHA-256 `1f46555ed47a7dd49b648d24ba63bfd23c5f0b74e974808b53defd1f23f0a838`.

## Classification

- Entries 1–3: **verified** (data source and literature cited by the coordinate file itself).
- Entry 4: **verified** (installed and exercised in testing).
- Entry 5: **verified** as a content-faithful mirror; used only as a sandbox workaround for the official source in entry 2.
