# BIOCORE

**Computational Biology & Protein Structure Analysis**

BIOCORE is a reproducible learning project. Milestone 01 downloads ubiquitin structure **PDB: 1UBQ**, parses the coordinate file with Biopython, and generates TXT and JSON reports.

> Scope: static coordinate-file analysis only. This milestone does not run molecular dynamics or predict protein function.

## Features
- Download PDB 1UBQ from RCSB.
- Parse the first coordinate model.
- Count standard amino-acid residues and represented atoms per chain.
- Extract amino-acid sequences.
- Calculate mean alpha-carbon crystallographic B-factor.
- Export JSON and TXT reports.

## Setup

Requires Python 3.9+.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m compileall src
python src/analyze_1ubq.py
```

Windows PowerShell activation: `.venv\\Scripts\\Activate.ps1`

## Generated local outputs
- `data/structures/1ubq.pdb`
- `reports/1ubq_report.txt`
- `reports/1ubq_report.json`

These generated files are ignored by Git by default.

## Data source
- [RCSB PDB: 1UBQ](https://www.rcsb.org/structure/1UBQ)
- [PDB download](https://files.rcsb.org/download/1UBQ.pdb)

## Scientific limitations
Only standard amino-acid residues with blank hetero flags are counted. The first coordinate model is analyzed. Atom counts include only atoms represented in the coordinate file. The mean C-alpha B-factor is crystallographic metadata; it is not equivalent to molecular-dynamics RMSF or a direct measurement of protein flexibility. No missing atoms are rebuilt, hydrogens/solvent are added, force field is assigned, or simulation is run.

See `docs/scientific-method.md`.

## Roadmap
1. Static PDB parsing and reports.
2. Sequence analysis, secondary-structure annotation and 3D visualization.
3. Evaluate molecular-system preparation and GROMACS feasibility on supported hardware.
4. Short, validated molecular-dynamics workflow on a suitable environment.

## Documentation

Milestone 01 documentation is organized by category in `docs/`, with a central index at `BIOCORE_RESEARCH_INDEX.md`:

- `docs/scientific-method.md` — methodology and limitations
- `docs/research-and-literature-review.md` — research and literature review
- `docs/architecture-and-design.md` — technical architecture
- `docs/implementation-notes.md` — implementation documentation
- `docs/experimental-results.md` — experimental results and data
- `docs/testing-validation-verification.md` — testing and verification reports
- `docs/errors-limitations-troubleshooting.md` — errors and limitations
- `docs/references-citations.md` — references and citations
- `docs/milestone-01-completion-report.md` — milestone completion report
- `docs/future-roadmap.md` — future improvements and research recommendations

## License
No license is included. Do not assume unrestricted reuse until a license is selected.
