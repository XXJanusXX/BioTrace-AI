import copy

from biotrace.provenance.manifest import (
    bytes_sha256,
    new_manifest,
    seal_manifest,
    verify_manifest,
)


def example_manifest() -> dict:
    return new_manifest(
        experiment_id="run-001",
        code_revision="abc123",
        dataset_id="dataset",
        dataset_version="v1",
        model_id="baseline",
        model_version="0.1",
        parameters={"seed": 42},
        random_seed=42,
    )


def test_new_manifest_is_sealed() -> None:
    assert verify_manifest(example_manifest())


def test_manifest_tampering_is_detected() -> None:
    manifest = example_manifest()
    manifest["random_seed"] = 7
    assert not verify_manifest(manifest)


def test_manifest_can_be_resealed_after_updates() -> None:
    manifest = example_manifest()
    manifest["input_sha256"] = bytes_sha256(b"dataset")
    sealed = seal_manifest(manifest)
    assert verify_manifest(sealed)


def test_missing_digest_is_not_valid() -> None:
    manifest = copy.deepcopy(example_manifest())
    manifest.pop("manifest_sha256")
    assert not verify_manifest(manifest)


def test_bytes_hash_is_stable() -> None:
    assert bytes_sha256(b"same") == bytes_sha256(b"same")
    assert bytes_sha256(b"same") != bytes_sha256(b"different")
