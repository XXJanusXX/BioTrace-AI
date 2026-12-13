from biotrace.provenance.manifest import canonical_json_sha256, new_manifest


def test_canonical_hash_is_order_independent() -> None:
    assert canonical_json_sha256({"a": 1, "b": 2}) == canonical_json_sha256(
        {"b": 2, "a": 1}
    )


def test_new_manifest_contains_traceability_fields() -> None:
    manifest = new_manifest(
        experiment_id="example-001",
        code_revision="unknown",
        dataset_id="example-dataset",
        dataset_version="unfrozen",
        model_id="baseline",
        model_version="untrained",
        parameters={"illustrative": True},
        random_seed=42,
    )

    assert manifest["schema_version"] == "0.1.0"
    assert manifest["dataset"]["id"] == "example-dataset"
    assert manifest["model"]["id"] == "baseline"
    assert manifest["random_seed"] == 42
    assert len(manifest["manifest_sha256"]) == 64
