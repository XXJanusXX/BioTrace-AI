import pytest

from biotrace.data.ingestion import inspect_csv, read_records


def sample_csv(rows: int = 20) -> bytes:
    lines = ["canonical_smiles,activity,source_id"]
    for index in range(rows):
        label = "active" if index % 2 == 0 else "inactive"
        lines.append(f"CCO{index},{label},SRC-{index}")
    return ("\n".join(lines) + "\n").encode()


def test_inspect_csv_reports_binary_dataset() -> None:
    report = inspect_csv(
        sample_csv(), smiles_column="canonical_smiles", target_column="activity"
    )
    assert report.row_count == 20
    assert report.target_classes == {"active": 10, "inactive": 10}
    assert report.valid_for_binary_classification


def test_inspect_csv_rejects_missing_column() -> None:
    with pytest.raises(ValueError, match="was not found"):
        inspect_csv(sample_csv(), smiles_column="smiles", target_column="activity")


def test_inspect_csv_flags_duplicate_smiles() -> None:
    content = b"smiles,label\n" + b"CCO,a\n" * 10 + b"CCC,b\n" * 10
    report = inspect_csv(content, smiles_column="smiles", target_column="label")
    assert report.duplicate_smiles == 18
    assert not report.valid_for_binary_classification


def test_read_records_preserves_source_values() -> None:
    records = read_records(b"smiles,endpoint\nCCO,IC50\n")
    assert records[0]["endpoint"] == "IC50"


def test_headers_are_trimmed_consistently() -> None:
    content = b" smiles , activity \nCCO,active\nCCC,inactive\n"
    report = inspect_csv(
        content, smiles_column="smiles", target_column="activity", minimum_rows=2
    )
    assert report.columns == ("smiles", "activity")
    assert read_records(content)[0]["smiles"] == "CCO"


def test_duplicate_headers_after_trimming_are_rejected() -> None:
    content = b"smiles, smiles ,activity\nCCO,CCC,active\n"
    with pytest.raises(ValueError, match="duplicate column names"):
        inspect_csv(content, smiles_column="smiles", target_column="activity")
