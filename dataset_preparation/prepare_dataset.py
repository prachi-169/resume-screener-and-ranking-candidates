import os
from pathlib import Path
import pandas as pd

script_dir = Path(__file__).parent
csv_path = script_dir / "Resume.csv"
output_dir = script_dir / "dataset"

df = pd.read_csv(csv_path)

for category in df["Category"].unique():
    os.makedirs(output_dir / category, exist_ok=True)

for i, row in df.iterrows():
    category = row["Category"]
    text = row["Resume_str"]

    with open(output_dir / category / f"{i}.txt", "w", encoding="utf-8") as f:
        f.write(text)

print(f"Done! Processed {len(df)} resumes into {df['Category'].nunique()} categories.")        
