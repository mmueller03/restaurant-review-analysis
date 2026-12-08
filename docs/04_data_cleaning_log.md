# 04. Data cleaning log

Profiling first (`reports/01_raw_data_profile.txt`), changing nothing. What it found:
- 90 rows, 2 columns, 30 reviews per restaurant, no missing values, no duplicates.
- Reviews are short: 4 to 17 words, median 9.
- 5 reviews have double spaces; 2 have special characters (a long dash).
- No star rating, date, reviewer id or sales column. This limits what can be proved.

## Numbered decisions (`scripts/02_clean_reviews.py`)
1. **Stable id.** Each review gets `review_id` = its row number, so codes and quotes can always be traced back.
2. **Keep the wording.** Only spacing is tidied and the long dash becomes " - ". Quotes in the deck must match what the customer wrote.
   - Side effect worth knowing: in review 39 ("hit or miss—sometimes overripe") the long dash glued two words together, so VADER could not see the word "miss". After splitting them, VADER reads it as negative. This is why Island Fresh has 2 VADER-negative reviews here and 1 in the original notebook, and Poke Paradise averages 0.53 here and 0.52 there.
3. **Separate matching text.** A lowercase, punctuation-free copy is used for keyword search only. Apostrophes stay so "hasn't" still matches.
4. **Whole-word matching (fix to the original notebook).** The class notebook searched for keywords anywhere inside words. That made "pricey" and "prices" count as **rice** complaints, and "Wi-fi is fast" count as a **speed** comment. This project matches whole words and short phrases only. Full list in `reports/04_validation_report.txt`, section B2.
5. **Count complaints, not mentions.** The original counted every review that mentioned a topic. But "Generous portions" and "bowls are small" both mention portions and mean opposite things. This project codes whether each review actually complains, using the codebook in `03_data_dictionary.md`.
