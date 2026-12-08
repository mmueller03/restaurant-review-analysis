# 02. Data sources

| File | What it is | Rows | Source |
|---|---|---|---|
| `data/raw/restaurant_reviews.csv` | Customer reviews: restaurant name and review text | 90 | Provided by the course (GB891 Text Mining & Generation, UW-Madison M.S. in Business Analytics, Spring 2026) as a class case. The restaurants are fictional. |
| `data/labels/review_codes.csv` | One row per review: does it contain a complaint, and about what | 90 | Made in this project by reading each review against the codebook in `03_data_dictionary.md`. |

## Rules
- The raw file is never edited. All changes happen in code and are saved to `data/processed/`.
- The review codes are a judgment call. Each borderline case has a note in the `note` column so anyone can disagree with a specific line.

## Before publishing
The review file came from a course. Check that the course allows sharing it. If not, remove `data/raw/restaurant_reviews.csv` from the public repo and say in the README that the data is available on request.
