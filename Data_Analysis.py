"""
==========================================
Chocolate Data Pipeline (Clean + Analyze)
------------------------------------------
Steps:
1. Load JSON data
2. Filter chocolate products
3. Clean & normalize fields
4. Remove duplicates
5. Save to CSV
6. Basic analysis
==========================================
"""

import json
import csv


# ------------------------------
# Load JSON
# ------------------------------
def load_json(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


# ------------------------------
# Save CSV
# ------------------------------
def save_csv(data, file_path):
    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["id", "name", "brand", "category"]
        )
        writer.writeheader()
        writer.writerows(data)


# ------------------------------
# Helper Functions
# ------------------------------
def normalize_brand(brand):
    """Clean brand name (take first value, fix casing)."""
    if not brand:
        return "Unknown"

    brand = brand.split(",")[0].strip()
    return brand.title()


def is_chocolate_product(category):
    """Check if product is a valid chocolate item."""
    if not category:
        return False

    category = category.lower()

    # must contain chocolate
    if "chocolate" not in category:
        return False

    # exclude unwanted product types
    unwanted = [
        "biscuit", "cookie", "cake",
        "cereal", "spread", "drink",
        "powder", "dessert", "yogurt"
    ]

    return not any(word in category for word in unwanted)


# ------------------------------
# Data Cleaning
# ------------------------------
def clean_products(products):
    cleaned = []

    for product in products:
        product_id = product.get("id")
        name = product.get("product_name")
        category = product.get("categories", "")
        brand = product.get("brands")

        # skip invalid rows
        if not product_id or not name:
            continue

        if not is_chocolate_product(category):
            continue

        item = {
            "id": product_id,
            "name": name.strip(),
            "brand": normalize_brand(brand),
            "category": category.strip()
        }

        cleaned.append(item)

    return cleaned


# ------------------------------
# Remove Duplicates
# ------------------------------
def remove_duplicates(data):
    seen = set()
    unique = []

    for item in data:
        if item["id"] not in seen:
            seen.add(item["id"])
            unique.append(item)

    return unique


# ------------------------------
# Basic Analysis
# ------------------------------
def analyze_data(data):
    print("\n BASIC ANALYSIS")

    total = len(data)
    print(f"Total products: {total}")

    # brand distribution
    brand_count = {}

    for item in data:
        brand = item["brand"]
        brand_count[brand] = brand_count.get(brand, 0) + 1

    # sort brands
    sorted_brands = sorted(
        brand_count.items(),
        key=lambda x: x[1],
        reverse=True
    )

    print("\n Top Brands:")
    for brand, count in sorted_brands[:5]:
        print(f"{brand}: {count}")

    # simple category insight
    dark_count = sum("dark" in item["category"].lower() for item in data)
    milk_count = sum("milk" in item["category"].lower() for item in data)

    print("\n Product Type Insight:")
    print(f"Dark chocolate items: {dark_count}")
    print(f"Milk chocolate items: {milk_count}")


# ------------------------------
# Main Pipeline
# ------------------------------
def main():
    input_file = "data/data_20260406_151119.json"
    output_file = "data/chocolates.csv"

    print(" Loading data...")
    raw_data = load_json(input_file)

    products = raw_data.get("products", [])
    print(f" Raw products: {len(products)}")

    print(" Cleaning data...")
    cleaned = clean_products(products)

    cleaned = remove_duplicates(cleaned)
    print(f" Final cleaned products: {len(cleaned)}")

    print(" Saving CSV...")
    save_csv(cleaned, output_file)

    analyze_data(cleaned)

    print("\n🚀 Pipeline completed successfully!")


# ------------------------------
# Entry Point
# ------------------------------
if __name__ == "__main__":
    main()