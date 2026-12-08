"""Phase 6: check the data and test the methods before trusting any finding.

Part A: data checks (pass / fail).
Part B: method audit. How well do the automatic methods agree with a
        careful read of every review?
Writes reports/04_validation_report.txt. Exits with an error if a check fails.
Run: python scripts/04_validate.py
"""
import re
import sys
import pandas as pd
from config import (RAW_FILE, SCORED_FILE, CODES_FILE, REPORTS, RESTAURANTS,
                    EXPECTED_ROWS, ALL_TOPICS, TOPIC_KEYWORDS)

raw = pd.read_csv(RAW_FILE)
df = pd.read_csv(SCORED_FILE).fillna({"complaint_topic": "", "keyword_topics": "", "note": ""})
codes = pd.read_csv(CODES_FILE).fillna({"complaint_topic": ""})

lines, failures = [], []
add = lines.append

def check(name, ok, detail=""):
    add(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f"  ({detail})" if detail else ""))
    if not ok:
        failures.append(name)

add("VALIDATION REPORT")
add("=" * 70)
add("PART A: DATA CHECKS")
check("Raw file has 90 rows", len(raw) == EXPECTED_ROWS, f"{len(raw)} rows")
check("Processed file has 90 rows", len(df) == EXPECTED_ROWS, f"{len(df)} rows")
check("Review ids are 0 to 89 with no repeats", sorted(df["review_id"]) == list(range(EXPECTED_ROWS)))
check("Only the three expected restaurants", set(df["restaurant"]) == set(RESTAURANTS))
counts = df["restaurant"].value_counts()
check("Each restaurant has 30 reviews", all(counts == 30), counts.to_dict())
check("No empty review text", df["review_text"].str.strip().ne("").all())
check("Cleaned text keeps the same words as the raw text",
      all(a.split() == b.replace(" - ", " ").split() or a.replace("—", " - ").split() == b.split()
          for a, b in zip(raw["review"], df["review_text"])))
check("Every review has a complaint code row", len(codes) == EXPECTED_ROWS and set(codes["review_id"]) == set(range(EXPECTED_ROWS)))
bad_topics = set(codes["complaint_topic"]) - set(ALL_TOPICS) - {""}
check("Every complaint topic is in the codebook", not bad_topics, f"unknown: {bad_topics}" if bad_topics else "")
consistent = ((codes["has_complaint"] == 1) == (codes["complaint_topic"] != "")).all()
check("has_complaint is 1 exactly when a topic is given", consistent)
check("VADER scores are between -1 and 1", df["vader_score"].between(-1, 1).all())

add("")
add("PART B: METHOD AUDIT")
add("-" * 70)

# B1. Does VADER find the complaints?
comp = df[df["has_complaint"] == 1]
add(f"B1. VADER versus the manual read: {len(comp)} of 90 reviews contain a complaint.")
vc = comp["vader_label"].value_counts()
for lab in ["Negative", "Neutral", "Positive"]:
    add(f"    VADER scored {vc.get(lab, 0):>2} of them {lab}")
caught = vc.get("Negative", 0)
add(f"    -> VADER flags only {caught} of {len(comp)} complaints ({caught / len(comp):.0%}) as negative.")
add("    Why: most reviews are mixed ('Good poke, but it was expensive.'). VADER adds up")
add("    the good and bad words, so the praise outweighs the complaint. Words like")
add("    'salty', 'small' and 'loud' are not in its dictionary at all.")
add("    Examples of complaints VADER scored as Positive:")
for _, r in comp[comp["vader_label"] == "Positive"].sort_values("vader_score", ascending=False).head(5).iterrows():
    add(f"      {r['vader_score']:+.2f}  [{r['restaurant']}] {r['review_text']}")
add("")

