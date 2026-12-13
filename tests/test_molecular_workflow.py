import pytest

from biotrace.molecular.descriptors import describe_smiles


def test_rdkit_dependency_or_descriptor_contract() -> None:
    try:
        import rdkit  # noqa: F401
    except ImportError:
        with pytest.raises(RuntimeError, match="RDKit is required"):
            describe_smiles(["CCO"])
        return
    descriptors, scaffolds = describe_smiles(["CCO"])
    assert len(descriptors) == 1
    assert len(descriptors[0]) == 7
    assert descriptors[0][-1] == 0.0
    assert len(scaffolds) == 1


def test_ring_count_descriptor_for_cyclic_molecule() -> None:
    descriptors, _ = describe_smiles(["c1ccccc1"])
    assert descriptors[0][-1] == 1.0


def test_acyclic_molecules_share_one_scaffold_group() -> None:
    try:
        import rdkit  # noqa: F401
    except ImportError:
        pytest.skip("RDKit is an optional scientific dependency.")

    _, scaffolds = describe_smiles(["CCO", "CCN", "CCC"])
    assert scaffolds == ["ACYCLIC", "ACYCLIC", "ACYCLIC"]
