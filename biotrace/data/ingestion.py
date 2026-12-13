"""Safe CSV inspection for molecular bioactivity workflows."""

from __future__ import annotations

import csv
import io
from collections import Counter
from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class DatasetInspection:
    """Machine-readable summary of an uploaded CSV dataset."""

    columns: tuple[str, ...]
    row_count: int
    missing_smiles: int
    duplicate_smiles: int
    missing_target: int
    target_classes: dict[str, int]
    valid_for_binary_classification: bool
    warnings: tuple[str, ...]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _reader(content: bytes) -> csv.DictReader:
    if not content:
        raise ValueError("The uploaded CSV is empty.")
    try:
        text = content.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise ValueError("CSV must be UTF-8 encoded.") from exc
    reader = csv.DictReader(io.StringIO(text))
    if not reader.fieldnames:
        raise ValueError("CSV must contain a header row.")
    columns = [name.strip() if name else "" for name in reader.fieldnames]
    if any(not name for name in columns):
        raise ValueError("CSV contains an empty column name.")
    if len(set(columns)) != len(columns):
        raise ValueError("CSV contains duplicate column names after whitespace trimming.")
    reader.fieldnames = columns
    return reader


def inspect_csv(
    content: bytes,
    *,
    smiles_column: str,
    target_column: str,
    minimum_rows: int = 20,
) -> DatasetInspection:
    """Inspect a CSV without modifying or persisting its original observations."""
    reader = _reader(content)
    columns = tuple(reader.fieldnames or [])
    if smiles_column not in columns:
        raise ValueError(f"SMILES column '{smiles_column}' was not found.")
    if target_column not in columns:
        raise ValueError(f"Target column '{target_column}' was not found.")
    rows = list(reader)
    if not rows:
        raise ValueError("CSV contains a header but no observations.")

    smiles_values = [(row.get(smiles_column) or "").strip() for row in rows]
    targets = [(row.get(target_column) or "").strip() for row in rows]
    nonempty_smiles = [value for value in smiles_values if value]
    duplicates = sum(count - 1 for count in Counter(nonempty_smiles).values() if count > 1)
    classes = dict(Counter(value for value in targets if value))
    missing_smiles = len(rows) - len(nonempty_smiles)
    missing_target = sum(not value for value in targets)
    warnings: list[str] = []

    if len(rows) < minimum_rows:
        warnings.append(
            f"Only {len(rows)} rows are available; at least {minimum_rows} are recommended."
        )
    if missing_smiles:
        warnings.append(f"{missing_smiles} rows have missing molecular structures.")
    if missing_target:
        warnings.append(f"{missing_target} rows have missing target labels.")
    if duplicates:
        warnings.append(
            f"{duplicates} repeated SMILES observations were detected; review before modelling."
        )
    if len(classes) != 2:
        warnings.append("The selected target does not contain exactly two non-empty classes.")

    valid = (
        len(rows) >= minimum_rows
        and missing_smiles == 0
        and missing_target == 0
        and duplicates == 0
        and len(classes) == 2
    )
    return DatasetInspection(
        columns=columns,
        row_count=len(rows),
        missing_smiles=missing_smiles,
        duplicate_smiles=duplicates,
        missing_target=missing_target,
        target_classes=classes,
        valid_for_binary_classification=valid,
        warnings=tuple(warnings),
    )


def read_records(content: bytes) -> list[dict[str, str]]:
    """Read source rows as strings, preserving reported values."""
    return list(_reader(content))
