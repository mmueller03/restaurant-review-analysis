# 05. Method and validation

## Three ways to read the reviews
| Method | What it does | Strength | Weakness |
|---|---|---|---|
| **VADER tone score** | Adds up positive and negative words from a fixed dictionary | Fast, free, no training needed | Misses complaints inside praise. Does not know words like "salty", "small" or "loud". |
| **Keyword topics** | Tags a review when a topic word appears (whole words only) | Repeatable every month | Can't tell praise from complaint ("generous portions" vs "small portions") |
| **Manual complaint codes** | Each review read and coded with a written codebook | Most accurate for 90 reviews | Takes time; one person's judgment |

The original class project used VADER and keyword topics. This rebuild adds the manual codes as the measure everything else is checked against.

## What the checks found (`reports/04_validation_report.txt`)
- **All 11 data checks pass** (row counts, ids, restaurants, every review coded, codes valid, scores in range).
- **VADER missed most complaints.** 46 of 90 reviews contain a complaint. VADER called only 5 of them negative and 31 of them positive. Example: "The sauces were delicious, but my classic bowl was super salty" scores +0.83, strongly positive.
- **VADER still ranked the restaurants correctly.** Average tone and complaint rate put the three locations in the same order. So the original "Poke Paradise leads, Aloha Bowl needs the most help" finding holds. The gap is just much bigger than VADER shows: 67% of Aloha Bowl reviews contain a complaint, versus 37% at Poke Paradise.
- **Part-of-word matching created false counts** (see cleaning log, decision 4). Fixed.
- **All six original recommendations hold.** Each is backed by 3 to 5 separate complaints at that location.
- **Two issues the original missed:** Island Fresh has 4 complaints about freshness being inconsistent (as many as about speed), and Aloha Bowl has 4 complaints about price.

## Limits
- 90 short reviews is a small sample. A topic with 4 complaints out of 30 reviews is a signal to test, not proof.
- No dates, so we can't tell if problems are new or getting better.
- The keyword lists were written after reading these reviews. They repeat the manual codes on this data, but must be re-checked on new reviews before being trusted alone.
- One person coded the complaints. A second coder would make the codes stronger.
