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
    """Return descriptor rows and leakage-conscious Bemis-Murcko scaffold groups.

    RDKit returns an empty Bemis-Murcko scaffold for acyclic molecules. All such
    molecules are assigned to one shared group so they cannot be distributed
    independently across training and test partitions.
    """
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
        scaffolds.append(scaffold_smiles or "ACYCLIC")
    return descriptor_rows, scaffolds


def descriptor_metadata() -> dict[str, Any]:
    return {
        "engine": "RDKit",
        "descriptor_names": list(DESCRIPTOR_NAMES),
        "scaffold_grouping_policy": (
            "Bemis-Murcko scaffolds; all molecules with an empty scaffold "
            "share the ACYCLIC group."
        ),
    }
