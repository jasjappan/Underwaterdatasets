#!/usr/bin/env python3
"""Helper script to download public underwater VIO/VLM datasets from Hugging Face."""

import argparse
import subprocess
import sys
from pathlib import Path

HF_DATASETS = {
    "ntnu-arl": "ntnu-arl/underwater-datasets",
    "afrl-svin2": "afrl-uw/stereo-vi-underwater-dataset",
    "uwbench": "da1018/UWBench",
    "suim": "SatwikKambham/suim",
    "ntnu-multicam": "Voxel51/NTNU-Underwater-Multicam",
}


def download_hf(key: str, out_dir: Path) -> None:
    repo_id = HF_DATASETS[key]
    target = out_dir / key
    target.mkdir(parents=True, exist_ok=True)
    print(f"Downloading {repo_id} -> {target}")
    subprocess.run(
        [
            sys.executable,
            "-m",
            "huggingface_hub.commands.huggingface_cli",
            "download",
            repo_id,
            "--repo-type",
            "dataset",
            "--local-dir",
            str(target),
        ],
        check=True,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Download underwater datasets.")
    parser.add_argument(
        "dataset",
        choices=[*HF_DATASETS.keys(), "all"],
        help="Dataset key to download from Hugging Face.",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=Path("data"),
        help="Output directory (default: ./data).",
    )
    args = parser.parse_args()

    keys = list(HF_DATASETS.keys()) if args.dataset == "all" else [args.dataset]
    for key in keys:
        download_hf(key, args.out)


if __name__ == "__main__":
    main()
