"""Run the requested temporal and spatial CEMS ablation for all three tasks."""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "configs/config.yaml"
RUNNER = ROOT / "src/run_experiments.py"
OUTPUT = ROOT / "results/cems_ablation.jsonl"

FEATURE_STAGES = {
    1: ("calendar", "history", "history-cems", "history-location-cems"),
    2: ("calendar", "history", "history-cems", "history-location-cems"),
    3: ("temporal", "temporal-cems", "temporal-location-cems"),
}
PROTOCOLS = ("temporal", "spatial")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="lista combinações sem treinar")
    args = parser.parse_args()
    config = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
    amin = config["amin_main"]

    for task, stages in FEATURE_STAGES.items():
        for protocol in PROTOCOLS:
            for feature_set in stages:
                command = [
                    sys.executable,
                    str(RUNNER),
                    "--task", str(task),
                    "--protocol", protocol,
                    "--feature-set", feature_set,
                    "--amin", str(amin),
                    "--models", "logistic", "histgb",
                    "--output", str(OUTPUT),
                    "--resume",
                ]
                print(
                    f"task={task} protocol={protocol} features={feature_set}",
                    flush=True,
                )
                if args.dry_run:
                    print(" ", subprocess.list2cmdline(command))
                else:
                    subprocess.run(command, cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
