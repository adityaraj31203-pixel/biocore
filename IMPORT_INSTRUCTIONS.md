# Import instructions for Arina AI

Target repository: https://github.com/adityaraj31203-pixel/biocore

Extract this ZIP and place files at the matching repository-relative paths. Do not upload the outer ZIP as a single source file.

| ZIP path | GitHub destination | Action |
|---|---|---|
| `README.md` | `README.md` | Replace existing README |
| `requirements.txt` | `requirements.txt` | Add |
| `.gitignore` | `.gitignore` | Add |
| `src/analyze_1ubq.py` | `src/analyze_1ubq.py` | Add |
| `docs/scientific-method.md` | `docs/scientific-method.md` | Add |
| `data/structures/.gitkeep` | `data/structures/.gitkeep` | Add |
| `reports/.gitkeep` | `reports/.gitkeep` | Add |

Before committing:
1. Confirm repository is `adityaraj31203-pixel/biocore`.
2. Preserve `main` unless instructed otherwise.
3. Review every changed file.
4. Install dependencies: `python -m pip install -r requirements.txt`.
5. Syntax-check: `python -m compileall src`.
6. Run: `python src/analyze_1ubq.py` in an internet-connected Python environment.
7. Confirm TXT and JSON reports are generated and values originate from the downloaded PDB file.
8. Do not claim molecular dynamics has been performed.
9. Do not commit downloaded PDB data or generated reports unless the repository owner requests it.

Suggested commit message: `feat: add BIOCORE 1UBQ static protein structure analysis`

If any check fails, report the exact error and environment instead of silently changing the scientific method. Do not invent test results or completed milestones.
