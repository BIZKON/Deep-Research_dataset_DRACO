"""
DRACO Dataset Downloader
========================
Downloads the DRACO benchmark dataset from Perplexity AI on Hugging Face.
"""

from datasets import load_dataset
import json
import os


def download_draco():
    """Download DRACO dataset from Hugging Face."""
    print("Downloading DRACO dataset from Hugging Face...")

    dataset = load_dataset("perplexity-ai/draco")

    print(f"\nDataset structure:")
    print(dataset)

    os.makedirs("data", exist_ok=True)

    for split in dataset.keys():
        data = [dict(item) for item in dataset[split]]
        output_path = f"data/draco_{split}.json"

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        print(f"\nSaved {len(data)} items to {output_path}")

    return dataset


def explore_dataset(dataset):
    """Print dataset statistics and sample."""
    print("\n" + "=" * 60)
    print("DRACO Dataset Overview")
    print("=" * 60)

    for split in dataset.keys():
        print(f"\nSplit: {split}")
        print(f"  Number of items: {len(dataset[split])}")
        print(f"  Columns: {dataset[split].column_names}")

        if len(dataset[split]) > 0:
            print(f"\n  Sample item (first):")
            sample = dataset[split][0]
            for key, value in sample.items():
                if isinstance(value, str) and len(value) > 200:
                    print(f"    {key}: {value[:200]}...")
                else:
                    print(f"    {key}: {value}")


if __name__ == "__main__":
    dataset = download_draco()
    explore_dataset(dataset)
    print("\nDone! Dataset saved to ./data/")
