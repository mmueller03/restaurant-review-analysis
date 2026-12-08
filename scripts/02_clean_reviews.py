"""Phase 4: clean the text and save a processed copy. The raw file is never changed.

Each change is a numbered decision in docs/04_data_cleaning_log.md.
Run: python scripts/02_clean_reviews.py
"""
import re
import pandas as pd
from config import RAW_FILE, CLEAN_FILE

raw = pd.read_csv(RAW_FILE)
df = raw.copy()

# Decision 1: give each review a stable id (its row number in the raw file).
df.insert(0, "review_id", range(len(df)))

# Decision 2: keep the original wording for quotes. Only fix spacing and curly dashes.
df["review_text"] = (
    df["review"]
    .str.replace("—", " - ", regex=False)
    .str.replace(r"\s+", " ", regex=True)
    .str.strip()
)

# Decision 3: a lowercase copy for keyword matching. Apostrophes are kept
# so "hasn't" and "didn't" still match.
def for_matching(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9'\s-]", " ", text)
    return re.sub(r"\s+", " ", text).strip()

df["text_for_matching"] = df["review_text"].apply(for_matching)

# Decision 4: word count, for context only.
df["word_count"] = df["review_text"].str.split().str.len()

df = df.drop(columns=["review"])
CLEAN_FILE.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(CLEAN_FILE, index=False)
print(f"Saved {len(df)} rows to {CLEAN_FILE}")
