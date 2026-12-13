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
    assert len(scaffolds) == 1
