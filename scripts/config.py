"""Shared paths and settings for every script in this project."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW_FILE = ROOT / "data" / "raw" / "restaurant_reviews.csv"
CODES_FILE = ROOT / "data" / "labels" / "review_codes.csv"
CLEAN_FILE = ROOT / "data" / "processed" / "reviews_clean.csv"
SCORED_FILE = ROOT / "data" / "processed" / "reviews_scored.csv"
REPORTS = ROOT / "reports"
CHARTS = REPORTS / "charts"

RESTAURANTS = ["Aloha Bowl", "Island Fresh", "Poke Paradise"]
EXPECTED_ROWS = 90

# VADER's standard cutoffs (the same ones the original class notebook used).
POSITIVE_CUTOFF = 0.05
NEGATIVE_CUTOFF = -0.05

# Complaint topics from the codebook (docs/03_data_dictionary.md),
# grouped into the kinds of decisions an owner makes.
TOPIC_GROUPS = {
    "Recipe and food quality": ["salt_sauce", "spice_level", "rice_texture", "ingredient_freshness", "flavor"],
    "Menu gaps": ["plant_based_options", "portion_size", "drink_options", "menu_unchanged"],
    "Speed and service": ["wait_speed", "order_accuracy", "staff_friendliness"],
    "Dining space": ["noise", "crowding_seating", "parking"],
    "Price": ["price_value"],
}
ALL_TOPICS = [t for group in TOPIC_GROUPS.values() for t in group]

TOPIC_LABELS = {
    "salt_sauce": "Too salty / shoyu sauce",
    "spice_level": "Too spicy",
    "rice_texture": "Rice texture",
    "ingredient_freshness": "Freshness not consistent",
    "flavor": "Not enough flavor",
    "plant_based_options": "Few vegan / vegetarian options",
    "portion_size": "Portions too small",
    "drink_options": "Few drink options",
    "menu_unchanged": "Menu never changes",
    "wait_speed": "Slow service / long wait",
    "order_accuracy": "Order mistake",
    "staff_friendliness": "Staff not friendly",
    "noise": "Too loud",
    "crowding_seating": "Crowded / not enough seats",
    "parking": "Parking",
    "price_value": "Too expensive",
}

# Keyword lists for each complaint topic, matched on WHOLE WORDS only.
# The original notebook matched pieces of words, which caused false matches
# (for example "rice" inside "pricey"). See docs/04_data_cleaning_log.md.
TOPIC_KEYWORDS = {
    "salt_sauce": ["salty", "salt", "oversalted", "shoyu"],
    "spice_level": ["too spicy", "quite spicy"],
    "rice_texture": ["rice", "undercooked"],
    "ingredient_freshness": ["overripe", "frozen", "didn't taste fresh", "not the freshest", "fresh sometimes", "hit or miss"],
    "flavor": ["not as flavorful", "bland"],
    "plant_based_options": ["vegan", "vegans", "vegetarian", "veggie"],
    "portion_size": ["portion", "portions", "filling", "bowls are small"],
    "drink_options": ["drink options", "drinks menu", "beverages"],
    "menu_unchanged": ["hasn't changed"],
    "wait_speed": ["wait times", "slow", "took a while", "faster service"],
    "order_accuracy": ["forgot"],
    "staff_friendliness": ["could be friendlier"],
    "noise": ["loud", "noisy"],
    "crowding_seating": ["crowded", "seating", "seats", "cramped"],
    "parking": ["parking can be tough"],
    "price_value": ["expensive", "pricey", "prices seem high"],
}
