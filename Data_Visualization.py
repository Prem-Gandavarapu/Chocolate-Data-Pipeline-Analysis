import os
import pandas as pd
import matplotlib.pyplot as plt



def create_visualizations(data):
    print("\n Creating visualizations...")

    # convert to DataFrame
    df = pd.DataFrame(data)

    # create output folder
    os.makedirs("output", exist_ok=True)

    # --------------------------
    # 1. Top Brands Bar Chart
    # --------------------------
    brand_counts = df["brand"].value_counts().head(10)

    plt.figure()
    brand_counts.plot(kind="bar")
    plt.title("Top Chocolate Brands")
    plt.xlabel("Brand")
    plt.ylabel("Count")
    plt.xticks(rotation=45)

    plt.savefig("output/top_brands.png", bbox_inches="tight")
    plt.close()

    print(" Saved: output/top_brands.png")

    # --------------------------
    # 2. Type Distribution
    # --------------------------
    df["type"] = df["category"].str.lower().apply(
        lambda x: "dark" if "dark" in x else
                  "milk" if "milk" in x else
                  "nuts" if "almond" in x else
                  "other"
    )

    type_counts = df["type"].value_counts()

    plt.figure()
    type_counts.plot(kind="bar")
    plt.title("Chocolate Type Distribution")
    plt.xlabel("Type")
    plt.ylabel("Count")

    plt.savefig("output/type_distribution.png", bbox_inches="tight")
    plt.close()

    print(" Saved: output/type_distribution.png")



def main():
    input_file = "data/chocolates.csv"

    print(" Loading CSV data...")
    df = pd.read_csv(input_file)

    print(f" Total rows: {len(df)}")

    # convert dataframe → list of dict (so it works with your function)
    data = df.to_dict(orient="records")

    # 🔥 Visualization
    create_visualizations(data)

    print("\n Done!")


if __name__ == "__main__":
    main()