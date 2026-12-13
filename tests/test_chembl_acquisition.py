from __future__ import annotations

import pytest

from scripts.acquire_egfr_chembl import (
    pchembl_check,
    validate_api_status,
    validate_source_contract,
)


def test_chEMBL_release_gate_accepts_frozen_release() -> None:
    validate_api_status({"status": "UP", "chembl_db_version": "ChEMBL_37"})


def test_chEMBL_release_gate_fails_closed_on_new_release() -> None:
    with pytest.raises(RuntimeError, match="Do not silently use a new release"):
        validate_api_status({"status": "UP", "chembl_db_version": "ChEMBL_38"})


def test_pchembl_consistency_check_uses_exact_nanomolar_values() -> None:
    result = pchembl_check(
        {
            "standard_relation": "=",
            "standard_units": "nM",
            "standard_value": "10",
            "pchembl_value": "8.00",
        }
    )
    assert result["checkable"] is True
    assert result["consistent"] is True
    assert result["absolute_error"] == pytest.approx(0.0)


def test_pchembl_check_rejects_nonpositive_concentrations() -> None:
    result = pchembl_check(
        {
            "standard_relation": "=",
            "standard_units": "nM",
            "standard_value": "0",
            "pchembl_value": "8.00",
        }
    )
    assert result == {
        "checkable": True,
        "consistent": False,
        "absolute_error": None,
    }


def test_pchembl_check_does_not_normalise_censored_values() -> None:
    result = pchembl_check(
        {
            "standard_relation": ">",
            "standard_units": "nM",
            "standard_value": "100",
            "pchembl_value": None,
        }
    )
    assert result == {
        "checkable": False,
        "consistent": None,
        "absolute_error": None,
    }


def test_source_contract_checks_single_assay_context() -> None:
    assay = {
        "assay_chembl_id": "CHEMBL944276",
        "assay_type": "B",
        "description": "Inhibition of human recombinant EGFR",
        "target_chembl_id": "CHEMBL203",
        "assay_organism": "Homo sapiens",
        "confidence_score": 9,
    }
    target = {
        "target_chembl_id": "CHEMBL203",
        "pref_name": "Epidermal growth factor receptor",
        "organism": "Homo sapiens",
        "target_type": "SINGLE PROTEIN",
    }
    rows = [{"activity_id": index} for index in range(181)]
    validate_source_contract(assay, target, rows, 181)


def test_source_contract_rejects_changed_activity_count() -> None:
    assay = {
        "assay_chembl_id": "CHEMBL944276",
        "assay_type": "B",
        "description": "Inhibition of human recombinant EGFR",
        "target_chembl_id": "CHEMBL203",
        "assay_organism": "Homo sapiens",
        "confidence_score": 9,
    }
    target = {
        "target_chembl_id": "CHEMBL203",
        "pref_name": "Epidermal growth factor receptor",
        "organism": "Homo sapiens",
        "target_type": "SINGLE PROTEIN",
    }
    with pytest.raises(RuntimeError, match="Frozen ChEMBL source contract failed"):
        validate_source_contract(assay, target, [{"activity_id": 1}], 1)
