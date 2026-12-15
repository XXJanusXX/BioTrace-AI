"""Verification helpers for exported BioTrace-AI Evidence Passports."""

from __future__ import annotations

import json
from typing import Any

from biotrace.provenance.manifest import bytes_sha256, verify_manifest


def verify_passport(passport_bytes: bytes, *, source_bytes: bytes | None = None) -> dict[str, Any]:
    """Verify passport structure, manifest integrity, report integrity and optional input.

    A successful digest check establishes internal consistency only. It does not
    authenticate the source, author, execution environment, or scientific claims.
    """
    result: dict[str, Any] = {
        "valid_json": False,
        "overall_integrity": False,
        "valid_structure": False,
        "manifest_integrity": False,
        "report_integrity": False,
        "input_integrity": None,
        "checks": [],
        "limitations": [
            (
                "SHA-256 digests detect accidental or unauthorised content changes "
                "but do not prove who created the passport."
            ),
            (
                "Digest verification does not establish scientific validity, assay "
                "comparability, or model generalisation."
            ),
        ],
    }
    try:
        payload = json.loads(passport_bytes.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        result["checks"].append("Passport is not valid UTF-8 JSON.")
        return result
    result["valid_json"] = True
    if not isinstance(payload, dict):
        result["checks"].append("Passport root must be a JSON object.")
        return result

    report = payload.get("report")
    manifest = payload.get("provenance_manifest")
    if not isinstance(report, dict) or not isinstance(manifest, dict):
        result["checks"].append("Passport must contain report and provenance_manifest objects.")
        return result
    result["valid_structure"] = True

    result["manifest_integrity"] = verify_manifest(manifest)
    if not result["manifest_integrity"]:
        result["checks"].append("Manifest digest is missing or does not match its contents.")

    report_bytes = json.dumps(report, indent=2, sort_keys=True).encode("utf-8")
    expected_report_hash = manifest.get("output_sha256")
    result["report_integrity"] = (
        isinstance(expected_report_hash, str) and bytes_sha256(report_bytes) == expected_report_hash
    )
    if not result["report_integrity"]:
        result["checks"].append("Report digest is missing or does not match the exported report.")

    dataset = report.get("dataset")
    report_input_hash = dataset.get("sha256") if isinstance(dataset, dict) else None
    manifest_input_hash = manifest.get("input_sha256")
    input_hashes_agree = (
        isinstance(report_input_hash, str)
        and isinstance(manifest_input_hash, str)
        and report_input_hash == manifest_input_hash
    )
    if source_bytes is not None:
        result["input_integrity"] = (
            input_hashes_agree and bytes_sha256(source_bytes) == report_input_hash
        )
        if not result["input_integrity"]:
            result["checks"].append("Uploaded source CSV does not match the recorded input digest.")
    elif input_hashes_agree:
        result["checks"].append(
            "Input digest is internally consistent; source CSV not supplied for verification."
        )
    else:
        result["input_integrity"] = False
        result["checks"].append("Report and manifest input digests are missing or inconsistent.")

    result["overall_integrity"] = (
        result["valid_json"]
        and result["valid_structure"]
        and result["manifest_integrity"]
        and result["report_integrity"]
        and result["input_integrity"] is not False
    )
    return result
