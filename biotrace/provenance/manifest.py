"""Minimal, typed experiment manifest.

This schema is an initial scaffold. It will be refined after the literature review
and experimental protocol have been assessed.
"""

from datetime import datetime, timezone
from hashlib import sha256
import json
from typing import Any


def canonical_json_sha256(payload: dict[str, Any]) -> str:
    """Return a deterministic SHA-256 digest for a JSON-compatible mapping."""
    encoded = json.dumps(
        payload,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    ).encode("utf-8")
    return sha256(encoded).hexdigest()


def new_manifest(
    *,
    experiment_id: str,
    code_revision: str,
    dataset_id: str,
    dataset_version: str,
    model_id: str,
    model_version: str,
    parameters: dict[str, Any],
    random_seed: int,
) -> dict[str, Any]:
    """Create a basic experiment record; values must be populated from actual runs."""
    manifest: dict[str, Any] = {
        "schema_version": "0.1.0",
        "experiment_id": experiment_id,
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "code_revision": code_revision,
        "dataset": {"id": dataset_id, "version": dataset_version},
        "model": {"id": model_id, "version": model_version},
        "parameters": parameters,
        "random_seed": random_seed,
        "environment": {},
        "metrics": {},
        "evidence_references": [],
        "status": "created",
    }
    manifest["manifest_sha256"] = canonical_json_sha256(manifest)
    return manifest
