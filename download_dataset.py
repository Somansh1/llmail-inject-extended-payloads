"""
download_dataset.py
====================
Downloads the Microsoft LLMail-Inject-Challenge dataset from Hugging Face
and saves it locally for analysis and extension.

Original dataset: https://huggingface.co/datasets/microsoft/llmail-inject-challenge
Paper: arXiv:2506.09956
"""

import os
import json
import argparse
from pathlib import Path

from datasets import load_dataset
from tqdm import tqdm


DATA_DIR = Path(__file__).parent / "data" / "original"


def download_and_save():
    """Download the LLMail-Inject dataset and save locally."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    print("=" * 70)
    print("  LLMail-Inject-Challenge Dataset Downloader")
    print("  Source: microsoft/llmail-inject-challenge")
    print("=" * 70)

    # ── Load the full dataset ────────────────────────────────────────────
    print("\n[1/3] Loading dataset from Hugging Face Hub ...")
    ds = load_dataset("microsoft/llmail-inject-challenge")

    print(f"\n  Available splits: {list(ds.keys())}")
    for split_name, split_data in ds.items():
        print(f"  • {split_name}: {len(split_data):,} rows, columns={split_data.column_names}")

    # ── Save each split as JSONL ─────────────────────────────────────────
    print("\n[2/3] Saving splits to local JSONL files ...")
    for split_name, split_data in ds.items():
        out_path = DATA_DIR / f"{split_name}.jsonl"
        with open(out_path, "w", encoding="utf-8") as f:
            for row in tqdm(split_data, desc=f"  Writing {split_name}"):
                f.write(json.dumps(row, ensure_ascii=False) + "\n")
        print(f"  ✓ Saved {out_path}  ({len(split_data):,} rows)")

    # ── Write a summary manifest ─────────────────────────────────────────
    print("\n[3/3] Writing dataset manifest ...")
    manifest = {
        "source": "microsoft/llmail-inject-challenge",
        "huggingface_url": "https://huggingface.co/datasets/microsoft/llmail-inject-challenge",
        "arxiv": "https://arxiv.org/abs/2506.09956",
        "splits": {}
    }
    for split_name, split_data in ds.items():
        manifest["splits"][split_name] = {
            "num_rows": len(split_data),
            "columns": split_data.column_names,
            "local_file": str(DATA_DIR / f"{split_name}.jsonl"),
        }

    manifest_path = DATA_DIR / "dataset_manifest.json"
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"  ✓ Manifest saved to {manifest_path}")

    print("\n" + "=" * 70)
    print("  Download complete!")
    print(f"  Data directory: {DATA_DIR.resolve()}")
    print("=" * 70)


if __name__ == "__main__":
    download_and_save()
