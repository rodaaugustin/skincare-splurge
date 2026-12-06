import csv
import random
from pathlib import Path


# AI-assisted: looks up a moisturizer in the project's cosmetics dataset.
def find_moisturizer(product_name: str) -> dict:
    """Find a moisturizer by name and return its brand, price, and ingredients."""
    csv_path = Path(__file__).with_name("cosmetics.csv")
    search_name = product_name.strip().casefold()

    with csv_path.open(encoding="utf-8-sig", newline="") as file:
        for product in csv.DictReader(file):
            if product["Label"] != "Moisturizer":
                continue

            if product["Name"].strip().casefold() == search_name:
                return {
                    "name": product["Name"],
                    "brand": product["Brand"],
                    "price": float(product["Price"]),
                    "ingredients": product["Ingredients"],
                }

    return {"error": f"No moisturizer named '{product_name}' was found."}
    # AI-assisted: compares the prices and listed ingredients of two moisturizers.
def compare_moisturizers(first_name: str, second_name: str) -> dict:
    """Look up two moisturizers by name and return their prices, price gap, and shared ingredients."""
    first = find_moisturizer(first_name)
    if "error" in first:
        return first

    second = find_moisturizer(second_name)
    if "error" in second:
        return second

    def ingredient_names(product):
        names = product["ingredients"].split(",")
        return {name.strip().casefold() for name in names if name.strip()}

    shared = ingredient_names(first) & ingredient_names(second)

    return {
        "first_name": first["name"],
        "first_price": first["price"],
        "second_name": second["name"],
        "second_price": second["price"],
        "price_difference": abs(first["price"] - second["price"]),
        "shared_ingredients": sorted(shared),
    }



# Data-processing functions (written).
# Each one has type hints and a docstring so the agent knows when to use it.

def find_moisturizers_by_skin_type(skin_type: str) -> list:
    """Find moisturizers for a given skin type (Combination, Dry, Normal, Oily, or Sensitive)."""
    skin_key = skin_type.strip().capitalize()

    if skin_key not in ["Combination", "Dry", "Normal", "Oily", "Sensitive"]:
        return [{"error": f"{skin_type} is not a valid skin type."}]

    csv_path = Path(__file__).with_name("cosmetics.csv")
    results = []

    with csv_path.open(encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            if row["Label"] == "Moisturizer" and row[skin_key] == "1":
                results.append({
                    "name": row["Name"],
                    "brand": row["Brand"],
                    "price": float(row["Price"]),
                })

    return results


def budget_vs_splurge_game(skin_type: str, budget_limit: float = 40.0) -> dict:
    """Pick one budget moisturizer and one splurge moisturizer for a skin type and compare them."""
    products = find_moisturizers_by_skin_type(skin_type)
    if products and "error" in products[0]:
        return products[0]

    in_budget = []
    over_budget = []

    for product in products:
        if product["price"] <= budget_limit:
            in_budget.append(product)
        else:
            over_budget.append(product)

    if not in_budget:
        return {"error": "No moisturizers are within that budget. Try a higher budget."}    

    if not over_budget:
        return {"error": "No moisturizers are above that budget. Try a lower budget."}


     # random.choice picks one product at random from each list, so each game
     # compares a different pair. Without it, it would always pick the first product.

    budget_pick = random.choice(in_budget)
    splurge_pick = random.choice(over_budget)
    comparison = compare_moisturizers(budget_pick["name"], splurge_pick["name"])
    
    return comparison
    

    
