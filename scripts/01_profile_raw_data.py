"""Phase 3: look at the raw file and change nothing.

Writes reports/01_raw_data_profile.txt.
Run: python scripts/01_profile_raw_data.py
"""
import re
import pandas as pd
from config import RAW_FILE, REPORTS

df = pd.read_csv(RAW_FILE)
lines = []
add = lines.append

add("RAW DATA PROFILE: restaurant_reviews.csv")
add("=" * 60)
add(f"Rows: {len(df)}   Columns: {len(df.columns)} -> {list(df.columns)}")
add("")
add("Reviews per restaurant:")
for name, n in df["restaurant"].value_counts().sort_index().items():
    add(f"  {name:<15} {n}")
add("")
add("Missing values per column:")
for col, n in df.isna().sum().items():
    add(f"  {col:<15} {n}")
add("")
add(f"Exact duplicate rows: {df.duplicated().sum()}")
add(f"Duplicate review text: {df['review'].duplicated().sum()}")
add("")
words = df["review"].str.split().str.len()
add(f"Words per review: min {words.min()}, median {words.median():.0f}, max {words.max()}")
add("")
double_space = df["review"].str.contains(r"\s{2,}")
add(f"Reviews with double spaces: {double_space.sum()} (ids {list(df.index[double_space])})")
non_ascii = df["review"].apply(lambda s: bool(re.search(r"[^\x00-\x7f]", s)))
add(f"Reviews with non-ASCII characters (curly dashes etc.): {non_ascii.sum()} (ids {list(df.index[non_ascii])})")
add("")
add("Columns NOT in the file (limits what we can answer):")
add("  no star rating, no review date, no reviewer id, no sales data")

out = REPORTS / "01_raw_data_profile.txt"
out.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
print(f"\nSaved {out}")
