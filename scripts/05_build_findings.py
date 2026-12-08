"""Phase 7: build the findings tables, charts and answer key.

Writes:
  reports/complaints_by_restaurant.csv   complaint rate and VADER summary per restaurant
  reports/complaint_topics.csv           complaint counts by restaurant and topic
  reports/recommendation_evidence.csv    each recommendation with its customer quotes
  reports/charts/*.png                   charts used in the README
  reports/answer_key.txt                 every number quoted in the docs
Run: python scripts/05_build_findings.py
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from config import SCORED_FILE, REPORTS, CHARTS, RESTAURANTS, TOPIC_GROUPS, TOPIC_LABELS

df = pd.read_csv(SCORED_FILE).fillna({"complaint_topic": "", "keyword_topics": "", "note": ""})
CHARTS.mkdir(parents=True, exist_ok=True)

# Chart style: thin marks, light grid, text in gray ink, one fixed color per restaurant.
COLORS = {"Aloha Bowl": "#257de0", "Island Fresh": "#f47230", "Poke Paradise": "#00b894"}
INK, INK2 = "#191919", "#666666"
plt.rcParams.update({
    "font.size": 11, "axes.edgecolor": "#cccccc", "axes.labelcolor": INK2,
    "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False,
    "axes.spines.right": False, "axes.titleweight": "bold", "axes.titlecolor": INK,
    "axes.titlelocation": "left",
})

# ---- Table 1: per restaurant ----
summary = (df.groupby("restaurant")
             .agg(reviews=("review_id", "count"),
                  avg_vader=("vader_score", "mean"),
                  vader_positive=("vader_label", lambda s: (s == "Positive").sum()),
                  vader_negative=("vader_label", lambda s: (s == "Negative").sum()),
                  complaints=("has_complaint", "sum"))
             .reindex(RESTAURANTS))
summary["vader_positive_rate"] = summary["vader_positive"] / summary["reviews"]
summary["complaint_rate"] = summary["complaints"] / summary["reviews"]
summary.round(4).to_csv(REPORTS / "complaints_by_restaurant.csv")

# ---- Table 2: topics ----
comp = df[df["has_complaint"] == 1]
topic_table = (comp.groupby(["complaint_topic", "restaurant"]).size()
                   .unstack(fill_value=0).reindex(columns=RESTAURANTS, fill_value=0))
topic_table["total"] = topic_table.sum(axis=1)
group_of = {t: g for g, ts in TOPIC_GROUPS.items() for t in ts}
topic_table.insert(0, "group", [group_of[t] for t in topic_table.index])
topic_table.insert(1, "plain_label", [TOPIC_LABELS[t] for t in topic_table.index])
topic_table = topic_table.sort_values("total", ascending=False)
topic_table.to_csv(REPORTS / "complaint_topics.csv")

# ---- Table 3: recommendation evidence ----
RECS = [
    ("1. Lower the salt in the Aloha Classic Bowl's shoyu sauce, offer sauce on the side", "Aloha Bowl", ["salt_sauce"]),
    ("2. Add the Garden Island Power Bowl (plant-based)", "Aloha Bowl", ["plant_based_options"]),
    ("3. Add the Island Crunch Protein Bowl (bigger, protein-forward)", "Poke Paradise", ["portion_size"]),
    ("4. Speed up the Island Fresh lunch rush", "Island Fresh", ["wait_speed", "order_accuracy"]),
    ("5. Make Aloha Bowl quieter and less crowded", "Aloha Bowl", ["noise", "crowding_seating"]),
    ("6. Add drink options at Poke Paradise", "Poke Paradise", ["drink_options"]),
    ("New A. Check freshness consistency at Island Fresh", "Island Fresh", ["ingredient_freshness"]),
    ("New B. Watch price value at Aloha Bowl", "Aloha Bowl", ["price_value"]),
]
rows = []
for rec, rest, topics in RECS:
    ev = df[(df["restaurant"] == rest) & df["complaint_topic"].isin(topics)]
    rows.append({"recommendation": rec, "restaurant": rest, "complaints": len(ev),
                 "share_of_location_reviews": round(len(ev) / 30, 3),
                 "quotes": " | ".join(ev["review_text"])})
recs = pd.DataFrame(rows)
recs.to_csv(REPORTS / "recommendation_evidence.csv", index=False)

# ---- Chart 1: VADER tone versus complaint rate (two panels, one scale each) ----
fig, axes = plt.subplots(1, 2, figsize=(10, 3.8))
for ax, col, title, note in [
    (axes[0], "vader_positive_rate", "VADER says: share of reviews that sound positive", "Reads mixed reviews as happy"),
    (axes[1], "complaint_rate", "Careful read: share of reviews with a complaint", "Same ranking, much bigger gaps"),
]:
    vals = summary[col] * 100
    bars = ax.barh(RESTAURANTS[::-1], vals[RESTAURANTS[::-1]], height=0.55,
                   color=[COLORS[r] for r in RESTAURANTS[::-1]])
    for b, v in zip(bars, vals[RESTAURANTS[::-1]]):
        ax.text(v + 1.5, b.get_y() + b.get_height() / 2, f"{v:.0f}%", va="center", color=INK)
    ax.set_xlim(0, 100)
    ax.set_title(title, fontsize=11)
    ax.xaxis.grid(True, color="#eeeeee"); ax.set_axisbelow(True)
    ax.set_xlabel(note)
fig.tight_layout()
fig.savefig(CHARTS / "01_tone_vs_complaints.png", dpi=200)
plt.close(fig)

# ---- Chart 2: top complaint topics per restaurant (small multiples) ----
fig, axes = plt.subplots(1, 3, figsize=(14, 4.4), sharex=True)
for ax, rest in zip(axes, RESTAURANTS):
    s = comp[comp["restaurant"] == rest]["complaint_topic"].value_counts()
    s = s[s >= 2].sort_values()
    labels = [TOPIC_LABELS[t] for t in s.index]
    ax.barh(labels, s.values, height=0.55, color=COLORS[rest])
    for i, v in enumerate(s.values):
        ax.text(v + 0.1, i, str(v), va="center", color=INK)
    ax.set_title(f"{rest}\n{int(summary.loc[rest, 'complaints'])} of 30 reviews complain", fontsize=11)
    ax.xaxis.grid(True, color="#eeeeee"); ax.set_axisbelow(True)
    ax.set_xlim(0, 6)
axes[1].set_xlabel("Number of reviews with this complaint (topics with 2 or more shown)")
fig.tight_layout()
fig.savefig(CHARTS / "02_top_complaints_by_restaurant.png", dpi=200)
plt.close(fig)

# ---- Chart 3: what VADER scored the complaints ----
order = ["Negative", "Neutral", "Positive"]
vc = comp["vader_label"].value_counts().reindex(order, fill_value=0)
fig, ax = plt.subplots(figsize=(7, 2.8))
ax.barh(order[::-1], vc[order[::-1]].values, height=0.55, color="#257de0")
for i, v in enumerate(vc[order[::-1]].values):
    ax.text(v + 0.4, i, str(v), va="center", color=INK)
ax.set_title(f"How VADER scored the {len(comp)} reviews that contain a complaint", fontsize=11)
ax.set_xlabel("Number of reviews")
ax.xaxis.grid(True, color="#eeeeee"); ax.set_axisbelow(True)
fig.tight_layout()
fig.savefig(CHARTS / "03_vader_on_complaints.png", dpi=200)
plt.close(fig)

# ---- Answer key ----
L = ["ANSWER KEY: every number used in the README and docs", "=" * 60, ""]
L.append("Per restaurant (30 reviews each):")
for r in RESTAURANTS:
    s = summary.loc[r]
    L.append(f"  {r:<14} avg VADER {s.avg_vader:.2f} | VADER positive {s.vader_positive_rate:.1%} | "
             f"VADER negative {int(s.vader_negative)} | complaints {int(s.complaints)} ({s.complaint_rate:.1%})")
L.append("")
L.append(f"All reviews: {len(df)}; with a complaint: {len(comp)} ({len(comp)/len(df):.0%})")
L.append(f"VADER on the complaints: Negative {vc['Negative']}, Neutral {vc['Neutral']}, Positive {vc['Positive']}")
L.append("")
L.append("Complaint topics (total, by restaurant):")
for t, r in topic_table.iterrows():
    L.append(f"  {r['plain_label']:<32} {r['total']:>2}  " + ", ".join(f"{x} {r[x]}" for x in RESTAURANTS if r[x]))
L.append("")
L.append("Recommendations and their evidence:")
for _, r in recs.iterrows():
    L.append(f"  {r['complaints']} complaints  {r['recommendation']}")
(REPORTS / "answer_key.txt").write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L))
