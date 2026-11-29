"""Validate and summarize the temporal/spatial CEMS ablation JSONL."""
from __future__ import annotations

import argparse
import json
import statistics
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "results/cems_ablation.jsonl"
OUTPUT = ROOT / "results/cems_ablation_summary.json"
MODELS = ("logistic", "histgb")
PROTOCOLS = ("temporal", "spatial")
FEATURE_STAGES = {
    1: ("calendar", "history", "history-cems", "history-location-cems"),
    2: ("calendar", "history", "history-cems", "history-location-cems"),
    3: ("temporal", "temporal-cems", "temporal-location-cems"),
}


def _read_records(path: Path) -> list[dict]:
    records = []
    with path.open(encoding="utf-8") as file:
        for line_number, line in enumerate(file, 1):
            if line.strip():
                try:
                    records.append(json.loads(line))
                except json.JSONDecodeError as exc:
                    raise ValueError(f"{path}:{line_number}: JSON inválido: {exc}") from exc
    return records


def _mean(values: list[float]) -> float:
    return statistics.fmean(values)


def _sd(values: list[float]) -> float:
    return statistics.stdev(values) if len(values) > 1 else 0.0


def summarize(records: list[dict]) -> dict:
    selected = [
        row for row in records
        if row.get("amin_ha") == (None if row.get("task") == 1 else 10)
        and row.get("seed") == 42
        and row.get("imbalance_strategy", "default") == "default"
        and not row.get("possible_duplicates_excluded", False)
        and row.get("model") in MODELS
        and row.get("protocol") in PROTOCOLS
        and row.get("feature_set") in FEATURE_STAGES.get(row.get("task"), ())
    ]

    by_key = {}
    for row in selected:
        key = (
            row["task"], row["protocol"], row["feature_set"],
            row["model"], row["fold"],
        )
        if key in by_key:
            raise ValueError(f"Registo CEMS duplicado: {key}")
        by_key[key] = row

    missing = []
    for task, stages in FEATURE_STAGES.items():
        for protocol in PROTOCOLS:
            folds = (
                ("temporal-2021-2025",)
                if protocol == "temporal"
                else tuple(f"district-fold-{fold}" for fold in range(6))
            )
            for stage in stages:
                for model in MODELS:
                    for fold in folds:
                        key = (task, protocol, stage, model, fold)
                        if key not in by_key:
                            missing.append(key)
    if missing:
        raise ValueError(
            f"Ablação incompleta: faltam {len(missing)} combinações; "
            f"primeiras em falta: {missing[:8]}"
        )

    summaries = []
    contrasts = []
    for task, stages in FEATURE_STAGES.items():
        for protocol in PROTOCOLS:
            fold_names = (
                ("temporal-2021-2025",)
                if protocol == "temporal"
                else tuple(f"district-fold-{fold}" for fold in range(6))
            )
            for model in MODELS:
                stage_ap = {}
                for stage in stages:
                    rows = [
                        by_key[(task, protocol, stage, model, fold)]
                        for fold in fold_names
                    ]
                    aps = [float(row["metrics"]["average_precision"]) for row in rows]
                    stage_ap[stage] = dict(zip(fold_names, aps))
                    summaries.append({
                        "task": task,
                        "protocol": protocol,
                        "model": model,
                        "feature_set": stage,
                        "folds": len(rows),
                        "average_precision_mean": _mean(aps),
                        "average_precision_sd_between_folds": _sd(aps),
                        "test_prevalence_mean": _mean(
                            [float(row["test_prevalence"]) for row in rows]
                        ),
                        "f1_mean": _mean(
                            [float(row["metrics"]["f1"]) for row in rows]
                        ),
                    })
                for previous, current in zip(stages, stages[1:]):
                    deltas = [
                        stage_ap[current][fold] - stage_ap[previous][fold]
                        for fold in fold_names
                    ]
                    contrasts.append({
                        "task": task,
                        "protocol": protocol,
                        "model": model,
                        "from_feature_set": previous,
                        "to_feature_set": current,
                        "paired_folds": len(deltas),
                        "average_precision_delta_mean": _mean(deltas),
                        "average_precision_delta_sd_between_folds": _sd(deltas),
                        "fold_deltas": dict(zip(fold_names, deltas)),
                    })

    return {
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "input": str(INPUT.relative_to(ROOT)),
        "amin_ha": 10,
        "seed": 42,
        "records": len(selected),
        "expected_records": sum(
            len(stages) * len(MODELS) * 7
            for stages in FEATURE_STAGES.values()
        ),
        "protocols": list(PROTOCOLS),
        "models": list(MODELS),
        "summary": summaries,
        "paired_stage_contrasts": contrasts,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=INPUT)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    result = summarize(_read_records(args.input))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(
        f"{result['records']} registos verificados; resumo: "
        f"{args.output.relative_to(ROOT) if args.output.is_relative_to(ROOT) else args.output}"
    )


if __name__ == "__main__":
    main()
