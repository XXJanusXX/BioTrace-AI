from __future__ import annotations

import pytest

from biotrace.prediction.baseline import evaluate_binary_baseline


def _balanced_grouped_data() -> tuple[list[list[float]], list[str], list[str]]:
    descriptors: list[list[float]] = []
    scaffolds: list[str] = []
    labels: list[str] = []
    for group in range(8):
        for row in range(5):
            descriptors.append([float(group), float(row), float(group * row)])
            scaffolds.append(f"scaffold-{group}")
            labels.append("active" if row < 2 else "inactive")
    return descriptors, scaffolds, labels


def test_baseline_runs_with_scaffold_grouped_holdout() -> None:
    descriptors, scaffolds, labels = _balanced_grouped_data()
    result = evaluate_binary_baseline(descriptors, scaffolds, labels)

    assert result["model"] == "RandomForestClassifier"
    assert result["train_rows"] + result["test_rows"] == len(labels)
    assert result["train_scaffolds"] + result["test_scaffolds"] == len(set(scaffolds))
    assert set(result["metrics"]) == {
        "accuracy",
        "precision_macro",
        "recall_macro",
        "f1_macro",
    }
    assert all(0.0 <= value <= 1.0 for value in result["metrics"].values())


def test_baseline_rejects_single_scaffold_group() -> None:
    descriptors = [[float(index), 1.0] for index in range(20)]
    scaffolds = ["ACYCLIC"] * 20
    labels = ["active", "inactive"] * 10

    with pytest.raises(ValueError, match="At least two distinct scaffold groups"):
        evaluate_binary_baseline(descriptors, scaffolds, labels)
