# ==============================
# Chocolate Data Cleaner
# ==============================

import json


# ------------------------------
# Load JSON
# ------------------------------
def load_json(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


# ------------------------------
# Save JSON
# ------------------------------
def save_json(data, file_path):
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


# ------------------------------
# Main Cleaning Logic
# ------------------------------
def clean_products(products):
    cleaned = []

    for product in products:
        category = product.get("categories", "")

        # filter only chocolates
        if "chocolate" not in category.lower():
            continue

        item = {
            "id": product.get("id"),
            "name": product.get("product_name"),
            "brand": product.get("brands"),
            "category": category,
            "image_url": product.get("image_url"),
        }

        cleaned.append(item)

    return cleaned


# ------------------------------
# Run Pipeline
# ------------------------------
def main():
    input_file = "data/data_20260406_151119.json"   
    output_file = "data/clean_chocolates.json"

    print("Loading data...")
    data = load_json(input_file)

    products = data.get("products", [])
    print("Total products:", len(products))

    print("Cleaning data...")
    cleaned = clean_products(products)

    print("Chocolate products:", len(cleaned))

    save_json(cleaned, output_file)
    print("Saved cleaned data!")


# ------------------------------
# Entry
# ------------------------------
if __name__ == "__main__":
    main()