"""BIOCORE Milestone 01: static analysis of ubiquitin PDB 1UBQ."""

from datetime import datetime, timezone
import json
from pathlib import Path
from urllib.request import Request, urlopen

from Bio.PDB import PDBParser
from Bio.PDB.Polypeptide import is_aa
from Bio.SeqUtils import seq1

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data" / "structures"
REPORT_DIR = ROOT / "reports"
PDB_ID = "1UBQ"
PDB_URL = f"https://files.rcsb.org/download/{PDB_ID}.pdb"
PDB_FILE = DATA_DIR / f"{PDB_ID.lower()}.pdb"


def download_structure():
    """Download the coordinate file if no usable local copy exists."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if PDB_FILE.exists() and PDB_FILE.stat().st_size > 1000:
        print(f"Using existing structure: {PDB_FILE}")
        return

    request = Request(
        PDB_URL,
        headers={"User-Agent": "BIOCORE/1.0 educational computational biology project"},
    )
    with urlopen(request, timeout=30) as response:
        content = response.read()

    if not content.strip() or b"ATOM" not in content[:10000]:
        raise RuntimeError("Downloaded content does not look like a valid PDB coordinate file.")

    PDB_FILE.write_bytes(content)
    print(f"Downloaded structure to {PDB_FILE}")


def analyze_structure():
    """Summarize standard protein residues in the first coordinate model."""
    parser = PDBParser(QUIET=True)
    structure = parser.get_structure(PDB_ID, str(PDB_FILE))
    models = list(structure.get_models())
    if not models:
        raise RuntimeError("No coordinate model found.")

    chain_results = []
    total_residues = 0
    total_atoms = 0
    ca_b_factors = []

    for chain in models[0]:
        residues = [
            residue for residue in chain
            if residue.id[0] == " " and is_aa(residue, standard=True)
        ]
        if not residues:
            continue

        sequence = "".join(
            seq1(residue.resname, custom_map={"UNK": "X"}) for residue in residues
        )
        atom_count = sum(len(list(residue.get_atoms())) for residue in residues)
        for residue in residues:
            if "CA" in residue:
                ca_b_factors.append(float(residue["CA"].get_bfactor()))

        chain_results.append({
            "chain": chain.id if chain.id.strip() else "(blank)",
            "residues": len(residues),
            "atoms": atom_count,
            "sequence": sequence,
        })
        total_residues += len(residues)
        total_atoms += atom_count

    if not chain_results:
        raise RuntimeError("No standard amino-acid protein chains found.")

    return {
        "project": "BIOCORE v1.0",
        "pdb_id": PDB_ID,
        "source": PDB_URL,
        "analysis_date_utc": datetime.now(timezone.utc).isoformat(),
        "models_in_file": len(models),
        "analyzed_model_index": 0,
        "protein_chain_count": len(chain_results),
        "total_protein_residues": total_residues,
        "total_protein_atoms": total_atoms,
        "mean_alpha_carbon_b_factor": (
            sum(ca_b_factors) / len(ca_b_factors) if ca_b_factors else None
        ),
        "chains": chain_results,
        "limitations": [
            "Static coordinate-file analysis only; no molecular dynamics is performed.",
            "Only standard amino-acid residues with blank hetero flags are counted.",
            "Only the first coordinate model is analyzed.",
            "Mean C-alpha B-factor is crystallographic metadata, not MD RMSF.",
        ],
    }


def save_reports(result):
    """Write JSON and human-readable TXT reports."""
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    json_path = REPORT_DIR / "1ubq_report.json"
    txt_path = REPORT_DIR / "1ubq_report.txt"
    json_path.write_text(json.dumps(result, indent=2), encoding="utf-8")

    lines = [
        "BIOCORE v1.0 — PROTEIN STRUCTURE REPORT",
        "=" * 48,
        f"PDB ID: {result['pdb_id']}",
        f"Source: {result['source']}",
        f"Analysis date (UTC): {result['analysis_date_utc']}",
        f"Models in file: {result['models_in_file']}",
        f"Analyzed model index: {result['analyzed_model_index']}",
        f"Protein chains: {result['protein_chain_count']}",
        f"Protein residues: {result['total_protein_residues']}",
        f"Protein atoms: {result['total_protein_atoms']}",
        f"Mean C-alpha B-factor: {result['mean_alpha_carbon_b_factor']}",
        "",
        "CHAIN DETAILS",
        "-" * 48,
    ]
    for chain in result["chains"]:
        lines.extend([
            f"Chain: {chain['chain']}",
            f"Residues: {chain['residues']}",
            f"Atoms: {chain['atoms']}",
            f"Sequence: {chain['sequence']}",
            "",
        ])
    lines.extend(["LIMITATIONS", *[f"- {item}" for item in result["limitations"]]])
    txt_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Saved: {json_path}")
    print(f"Saved: {txt_path}")


def main():
    download_structure()
    result = analyze_structure()
    save_reports(result)
    print("\nBIOCORE ANALYSIS COMPLETE")
    print(f"Chains: {result['protein_chain_count']}")
    print(f"Residues: {result['total_protein_residues']}")
    print(f"Atoms: {result['total_protein_atoms']}")


if __name__ == "__main__":
    main()
