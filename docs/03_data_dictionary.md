# 03. Data dictionary

## `data/processed/reviews_scored.csv`
| Column | Meaning |
|---|---|
| `review_id` | Row number in the raw file (0 to 89). Never changes. |
| `restaurant` | Aloha Bowl, Island Fresh or Poke Paradise |
| `review_text` | The review with spacing tidied. Wording untouched, so it can be quoted. |
| `text_for_matching` | Lowercase copy with punctuation removed, used only for keyword search |
| `word_count` | Number of words |
| `vader_score` | Tone score from VADER, from -1 (very negative) to +1 (very positive). VADER is a free tool that looks up each word in a dictionary of positive and negative words and adds them up. |
| `vader_label` | Positive if the score is 0.05 or more, Negative if -0.05 or less, otherwise Neutral (VADER's standard cutoffs) |
| `keyword_topics` | Complaint topics whose keywords appear as whole words (see `scripts/config.py`) |
| `has_complaint` | 1 if the review contains a complaint, even a small one inside praise. From the manual read. |
| `complaint_topic` | The main complaint, from the codebook below. Blank if none. |
| `note` | Why a borderline review was coded the way it was |

## Complaint codebook
A **complaint** is anything the customer says was wrong, missing or could be better. "Good poke, but it was expensive" counts. A review that only praises does not. Each review gets at most one topic: the main one.

| Group | Topic code | Plain meaning |
|---|---|---|
| Recipe and food quality | `salt_sauce` | Too salty, or the shoyu (soy) sauce |
| | `spice_level` | Too spicy |
| | `rice_texture` | Rice undercooked or wrong texture |
| | `ingredient_freshness` | Fish or toppings not fresh every visit |
| | `flavor` | Not enough flavor |
| Menu gaps | `plant_based_options` | Not enough vegan or vegetarian choices |
| | `portion_size` | Bowls too small or not filling |
| | `drink_options` | Not enough drinks |
| | `menu_unchanged` | Menu never changes |
| Speed and service | `wait_speed` | Slow service, long wait |
| | `order_accuracy` | Order mistake |
| | `staff_friendliness` | Staff could be friendlier |
| Dining space | `noise` | Too loud |
| | `crowding_seating` | Crowded, cramped, not enough seats |
| | `parking` | Hard to park |
| Price | `price_value` | Too expensive |
