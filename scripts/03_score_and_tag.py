"""Phase 5: add the three measures for each review.

1. VADER sentiment score (a dictionary-based tone score from -1 to +1)
2. Keyword topic tags, matched on whole words
3. The complaint codes from the manual read (data/labels/review_codes.csv)

Also rebuilds the ORIGINAL notebook's keyword method (part-of-word matching)
so the validation step can compare the two.
Run: python scripts/03_score_and_tag.py
"""
import re
import pandas as pd
from nltk.sentiment import SentimentIntensityAnalyzer
from config import (CLEAN_FILE, CODES_FILE, SCORED_FILE, TOPIC_KEYWORDS,
                    POSITIVE_CUTOFF, NEGATIVE_CUTOFF)

df = pd.read_csv(CLEAN_FILE)
codes = pd.read_csv(CODES_FILE).fillna({"complaint_topic": "", "note": ""})

# 1. VADER sentiment
sia = SentimentIntensityAnalyzer()
df["vader_score"] = df["review_text"].apply(lambda t: sia.polarity_scores(t)["compound"])

def label(score):
    if score >= POSITIVE_CUTOFF:
        return "Positive"
    if score <= NEGATIVE_CUTOFF:
        return "Negative"
    return "Neutral"

df["vader_label"] = df["vader_score"].apply(label)

# 2. Whole-word keyword tags
def whole_word(text, phrase):
    return re.search(r"(?<![a-z])" + re.escape(phrase) + r"(?![a-z])", text) is not None

def keyword_topics(text):
    hits = [topic for topic, words in TOPIC_KEYWORDS.items() if any(whole_word(text, w) for w in words)]
    return ";".join(hits)

df["keyword_topics"] = df["text_for_matching"].apply(keyword_topics)

# 3. Manual complaint codes
df = df.merge(codes[["review_id", "has_complaint", "complaint_topic", "note"]], on="review_id", how="left")

df.to_csv(SCORED_FILE, index=False)
print(f"Saved {len(df)} rows to {SCORED_FILE}")
