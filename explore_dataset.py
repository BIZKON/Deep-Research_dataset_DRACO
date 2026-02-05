"""
DRACO Dataset Explorer
======================
Explores and analyzes the DRACO benchmark dataset.
"""

import json
import os
from collections import Counter


def load_local_data():
    """Load dataset from local JSON files."""
    data_dir = "data"
    possible_files = ["draco_test.json", "test.jsonl", "draco.json"]

    for filename in possible_files:
        filepath = os.path.join(data_dir, filename)
        if os.path.exists(filepath):
            print(f"Loading data from {filepath}")
            if filename.endswith('.jsonl'):
                data = []
                with open(filepath, 'r', encoding='utf-8') as f:
                    for line in f:
                        if line.strip():
                            data.append(json.loads(line))
                return data
            else:
                with open(filepath, 'r', encoding='utf-8') as f:
                    return json.load(f)
    return None


def analyze_dataset(data):
    """Analyze and print dataset statistics."""
    print("\n" + "=" * 70)
    print("DRACO BENCHMARK DATASET ANALYSIS")
    print("=" * 70)
    print(f"\nTotal tasks: {len(data)}")

    domains = Counter(item.get('domain', 'Unknown') for item in data)
    print("\nDomain Distribution:")
    print("-" * 40)
    for domain, count in sorted(domains.items(), key=lambda x: -x[1]):
        bar = "█" * count
        print(f"  {domain:30} {count:3} {bar}")

    print("\n" + "=" * 70)
    print("SAMPLE TASK")
    print("=" * 70)
    sample = data[0]
    print(f"\nID: {sample.get('id', 'N/A')}")
    print(f"Domain: {sample.get('domain', 'N/A')}")
    problem = sample.get('problem', 'N/A')
    if len(problem) > 500:
        print(f"Problem: {problem[:500]}...")
    else:
        print(f"Problem: {problem}")


def main():
    data = load_local_data()
    if data is None:
        print("No data found. Run 'python download_dataset.py' first.")
        return
    analyze_dataset(data)
    print("\nAnalysis complete!")


if __name__ == "__main__":
    main()
