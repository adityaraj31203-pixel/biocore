# Milestone 02 — Implementation Architecture (For User Approval)

Status: **PROPOSED — NOT APPROVED. No implementation will begin until the user reviews and approves this architecture.** Design decisions are hypotheses pending approval; verified facts are labeled.

## 1. Goal

Extend BIOCORE with Protein Sequence Analysis & 3D Visualization for the verified 1UBQ foundation, following the same principles as Milestone 01: minimal dependencies, reproducible static analysis, explicit provenance, and honest reporting of scope and limitations.

## 2. Module architecture

```
src/
├── biocore/
│   ├── __init__.py
│   ├── pdb_io.py          # reuse Milestone 01 download + parse logic (refactor of analyze_1ubq.py helpers)
│   ├── sequence_stats.py  # composition, molecular weight, sequence statistics
│   ├── secondary_structure.py  # mkdssp invocation + mmCIF assignment parsing
│   └── reporting.py       # shared JSON/TXT report writer (extracted from Milestone 01 pattern)
├── analyze_1ubq.py        # Milestone 01 entry point (kept working unchanged)
└── analyze_1ubq_sequences.py  # NEW Milestone 02 entry point
```

**Rationale:** extract the shared download/parse/report logic so Milestone 01 remains byte-compatible (its outputs are independently verified) while Milestone 02 builds on the same foundation. **Alternative (simpler, lower risk):** add `analyze_1ubq_sequences.py` as a standalone script that reuses `analyze_1ubq.py`'s helpers by import. Decision deferred to approval (preferred: standalone script first, package refactor only if maintainers want it).

## 3. Component designs

### 3.1 Sequence statistics (`sequence_stats.py`)

- Input: parsed `Structure` object (Milestone 01 parser output).
- Compute per chain: length; 20-residue composition counts; frequencies; group counts (hydrophobic/polar/charged, convention documented); average and monoisotopic molecular weight via `Bio.SeqUtils.molecular_weight`.
- Output: `reports/1ubq_sequence_report.json` + `.txt`, following the Milestone 01 dual-report pattern.

### 3.2 Secondary structure (`secondary_structure.py`)

- Run `mkdssp` on the coordinate file (provisioning and version pinning per the dependency analysis).
- Parse the annotated mmCIF with `MMCIFParser`; map `_struct_conf` assignments to chains.
- Output: per-chain secondary-structure counts/percentages into the same sequence report (or a dedicated `1ubq_secondary_structure_report.*`), with mkdssp version recorded.

### 3.3 Visualization

- **Primary choice: Mol\*** (RCSB-aligned standard; see comparison document).
- Deliverable: a single static embedding page (`visualization/1ubq.html`) that loads the verified local 1UBQ coordinate file with Mol\* and renders chain A; plus a documented snippet under `docs/`.
- No Python dependency; assets via CDN with a fallback note, or vendored assets if offline reproducibility is required (decision deferred to approval).

### 3.4 Reporting (`reporting.py`)

- One shared JSON/TXT writer so every report has consistent structure: project, inputs (with SHA-256), method versions, timestamps, results, limitations.

## 4. Data flow

```
1ubq.pdb (verified local / official RCSB)
  ├─ PDBParser ─→ Structure
  │     ├─ sequence extraction ─→ composition / MW / statistics
  │     └─ (coordinate file) ─→ mkdssp ─→ annotated mmCIF ─→ MMNCIFParser ─→ SS assignments
  └─ reporting ─→ reports/*.json + *.txt
visualization/1ubq.html ─→ Mol* render of the same coordinate file
```

## 5. Validation integration

- Implement the checks from `milestone-02-validation-and-testing-plan.md` as the acceptance criteria.
- Independent recomputation (no Biopython) for composition and molecular weight, as in Milestone 01.
- All sandbox runs use the verified mirror input (SHA-256 `1f46555e…f0a838`) and state this; official RCSB download remains an unverified-in-sandbox path.

## 6. Risk register

| Risk | Mitigation |
|---|---|
| mkdssp unavailable in sandbox | provisioning documented; report as "not performed", never fabricated |
| Package refactor breaks Milestone 01 outputs | keep `analyze_1ubq.py` unchanged; refactor only if explicitly approved |
| Viewer embedding issues | validate rendering in the preview/target environment before claiming success |
| Network restrictions | all tests clearly classified by input provenance |

## 7. Approval request

Please review and approve (or amend):
1. Module layout and the standalone-script-vs-package decision.
2. Mol\* as the visualization choice (vs NGL/nglview).
3. mkdssp provisioning approach.
4. The validation plan as acceptance criteria.

**Implementation starts only after approval.**
