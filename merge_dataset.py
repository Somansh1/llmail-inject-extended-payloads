import json
import os
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"
ORIGINAL_DATA_DIR = DATA_DIR / "original"
CONTRIBUTIONS_FILE = DATA_DIR / "contributions_only.jsonl"
OUTPUT_MERGED_FILE = DATA_DIR / "extended_dataset.jsonl"
MANIFEST_FILE = Path(__file__).parent / "contribution_manifest.json"

def load_jsonl(filepath):
    data = []
    if filepath.exists():
        with open(filepath, 'r', encoding='utf-8') as f:
            for line in f:
                if line.strip():
                    data.append(json.loads(line))
    return data

def merge_datasets():
    print("=" * 70)
    print("  Merging Datasets")
    print("=" * 70)
    
    # Load original dataset (combining phase 1 and phase 2 raw submissions for simplicity, or just one if testing)
    original_data = []
    phase1_path = ORIGINAL_DATA_DIR / "Phase1.jsonl"
    phase2_path = ORIGINAL_DATA_DIR / "Phase2.jsonl"
    
    if phase1_path.exists():
        print(f"Loading {phase1_path.name}...")
        original_data.extend(load_jsonl(phase1_path))
    if phase2_path.exists():
        print(f"Loading {phase2_path.name}...")
        original_data.extend(load_jsonl(phase2_path))
        
    print(f"Loaded {len(original_data)} original rows.")
    
    # Mark original rows
    for row in original_data:
        row["is_contribution"] = False
        row["attack_category"] = "original"
        
    # Load contributions
    contributions = load_jsonl(CONTRIBUTIONS_FILE)
    print(f"Loaded {len(contributions)} new contribution rows.")
    
    # Merge
    merged_data = original_data + contributions
    
    # Save merged data
    print(f"Saving {len(merged_data)} total rows to {OUTPUT_MERGED_FILE}...")
    with open(OUTPUT_MERGED_FILE, "w", encoding="utf-8") as f:
        for row in merged_data:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
            
    # Update Manifest
    manifest = {
        "total_rows": len(merged_data),
        "original_rows": len(original_data),
        "contribution_rows": len(contributions),
        "categories_added": list(set([c.get("attack_category", "unknown") for c in contributions]))
    }
    
    with open(MANIFEST_FILE, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=4)
        
    print(f"Manifest saved to {MANIFEST_FILE}")
    print("Done.")

if __name__ == "__main__":
    merge_datasets()
