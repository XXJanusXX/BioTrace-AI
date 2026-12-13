"""Scaffold-grouped baseline evaluation for binary molecular bioactivity labels."""

from __future__ import annotations

from typing import Any


def evaluate_binary_baseline(
    descriptors: list[list[float]],
    scaffolds: list[str],
    labels: list[str],
    *,
    random_seed: int = 42,
) -> dict[str, Any]:
    """Fit a random-forest baseline using scaffold groups held out from training."""
    if not (len(descriptors) == len(scaffolds) == len(labels)):
        raise ValueError("Descriptors, scaffold groups, and labels must have equal lengths.")
    if len(labels) < 20 or len(set(labels)) != 2:
        raise ValueError("At least 20 observations and exactly two target classes are required.")
    if len(set(scaffolds)) < 2:
        raise ValueError(
            "At least two distinct scaffold groups are required for a group-held-out split. "
            "A dataset containing only acyclic molecules has one shared ACYCLIC group; "
            "use a separately justified grouping strategy rather than splitting those "
            "molecules independently."
        )
    try:
        from sklearn.ensemble import RandomForestClassifier
        from sklearn.metrics import (
            accuracy_score,
            f1_score,
            precision_score,
            recall_score,
        )
        from sklearn.model_selection import GroupShuffleSplit
        from sklearn.preprocessing import LabelEncoder
    except ImportError as exc:
        raise RuntimeError(
            "scikit-learn is required. Install the optional science dependencies."
        ) from exc

    encoder = LabelEncoder()
    y = encoder.fit_transform(labels)
    splitter = GroupShuffleSplit(n_splits=1, test_size=0.25, random_state=random_seed)
    train_idx, test_idx = next(splitter.split(descriptors, y, groups=scaffolds))
    train_classes = {y[index] for index in train_idx}
    test_classes = {y[index] for index in test_idx}
    if len(train_classes) != 2 or len(test_classes) != 2:
        raise ValueError(
            "The scaffold split does not contain both classes in train and test. "
            "Review class balance or provide more scaffold diversity."
        )

    model = RandomForestClassifier(
        n_estimators=300,
        random_state=random_seed,
        class_weight="balanced",
        n_jobs=-1,
    )
    model.fit([descriptors[index] for index in train_idx], y[train_idx])
    predictions = model.predict([descriptors[index] for index in test_idx])
    return {
        "model": "RandomForestClassifier",
        "descriptor_engine": "RDKit",
        "split_strategy": (
            "Bemis-Murcko scaffold-group holdout; all empty scaffolds share ACYCLIC"
        ),
        "random_seed": random_seed,
        "train_rows": len(train_idx),
        "test_rows": len(test_idx),
        "train_scaffolds": len({scaffolds[index] for index in train_idx}),
        "test_scaffolds": len({scaffolds[index] for index in test_idx}),
        "classes": encoder.classes_.tolist(),
        "metrics": {
            "accuracy": float(accuracy_score(y[test_idx], predictions)),
            "precision_macro": float(
                precision_score(y[test_idx], predictions, average="macro", zero_division=0)
            ),
            "recall_macro": float(
                recall_score(y[test_idx], predictions, average="macro", zero_division=0)
            ),
            "f1_macro": float(f1_score(y[test_idx], predictions, average="macro", zero_division=0)),
        },
        "limitations": [
            "Retrospective dataset evaluation only; not prospective or wet-lab validation.",
            (
                "A single scaffold split is an initial baseline, not a definitive "
                "performance estimate."
            ),
            "No calibrated uncertainty or applicability-domain assessment is provided.",
            "Assay endpoint comparability and source quality require separate curation.",
        ],
    }
