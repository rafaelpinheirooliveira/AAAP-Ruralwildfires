"""Compare daily municipal CEMS FWI with ICNF FWI for same and adjacent dates."""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "configs/config.yaml"
OCCURRENCES = ROOT / "data/processed/occurrences.parquet"
CEMS_DIR = ROOT / "data/processed/cems_by_municipality"
OUT = ROOT / "results/cems_fwi_alignment.json"


def _correlation(frame: pd.DataFrame) -> dict:
    paired = frame[["pend_fwi", "feat_cems_fwi"]].dropna()
    if paired.empty:
        return {
            "n_pairs": 0,
            "pearson": None,
            "spearman": None,
            "date_start": None,
            "date_end": None,
        }
    return {
        "n_pairs": len(paired),
        "pearson": float(paired["pend_fwi"].corr(paired["feat_cems_fwi"])),
        "spearman": float(paired["pend_fwi"].corr(paired["feat_cems_fwi"], method="spearman")),
        "date_start": str(frame.loc[paired.index, "date"].min().date()),
        "date_end": str(frame.loc[paired.index, "date"].max().date()),
    }


def main() -> None:
    config = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
    start = pd.Timestamp(config["study_period"]["start"])
    end = pd.Timestamp(config["study_period"]["end"])
    years = range(start.year, end.year + 1)
    paths = [CEMS_DIR / f"cems_fire_{year}_municipalities.parquet" for year in years]
    missing = [path.name for path in paths if not path.is_file()]
    if missing:
        raise FileNotFoundError(f"Faltam agregações municipais CEMS: {', '.join(missing)}")

    cems = pd.concat(
        [
            pd.read_parquet(path, columns=["date", "cod_concelho", "feat_cems_fwi"])
            for path in paths
        ],
        ignore_index=True,
    )
    cems["date"] = pd.to_datetime(cems["date"]).dt.normalize()
    cems["cod_concelho"] = cems["cod_concelho"].astype(str).str.zfill(4)
    occurrences = pd.read_parquet(
        OCCURRENCES,
        columns=["data_hora_alerta", "feat_cod_concelho", "pend_fwi"],
    )
    occurrences["date"] = pd.to_datetime(occurrences["data_hora_alerta"]).dt.normalize()
    occurrences["cod_concelho"] = (
        occurrences["feat_cod_concelho"].astype(str).str.zfill(4)
    )
    occurrences = occurrences.loc[
        occurrences["date"].between(start, end)
        & occurrences["pend_fwi"].notna()
    ].copy()

    results = {}
    for offset in (-1, 0, 1):
        aligned = cems.copy()
        aligned["date"] = aligned["date"] - pd.Timedelta(days=offset)
        event_pairs = occurrences.merge(
            aligned,
            on=["date", "cod_concelho"],
            how="inner",
            validate="many_to_one",
        )
        daily_icnf = (
            event_pairs.groupby(["date", "cod_concelho"], as_index=False)["pend_fwi"]
            .mean()
        )
        daily_pairs = daily_icnf.merge(
            aligned,
            on=["date", "cod_concelho"],
            how="inner",
            validate="one_to_one",
        )
        results[str(offset)] = {
            "cems_date_offset_days_from_occurrence": offset,
            "occurrence_level": _correlation(event_pairs),
            "municipality_day_mean": _correlation(daily_pairs),
        }

    report = {
        "study_period": [str(start.date()), str(end.date())],
        "comparison": (
            "ICNF FWI at each occurrence vs area-weighted municipal CEMS FWI; "
            "offset is CEMS date minus occurrence date"
        ),
        "interpretation_limit": (
            "Date alignment/correlation cannot establish the physical reference "
            "hour or operational publication latency of a historical reanalysis."
        ),
        "offset_results": results,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    for offset_text, result in results.items():
        event = result["occurrence_level"]
        daily = result["municipality_day_mean"]
        print(
            f"CEMS date offset {int(offset_text):+}: "
            f"occurrences n={event['n_pairs']:,}, "
            f"Spearman={event['spearman']}; "
            f"municipality-days n={daily['n_pairs']:,}, "
            f"Spearman={daily['spearman']}"
        )
    print(f"Relatório: {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
