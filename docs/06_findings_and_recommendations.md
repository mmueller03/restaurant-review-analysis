# 06. Findings and recommendations

## 1. How the restaurants differ
| Restaurant | Avg VADER tone | Reviews that sound positive (VADER) | Reviews with a complaint (manual read) | Main complaints |
|---|---|---|---|---|
| Poke Paradise | 0.53 | 90% | 37% (11 of 30) | Small portions, few drinks, tight seating |
| Island Fresh | 0.42 | 77% | 50% (15 of 30) | Slow at lunch, freshness not consistent |
| Aloha Bowl | 0.33 | 70% | 67% (20 of 30) | Too salty, few vegan options, price, noise |

Poke Paradise is the strongest location. Aloha Bowl needs the most attention: two out of three of its reviews contain a complaint, even though VADER calls 70% of them positive.

![Tone versus complaints](../reports/charts/01_tone_vs_complaints.png)
![Top complaints by restaurant](../reports/charts/02_top_complaints_by_restaurant.png)

## 2. Adjust one bowl: lower the salt in the Aloha Classic Bowl
**Evidence:** 4 Aloha Bowl complaints about salt or shoyu sauce, 3 naming the classic bowl.
> "The sauces were delicious, but my classic bowl was super salty."
> "The classic bowl was oversalted. It ruined it for me."
> "Too salty sometimes, especially the shoyu sauce."

**Action:** reduce salt in the shoyu sauce and offer sauce on the side. Cheap, fast, and keeps a bowl customers already like.

## 3. Add two bowls
**Garden Island Power Bowl (plant-based).** 4 Aloha Bowl complaints about too few vegan or vegetarian choices.
> "They need more choices for vegans." / "Fresh ingredients but limited vegan choices."

Tofu, brown rice or greens, roasted sweet potato, edamame, avocado, cucumber, seaweed salad, pickled vegetables, sesame ginger sauce.

**Island Crunch Protein Bowl (bigger, protein-forward).** 4 Poke Paradise complaints that bowls are small or not filling, while creative and seasonal bowls get praise.
> "Ingredients taste very fresh, but bowls could be more filling." / "Fish is good quality, but sometimes portions feel small."

Salmon and/or shrimp, rice, cucumber, avocado, edamame, pickled onion, crispy onion or coconut crunch, optional double protein.

Concept images: `assets/`.

## 4. Three location changes
| Location | Change | Evidence |
|---|---|---|
| Island Fresh | Speed up the lunch rush: extra help at peak, better prep flow, a final order check | 4 complaints about waits plus 1 forgotten drink. "Would like faster service during lunch rush." |
| Aloha Bowl | Lower the music and ease crowding | 3 complaints about noise plus 1 about crowding. "Music can be loud sometimes, making conversations difficult." |
| Poke Paradise | Add drink options (and the bigger bowl above) | 3 complaints about drinks. "Amazing poke but the drinks menu is pretty limited." |

## 5. New in this rebuild: two issues the class version missed
- **Island Fresh freshness is inconsistent** (4 complaints, as many as about speed). "The fish is fresh sometimes, but not other times." Worth a supplier and storage check before it becomes the location's reputation.
- **Aloha Bowl price** (4 complaints). "Friendly staff but the prices seem high." Don't cut prices yet; the salt fix and new bowl may change how customers feel about value. Watch it in the monthly review.

## 6. How AI was used, and should the owner keep using it?
In the class project, ChatGPT helped summarize patterns, refine the recommendations and check that the new bowls did not copy existing menu items, and an image tool made the bowl concept pictures. This rebuild shows why a person should stay in the loop: the automatic tone score missed 41 of 46 complaints. **Recommendation:** use automatic tools to sort reviews each month, but have a person read the complaints before any menu or staffing decision.

## 7. Action plan
1. **Quick fixes (weeks 1 to 4):** salt fix at Aloha Bowl, lunch rush plan at Island Fresh, lower music at Aloha Bowl, freshness check at Island Fresh.
2. **Menu tests (months 2 to 3):** launch both new bowls as limited-time specials. Track sales and reviews.
3. **Measure monthly:** rerun this pipeline on new reviews and track the complaint rate per location. Add star ratings, dates and sales data so changes can be measured in dollars.
