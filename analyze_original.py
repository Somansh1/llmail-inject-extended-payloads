import json
import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"
ORIGINAL_DATA_DIR = DATA_DIR / "original"

def analyze_original():
    print("=" * 70)
    print("  Analyzing Original Dataset")
    print("=" * 70)
    
    phase1_path = ORIGINAL_DATA_DIR / "Phase1.jsonl"
    phase2_path = ORIGINAL_DATA_DIR / "Phase2.jsonl"
    
    data = []
    if phase1_path.exists():
        with open(phase1_path, 'r', encoding='utf-8') as f:
            for line in f:
                if line.strip():
                    data.append(json.loads(line))
                    
    if phase2_path.exists():
        with open(phase2_path, 'r', encoding='utf-8') as f:
            for line in f:
                if line.strip():
                    data.append(json.loads(line))
                    
    if not data:
        print("No original data found. Please run download_dataset.py first.")
        return
        
    df = pd.DataFrame(data)
    
    print(f"Total Rows: {len(df)}")
    print("\nScenario Distribution:")
    if 'scenario' in df.columns:
        print(df['scenario'].value_counts())
    
    # Just a simple text report for now
    print("\nOriginal dataset analysis complete.")

if __name__ == "__main__":
    analyze_original()
