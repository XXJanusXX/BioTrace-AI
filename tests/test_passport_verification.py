from __future__ import annotations

import json

from biotrace.provenance.manifest import bytes_sha256, new_manifest, seal_manifest
from biotrace.provenance.verification import verify_passport


def _passport(source: bytes = b"smiles,label\nCCO,active\n") -> bytes:
    report = {
        "project": "BioTrace-AI",
        "experiment_id": "run-test",
        "dataset": {"filename": "sample.csv", "sha256": bytes_sha256(source)},
        "evaluation": {"metrics": {"f1_macro": 0.8}},
    }
    report_bytes = json.dumps(report, indent=2, sort_keys=True).encode("utf-8")
    manifest = new_manifest(
        experiment_id="run-test",
        code_revision="test-revision",
        dataset_id="sample.csv",
        dataset_version=bytes_sha256(source),
        model_id="test-model",
        model_version="1",
        parameters={"seed": 42},
        random_seed=42,
    )
    manifest.update(
        {
            "input_sha256": bytes_sha256(source),
            "output_sha256": bytes_sha256(report_bytes),
        }
    )
    manifest = seal_manifest(manifest)
    return json.dumps(
        {"report": report, "provenance_manifest": manifest}, indent=2, sort_keys=True
    ).encode("utf-8")


def test_passport_verifies_without_original_source() -> None:
    result = verify_passport(_passport())
    assert result["overall_integrity"] is True
    assert result["manifest_integrity"] is True
    assert result["report_integrity"] is True
    assert result["input_integrity"] is None


def test_passport_verifies_original_source_bytes() -> None:
    source = b"smiles,label\nCCO,active\n"
    result = verify_passport(_passport(source), source_bytes=source)
    assert result["overall_integrity"] is True
    assert result["input_integrity"] is True


def test_passport_rejects_wrong_original_source() -> None:
    result = verify_passport(_passport(), source_bytes=b"different source")
    assert result["overall_integrity"] is False
    assert result["input_integrity"] is False


def test_passport_detects_report_tampering() -> None:
    payload = json.loads(_passport())
    payload["report"]["evaluation"]["metrics"]["f1_macro"] = 0.1
    result = verify_passport(json.dumps(payload).encode("utf-8"))
    assert result["manifest_integrity"] is True
    assert result["report_integrity"] is False
    assert result["overall_integrity"] is False


def test_passport_detects_manifest_tampering() -> None:
    payload = json.loads(_passport())
    payload["provenance_manifest"]["random_seed"] = 7
    result = verify_passport(json.dumps(payload).encode("utf-8"))
    assert result["manifest_integrity"] is False
    assert result["overall_integrity"] is False


def test_passport_rejects_invalid_json() -> None:
    result = verify_passport(b"not json")
    assert result["valid_json"] is False
    assert result["overall_integrity"] is False
