# Errors, Limitations and Troubleshooting — Milestone 01

Status: actual issues encountered, their resolution, and documented limitations.

## Errors encountered and resolutions

### 1. Malformed `requirements.txt` (resolved)

- **Symptom:** `pip install -r requirements.txt` failed with `ERROR: Invalid requirement: 'biopython>=1.83\\n'`.
- **Root cause:** the file shipped in the Google Drive import pack contained a **literal two-character `\n` escape** instead of a real newline (17 bytes instead of 16).
- **Fix:** rewrote the file as `biopython>=1.83` with a real trailing newline. Verified byte-for-byte and re-tested (install succeeded).
- **Impact:** packaging-only; no scientific calculation was affected.

### 2. Official RCSB download blocked in the development sandbox (environmental, not a defect)

- **Symptom:** `urllib.error.URLError: <urlopen error TLS/SSL connection has been closed (EOF) (_ssl.c:992)>` when the script attempted `https://files.rcsb.org/download/1UBQ.pdb`.
- **Root cause:** the sandbox restricts outbound network access to `github.com`, `codeload.github.com`, `api.github.com`, `registry.npmjs.org`, `pypi.org`, and `files.pythonhosted.org`; `files.rcsb.org` is not reachable.
- **Behavior:** the script fails cleanly and writes no partial file — the designed behavior.
- **Workaround used:** a verified local copy of the official 1UBQ coordinates (GitHub-hosted mirror) was placed at `data/structures/1ubq.pdb`; the script's local-copy-first logic then ran the full analysis. Provenance and SHA-256 documented in `experimental-results.md`.
- **Remaining action for maintainer:** run `python src/analyze_1ubq.py` in an internet-connected environment to exercise the official download path.

### 3. System Python pip blocked by PEP 668 (resolved)

- **Symptom:** `pip install` into the system interpreter refused with "externally-managed-environment".
- **Fix:** created a project virtualenv (`python -m venv .venv`), per the README's documented setup.

## Known limitations

1. **Static analysis only** — no molecular dynamics; no simulation, no force-field assignment, no system preparation.
2. **Crystallographic B-factor ≠ dynamics** — the mean C-alpha B-factor is descriptive crystallographic metadata, not MD RMSF.
3. **Standard residues only** — waters, ions, and non-standard residues are excluded from counts.
4. **First coordinate model only** — multi-model files are analyzed at model index 0.
5. **Represented atoms only** — missing atoms are not rebuilt; hydrogens absent from the entry are not added.
6. **Global mean B-factor** — reported across all chains; per-chain breakdown not produced (unambiguous for the single-chain 1UBQ entry).
7. **Mirror-sourced input in sandbox validation** — analysis results validated against a verified mirror copy, not a direct RCSB download.
