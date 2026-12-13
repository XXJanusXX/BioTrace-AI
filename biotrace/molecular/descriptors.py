"""RDKit molecular descriptor and scaffold utilities."""

from __future__ import annotations

from typing import Any

DESCRIPTOR_NAMES = (
    "MolWt",
    "MolLogP",
    "TPSA",
    "NumHDonors",
    "NumHAcceptors",
    "NumRotatableBonds",
    "RingCount",
)


def describe_smiles(smiles_values: list[str]) -> tuple[list[list[float]], list[str]]:
    """Return descriptor rows and Bemis-Murcko scaffold groups."""
    try:
        from rdkit import Chem
        from rdkit.Chem import Descriptors, Lipinski, rdMolDescriptors
        from rdkit.Chem.Scaffolds import MurckoScaffold
    except ImportError as exc:
        raise RuntimeError(
            "RDKit is required for molecular processing. Install the optional science dependencies."
        ) from exc

    descriptor_rows: list[list[float]] = []
    scaffolds: list[str] = []
    for index, smiles in enumerate(smiles_values, start=1):
        molecule = Chem.MolFromSmiles(smiles)
        if molecule is None:
            raise ValueError(f"Invalid SMILES at data row {index}: {smiles!r}")
        descriptor_rows.append(
            [
                float(Descriptors.MolWt(molecule)),
                float(Descriptors.MolLogP(molecule)),
                float(rdMolDescriptors.CalcTPSA(molecule)),
                float(Lipinski.NumHDonors(molecule)),
                float(Lipinski.NumHAcceptors(molecule)),
                float(rdMolDescriptors.CalcNumRotatableBonds(molecule)),
                float(rdMolDescriptors.CalcRingCount(molecule)),
            ]
        )
        scaffold = MurckoScaffold.GetScaffoldForMol(molecule)
        scaffold_smiles = Chem.MolToSmiles(scaffold, canonical=True)
        scaffolds.append(scaffold_smiles or f"acyclic:{Chem.MolToSmiles(molecule)}")
    return descriptor_rows, scaffolds


def descriptor_metadata() -> dict[str, Any]:
    return {"engine": "RDKit", "descriptor_names": list(DESCRIPTOR_NAMES)}
