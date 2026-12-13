"""Acquire a frozen, single-assay EGFR IC50 snapshot from ChEMBL.

This script deliberately preserves source records and does not create active/inactive
labels. Run it from the repository root; the downloaded data are external inputs and
must not be committed without an explicit licensing and repository-policy review.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import sys
import time
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

BASE_URL = "https://www.ebi.ac.uk/chembl/api/data"
TARGET_ID = "CHEMBL203"
ASSAY_ID = "CHEMBL944276"
EXPECTED_ACTIVITY_COUNT = 181
EXPECTED_TARGET_NAME = "Epidermal growth factor receptor"
EXPECTED_ORGANISM = "Homo sapiens"
EXPECTED_ASSAY_TYPE = "B"
EXPECTED_TARGET_TYPE = "SINGLE PROTEIN"
EXPECTED_ASSAY_DESCRIPTION = "Inhibition of human recombinant EGFR"

ACTIVITY_FIELDS = (
    "activity_id",
    "assay_chembl_id",
    "assay_description",
    "assay_type",
    "bao_format",
    "bao_label",
    "canonical_smiles",
    "data_validity_comment",
    "document_chembl_id",
    "document_journal",
    "document_year",
    "molecule_chembl_id",
    "parent_molecule_chembl_id",
    "potential_duplicate",
    "record_id",
    "relation",
    "standard_flag",
    "standard_relation",
    "standard_type",
    "standard_units",
    "standard_value",
    "pchembl_value",
    "target_chembl_id",
    "target_organism",
    "target_pref_name",
)

CSV_FIELDS = (
    "activity_id",
    "assay_chembl_id",
    "assay_description",
    "assay_type",
    "bao_format",
    "bao_label",
    "molecule_chembl_id",
    "parent_molecule_chembl_id",
    "canonical_smiles",
    "standard_type",
    "standard_relation",
    "standard_value",
    "standard_units",
    "pchembl_value",
    "data_validity_comment",
    "potential_duplicate",
    "standard_flag",
    "document_chembl_id",
    "document_journal",
    "document_year",
    "record_id",
    "target_chembl_id",
    "target_organism",
    "target_pref_name",
)


def request_json(path: str, params: dict[str, str] | None = None) -> dict[str, Any]:
    query = f"?{urlencode(params)}" if params else ""
    url = f"{BASE_URL}/{path}.json{query}"
    request = Request(url, headers={"User-Agent": "BioTrace-AI/0.1 dataset-curation"})
    for attempt in range(3):
        try:
            with urlopen(request, timeout=45) as response:
                return json.loads(response.read().decode("utf-8"))
        except (HTTPError, URLError, TimeoutError) as exc:
            if attempt == 2:
                raise RuntimeError(f"ChEMBL request failed: {url}: {exc}") from exc
            time.sleep(2**attempt)
    raise RuntimeError("Unreachable retry state.")


def validate_api_status(status: dict[str, Any]) -> None:
    if status.get("status") != "UP" or status.get("chembl_db_version") != "ChEMBL_37":
        raise RuntimeError(
            "ChEMBL release contract failed: expected API status UP and ChEMBL_37; "
            f"observed status={status.get('status')!r}, "
            f"version={status.get('chembl_db_version')!r}. Do not silently use a new release."
        )


def first_record(payload: dict[str, Any], key: str) -> dict[str, Any]:
    records = payload.get(key)
    if not isinstance(records, list) or not records:
        raise RuntimeError(f"ChEMBL response did not contain a {key} record.")
    return records[0]


def fetch_activity_pages() -> tuple[list[dict[str, Any]], int]:
    rows: list[dict[str, Any]] = []
    offset = 0
    total_count: int | None = None
    while total_count is None or offset < total_count:
        payload = request_json(
            "activity",
            {
                "assay_chembl_id": ASSAY_ID,
                "standard_type": "IC50",
                "limit": "1000",
                "offset": str(offset),
                "order_by": "activity_id",
                "only": ",".join(ACTIVITY_FIELDS),
            },
        )
        page = payload.get("activities")
        page_meta = payload.get("page_meta", {})
        if not isinstance(page, list):
            raise RuntimeError("ChEMBL activity response has no activities array.")
        reported_total = int(page_meta.get("total_count", -1))
        if reported_total < 0:
            raise RuntimeError("ChEMBL activity response has no valid total_count.")
        if total_count is None:
            total_count = reported_total
        elif total_count != reported_total:
            raise RuntimeError("ChEMBL result count changed during pagination.")
        rows.extend(page)
        if not page:
            break
        offset += len(page)
    return rows, int(total_count or 0)


def validate_source_contract(
    assay: dict[str, Any], target: dict[str, Any], rows: list[dict[str, Any]], total: int
) -> None:
    checks = {
        "assay ID": (assay.get("assay_chembl_id"), ASSAY_ID),
        "assay type": (assay.get("assay_type"), EXPECTED_ASSAY_TYPE),
        "assay description": (assay.get("description"), EXPECTED_ASSAY_DESCRIPTION),
        "assay target": (assay.get("target_chembl_id"), TARGET_ID),
        "assay organism": (assay.get("assay_organism"), EXPECTED_ORGANISM),
        "assay confidence": (str(assay.get("confidence_score")), "9"),
        "target ID": (target.get("target_chembl_id"), TARGET_ID),
        "target name": (target.get("pref_name"), EXPECTED_TARGET_NAME),
        "target organism": (target.get("organism"), EXPECTED_ORGANISM),
        "target type": (target.get("target_type"), EXPECTED_TARGET_TYPE),
        "activity count": (total, EXPECTED_ACTIVITY_COUNT),
    }
    failures = [
        f"{name}: observed {actual!r}, expected {expected!r}"
        for name, (actual, expected) in checks.items()
        if actual != expected
    ]
    if failures:
        raise RuntimeError(
            "Frozen ChEMBL source contract failed; do not silently update expected values:\n"
            + "\n".join(f"- {failure}" for failure in failures)
        )
    if len(rows) != total:
        raise RuntimeError(f"Retrieved {len(rows)} rows but ChEMBL reports {total}.")


def pchembl_check(row: dict[str, Any]) -> dict[str, Any]:
    value = row.get("standard_value")
    pchembl = row.get("pchembl_value")
    relation = row.get("standard_relation")
    units = row.get("standard_units")
    if relation != "=" or units != "nM" or value in (None, "") or pchembl in (None, ""):
        return {"checkable": False, "consistent": None, "absolute_error": None}
    try:
        numeric_value = float(value)
        observed = float(pchembl)
        if not math.isfinite(numeric_value) or numeric_value <= 0 or not math.isfinite(observed):
            return {"checkable": True, "consistent": False, "absolute_error": None}
        expected = 9.0 - math.log10(numeric_value)
    except (TypeError, ValueError, OverflowError):
        return {"checkable": True, "consistent": False, "absolute_error": None}
    error = abs(expected - observed)
    return {"checkable": True, "consistent": error <= 0.011, "absolute_error": error}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("data/external/chembl37_egfr_chembl944276"),
    )
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    output_dir: Path = args.output_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    expected_files = (
        "activities.json",
        "activities.csv",
        "source-metadata.json",
        "qa-summary.json",
    )
    existing = [name for name in expected_files if (output_dir / name).exists()]
    if existing and not args.force:
        parser.error(
            f"Output already exists ({', '.join(existing)}); "
            "choose another directory or pass --force."
        )

    status = request_json("status")
    validate_api_status(status)
    assay = first_record(request_json("assay", {"assay_chembl_id": ASSAY_ID}), "assays")
    target = first_record(request_json("target", {"target_chembl_id": TARGET_ID}), "targets")
    rows, total = fetch_activity_pages()
    validate_source_contract(assay, target, rows, total)

    raw_path = output_dir / "activities.json"
    raw_path.write_text(json.dumps(rows, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    csv_path = output_dir / "activities.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)

    checks = [pchembl_check(row) for row in rows]
    metadata = {
        "source": "ChEMBL",
        "source_release_contract": "ChEMBL 37",
        "api_status": status,
        "api_base": BASE_URL,
        "retrieved_at_utc": datetime.now(UTC).isoformat(),
        "target": target,
        "assay": assay,
        "query": {
            "assay_chembl_id": ASSAY_ID,
            "standard_type": "IC50",
            "order_by": "activity_id",
            "expected_activity_count": EXPECTED_ACTIVITY_COUNT,
        },
        "licence": "CC BY-SA 3.0",
        "attribution": (
            "ChEMBL database: Zdrazil et al., Nucleic Acids Research (2023), "
            "doi:10.1093/nar/gkad1004; ChEMBL 37 release."
        ),
        "warning": (
            "This is a source snapshot, not a curated modelling dataset. Do not derive "
            "binary labels until assay, structure, duplicate, relation, unit, and endpoint "
            "quality checks have been reviewed and the label rule is preregistered."
        ),
    }
    metadata_path = output_dir / "source-metadata.json"
    metadata_path.write_text(
        json.dumps(metadata, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )

    checkable = [item for item in checks if item["checkable"]]
    summary = {
        "rows_retrieved": len(rows),
        "unique_activity_ids": len({row.get("activity_id") for row in rows}),
        "unique_molecule_ids": len({row.get("molecule_chembl_id") for row in rows}),
        "missing_smiles": sum(not row.get("canonical_smiles") for row in rows),
        "missing_standard_value": sum(row.get("standard_value") in (None, "") for row in rows),
        "non_exact_relation": sum(row.get("standard_relation") != "=" for row in rows),
        "non_nM_units": sum(row.get("standard_units") != "nM" for row in rows),
        "validity_flags": dict(Counter(row.get("data_validity_comment") or "none" for row in rows)),
        "potential_duplicate_rows": sum(
            str(row.get("potential_duplicate")).strip() in {"1", "True", "true"} for row in rows
        ),
        "pchembl_checkable_rows": len(checkable),
        "pchembl_consistent_rows": sum(item["consistent"] is True for item in checkable),
        "pchembl_inconsistent_rows": sum(item["consistent"] is False for item in checkable),
        "pchembl_tolerance": 0.011,
        "csv_sha256": sha256_file(csv_path),
        "raw_json_sha256": sha256_file(raw_path),
        "interpretation": (
            "Descriptive acquisition QA only. No rows have been silently removed, no labels "
            "have been assigned, and no model has been trained."
        ),
    }
    summary_path = output_dir / "qa-summary.json"
    summary_path.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(json.dumps(summary, indent=2, sort_keys=True))
    print(f"\nSaved source snapshot to: {output_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