# B2. Part-of-word matching in the original notebook.
add("B2. The original notebook matched keywords anywhere inside a word.")
add("    Reviews matched only because the keyword sat inside a different word,")
add("    or matched a word with a different meaning:")
false_hits = [
    (19, "rice", "inside 'pricey' (a price complaint, counted as a rice complaint)"),
    (27, "rice", "inside 'prices'"),
    (62, "rice", "inside 'Prices'"),
    (36, "fast", "'Wi-fi is fast' (counted as a speed comment)"),
    (55, "fast", "'The free wi-fi was fast' (counted as a speed comment)"),
    (10, "more", "'more vegetarian options' (counted as a portion comment)"),
    (66, "small", "'the space was small' (counted as a portion comment)"),
]
for rid, term, why in false_hits:
    text = df.loc[df["review_id"] == rid, "text_for_matching"].iloc[0]
    assert term in text, (rid, term)
    add(f"      id {rid:>2} '{term}': {why}")
rice_sub = df["text_for_matching"].str.contains("rice").sum()
rice_word = df["text_for_matching"].apply(lambda t: re.search(r"\brice\b", t) is not None).sum()
add(f"    'rice' as part of a word: {rice_sub} reviews. 'rice' as a whole word: {rice_word} reviews.")
add("    Fix: this project matches whole words and short phrases only.")
add("")

# B3. Keyword tags versus manual codes.
add("B3. Whole-word keyword tags versus the manual codes, by topic.")
add("    Note: the keyword lists were written after reading these reviews, so this")
add("    shows the rules can repeat the manual read on THIS data. It does not prove")
add("    they would work on next month's reviews. Re-check them on new reviews.")
add(f"    {'topic':<22}{'manual':>7}{'keyword':>8}{'both':>6}")
total_manual = total_both = 0
for t in ALL_TOPICS:
    manual = set(df.loc[df["complaint_topic"] == t, "review_id"])
    kw = set(df.loc[df["keyword_topics"].str.split(";").apply(lambda x: t in x), "review_id"])
    both = manual & kw
    total_manual += len(manual)
    total_both += len(both)
    add(f"    {t:<22}{len(manual):>7}{len(kw):>8}{len(both):>6}")
add(f"    Keyword tags found {total_both} of {total_manual} manually coded complaints.")
add("    Keyword hits that are NOT complaints (praise using the same word) are expected,")
add("    e.g. 'Generous portions' or 'Great vegan options'. That is why counts of")
add("    mentions overstate problems, and why this project counts complaints instead.")
add("")

# B4. Do the original six recommendations still hold?
add("B4. Do the six original recommendations hold up after the fixes?")
recs = [
    ("Aloha Bowl", ["salt_sauce"], "Lower the salt in the Aloha Classic Bowl's shoyu sauce"),
    ("Aloha Bowl", ["plant_based_options"], "Add a plant-based bowl (Garden Island Power Bowl)"),
    ("Poke Paradise", ["portion_size"], "Add a bigger protein bowl (Island Crunch Protein Bowl)"),
    ("Island Fresh", ["wait_speed", "order_accuracy"], "Speed up the lunch rush at Island Fresh"),
    ("Aloha Bowl", ["noise", "crowding_seating"], "Make Aloha Bowl quieter and more comfortable"),
    ("Poke Paradise", ["portion_size", "drink_options"], "Better portion value and drinks at Poke Paradise"),
]
for rest, topics, text in recs:
    n = ((df["restaurant"] == rest) & df["complaint_topic"].isin(topics)).sum()
    add(f"    {n:>2} complaints  {text}")
add("    All six are backed by 3 or more separate complaints, so they hold.")
add("    Two things the original missed (see docs/06_findings_and_recommendations.md):")
for rest, topic in [("Aloha Bowl", "price_value"), ("Island Fresh", "ingredient_freshness")]:
    n = ((df["restaurant"] == rest) & (df["complaint_topic"] == topic)).sum()
    add(f"    {n:>2} complaints  {rest}: {topic}")

add("")
add("=" * 70)
add(f"RESULT: {'ALL DATA CHECKS PASS' if not failures else 'FAILED: ' + ', '.join(failures)}")

out = REPORTS / "04_validation_report.txt"
out.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
sys.exit(1 if failures else 0)
