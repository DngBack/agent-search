import os
import re
import pandas as pd
from datasets import load_dataset

out_dir = "swebench_by_project"
os.makedirs(out_dir, exist_ok=True)

ds = load_dataset("princeton-nlp/SWE-bench", split="test")
df = ds.to_pandas()

# Group theo repo (project)
counts = df.groupby("repo")["instance_id"].count().sort_values(ascending=False)
print(counts.head(20))

# Lưu số lượng sample vào CSV
counts_df = counts.reset_index()
counts_df.columns = ["repository", "sample_count"]
counts_df.to_csv(os.path.join(out_dir, "sample_counts.csv"), index=False)
print(f"\nSaved sample counts to {os.path.join(out_dir, 'sample_counts.csv')}")

def safe_repo(repo: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]+", "__", repo)

for repo, g in df.groupby("repo", sort=True):
    g = g.sort_values(["instance_id"])
    safe_name = safe_repo(repo)
    g.to_parquet(os.path.join(out_dir, f"{safe_name}.parquet"), index=False)
    g.to_csv(os.path.join(out_dir, f"{safe_name}.csv"), index=False)
