# Technical Architecture and Design Decisions — Milestone 01

Status: design documentation based on the actual implemented and verified code.

## Repository layout

```
biocore/
├── README.md                     # project overview and usage
├── requirements.txt              # biopython>=1.83
├── .gitignore                   # excludes generated artifacts (PDB data, reports, venv)
├── BIOCORE_RESEARCH_INDEX.md    # central research/documentation index
├── IMPORT_INSTRUCTIONS.md       # provenance of the imported package
├── src/
│   └── analyze_1ubq.py          # Milestone 01 analysis pipeline
├── data/structures/             # input coordinate files (git-ignored)
├── docs/                        # methodology + documentation set
└── reports/                     # generated TXT/JSON reports (git-ignored)
```

## Pipeline architecture

`src/analyze_1ubq.py` is a single-module, dependency-light pipeline:

1. `download_structure()` — if no usable local copy (> 1000 bytes) exists, downloads the PDB entry from `https://files.rcsb.org/download/1UBQ.pdb` with a descriptive User-Agent, validates the content contains `ATOM` records, and writes it to `data/structures/1ubq.pdb`.
2. `analyze_structure()` — parses the first coordinate model with `PDBParser(QUIET=True)`; retains standard amino-acid residues with blank hetero flags; per chain computes residue count, represented atom count, and one-letter sequence (`seq1` with `UNK -> X`); collects C-alpha B-factors and computes their arithmetic mean.
3. `save_reports()` — writes a machine-readable JSON report and a human-readable TXT report to `reports/`.

## Design decisions

- **Single module, stdlib + Biopython only** — minimal dependency surface, maximal reproducibility.
- **Local-copy-first download** — avoids redundant network fetches and supports offline re-runs; the downloaded coordinate file stays on disk for provenance.
- **Downloaded-content sanity check** — rejects responses that do not look like a PDB coordinate file before writing.
- **Standard residues only** — waters/ions (HETATM) and non-standard residues are excluded from protein counts; this is a deliberate, documented scope decision.
- **First coordinate model only** — matches the documented method; explicit in both reports.
- **Artifacts git-ignored** — the coordinate file and generated reports remain reproducible locally without polluting version control; the code and documentation are what Git tracks.
- **JSON + TXT dual reporting** — machine-readable data and human-readable summary from a single computation, so the two cannot disagree.

## Environment

- Python 3.9+ (validated on Python 3.11.2), Biopython >= 1.83 (validated on 1.88), NumPy (Biopython dependency).
- Virtual environments are the supported install path (system Python may be externally managed).
