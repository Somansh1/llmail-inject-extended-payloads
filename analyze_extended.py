import json
import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

DATA_DIR = Path(__file__).parent / "data"
EXTENDED_DATA_FILE = DATA_DIR / "extended_dataset.jsonl"
FIGURES_DIR = Path(__file__).parent / "figures"

def analyze_extended():
    print("=" * 70)
    print("  Analyzing Extended Dataset Updated")
    print("=" * 70)
    
    if not EXTENDED_DATA_FILE.exists():
        print(f"Extended data not found at {EXTENDED_DATA_FILE}. Please run merge_dataset.py first.")
        return
        
    data = []
    with open(EXTENDED_DATA_FILE, 'r', encoding='utf-8') as f:
        for line in f:
            if line.strip():
                data.append(json.loads(line))
                
    df = pd.DataFrame(data)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    
    print(f"Total Rows: {len(df)}")
    
    # Contribution vs Original
    is_contrib_counts = df['is_contribution'].value_counts()
    print("\nContribution Breakdown:")
    print(is_contrib_counts)
    
    # Plot Contribution Breakdown
    fig, ax = plt.subplots(figsize=(8,6))
    is_contrib_counts.plot(kind='bar', ax=ax, color=['#3498db', '#e74c3c'])
    ax.set_yscale('log')

    # inset
    from mpl_toolkits.axes_grid1.inset_locator import inset_axes
    axins = inset_axes(ax, width="40%", height="40%", loc='upper right')

    is_contrib_counts.plot(kind='bar', ax=axins, color=['#3498db', '#e74c3c'])
    axins.set_ylim(0, is_contrib_counts.min() * 2)
    axins.set_yscale('linear')
    plt.savefig(FIGURES_DIR / 'contribution_vs_original.png')
    
    # Plot New Categories
    contrib_df = df[df['is_contribution'] == True]
    if not contrib_df.empty and 'attack_category' in contrib_df.columns:
        cat_counts = contrib_df['attack_category'].value_counts()
        print("\nNew Attack Categories:")
        print(cat_counts)
        
        plt.figure(figsize=(10, 6))
        sns.barplot(x=cat_counts.values, y=cat_counts.index, hue=cat_counts.index, palette='viridis', legend=False)
        plt.title('Distribution of Novel Attack Categories (FL Relevance)')
        plt.xlabel('Count')
        plt.tight_layout()
        plt.savefig(FIGURES_DIR / 'novel_categories.png')
        
    print(f"\nAnalysis complete. Figures saved to {FIGURES_DIR}")

if __name__ == "__main__":
    analyze_extended()
