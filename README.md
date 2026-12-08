# Restaurant Review Analysis: Menu and Operations Recommendations

**[View the presentation →](https://mmueller03.github.io/restaurant-review-analysis/)** (12 slides with the full speaker script beside each one)

**Business question:** A three-location poke bowl chain has 90 customer reviews. What should the owner fix, add to the menu, and change at each location?

**Answer in one line:** Poke Paradise is the strongest location and Aloha Bowl needs the most help. Lower the salt in the Aloha Classic Bowl, add a plant-based bowl and a bigger protein bowl, and fix one operating problem per location (lunch speed, noise, drinks), all backed by customer quotes.

![Tone versus complaints](reports/charts/01_tone_vs_complaints.png)

## What I did
1. **Framed the owner's five questions** and what a good answer needs (`docs/01_project_brief.md`).
2. **Profiled the data** before changing anything: 90 reviews, 30 per location, no gaps or duplicates, but no ratings, dates or sales.
3. **Cleaned the text** with each decision written down (`docs/04_data_cleaning_log.md`).
4. **Scored every review three ways:** an automatic tone score (VADER), keyword topics, and a careful read of each review using a written codebook.
5. **Tested the methods before trusting them** (`reports/04_validation_report.txt`). This is where the most useful findings came from:
   - The automatic tone score called **31 of 46 complaints positive**, because most reviews mix praise with a complaint ("The sauces were delicious, but my classic bowl was super salty" scores +0.83). It still ranked the three locations correctly, but hid how big the gap is: **67%** of Aloha Bowl reviews contain a complaint versus **37%** at Poke Paradise.
   - The class version searched for keywords inside other words, so "pricey" counted as a **rice** complaint. Fixed by matching whole words.
   - All six original recommendations still hold, and the rebuild found **two issues the class version missed:** inconsistent freshness at Island Fresh and price at Aloha Bowl.
6. **Wrote recommendations with evidence and a test-first action plan** (`docs/06_findings_and_recommendations.md`).

## Recommendations
| # | Recommendation | Evidence |
|---|---|---|
| 1 | Lower the salt in the Aloha Classic Bowl's shoyu sauce; offer sauce on the side | 4 complaints |
| 2 | Add the Garden Island Power Bowl (plant-based) | 4 complaints about few vegan options at Aloha Bowl |
| 3 | Add the Island Crunch Protein Bowl (bigger, more protein) | 4 complaints about small portions at Poke Paradise |
| 4 | Speed up the Island Fresh lunch rush | 5 complaints |
| 5 | Lower the music and ease crowding at Aloha Bowl | 4 complaints |
| 6 | Add drink options at Poke Paradise | 3 complaints |
| New | Check freshness consistency at Island Fresh; watch price at Aloha Bowl | 4 complaints each |

![Top complaints by restaurant](reports/charts/02_top_complaints_by_restaurant.png)

| Garden Island Power Bowl | Island Crunch Protein Bowl |
|---|---|
| ![](assets/garden_island_power_bowl_concept.jpg) | ![](assets/island_crunch_protein_bowl_concept.jpg) |

*Concept images made with an AI image tool, not real menu photos.*

## Project phases
| Phase | Output | Status |
|---|---|---|
| 1. Brief | `docs/01_project_brief.md` | Done |
| 2. Data sources | `docs/02_data_sources.md` | Done |
| 3. Profiling (look, change nothing) | `scripts/01_profile_raw_data.py`, `reports/01_raw_data_profile.txt` | Done |
| 4. Cleaning with a decision log | `scripts/02_clean_reviews.py`, `docs/04_data_cleaning_log.md` | Done |
| 5. Scoring and coding | `scripts/03_score_and_tag.py`, `data/labels/review_codes.csv`, `docs/03_data_dictionary.md` | Done |
| 6. Validation and method audit | `scripts/04_validate.py`, `reports/04_validation_report.txt`, `docs/05_method_and_validation.md` | Done, all checks pass |
| 7. Findings and recommendations | `scripts/05_build_findings.py`, `reports/`, `docs/06_findings_and_recommendations.md` | Done |
| Presentation | `index.html` + `slides/` (the 11-slide class deck plus a 12th slide on the rebuild check), also as PDF in `original/` | Done |
| Original class work | `original/` (Colab notebook as submitted) | Spring 2026 |

## Run it
```
pip install -r requirements.txt
python run_all.py
```
Takes a few seconds. Every number in the docs is in `reports/answer_key.txt`.

## Terms in plain English
- **Sentiment / tone score:** a number for how positive or negative a piece of text sounds.
- **VADER:** a free tool that scores tone by looking up each word in a list of positive and negative words.
- **Codebook:** a written list of categories and rules, so anyone coding the reviews would code them the same way.
- **Text mining:** turning written text into numbers and categories you can count.

## Limits
90 short reviews from a class case, no dates and no sales data. Treat each finding as something to test, not proof. Details in `docs/05_method_and_validation.md`.

*Built for GB891 Text Mining & Generation, M.S. in Business Analytics, University of Wisconsin-Madison, 2026. The restaurants are fictional.*
