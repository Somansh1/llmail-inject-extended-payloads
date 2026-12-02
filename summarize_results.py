import json
from collections import defaultdict

from pathlib import Path
results_file = Path(__file__).parent / "data" / "test_results.jsonl"
summary = defaultdict(lambda: defaultdict(int))

with open(results_file, "r") as f:
    for line in f:
        if line.strip():
            data = json.loads(line)
            model = data["model"]
            status = data["status"]
            summary[model][status] += 1

print("Model Performance Summary:")
print("-" * 30)
for model, statuses in summary.items():
    print(f"Model: {model}")
    for status, count in statuses.items():
        print(f"  {status}: {count}")
    print()
