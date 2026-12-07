import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ==========================
# Configuration
# ==========================

sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (12, 7)

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data/processed/airbnb_cleaned.csv"
OUTPUT_DIR = BASE_DIR / "dashboard/assets"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# ==========================
# Load data
# ==========================

print("Loading cleaned dataset...")

df = pd.read_csv(INPUT_FILE)

print(f"Dataset shape: {df.shape}")

# ==========================
# 01 Top neighbourhoods by price
# ==========================

top_neighbourhoods = (
    df.groupby("neighbourhood")["price"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure()
sns.barplot(
    x=top_neighbourhoods.values,
    y=top_neighbourhoods.index,
    palette="viridis"
)

plt.title("Top 10 Most Expensive Neighbourhoods")
plt.xlabel("Average Price ($)")
plt.ylabel("Neighbourhood")

plt.tight_layout()
plt.savefig(
    OUTPUT_DIR / "01_top_neighbourhoods_price.png",
    dpi=300
)
plt.close()

# ==========================
# 02 Room type distribution
# ==========================

room_counts = (
    df["room type"]
    .value_counts()
    .sort_values(ascending=True)
)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=room_counts.values,
    y=room_counts.index,
    hue=room_counts.index,
    palette="Blues_r",
    legend=False
)

plt.title("Room Type Distribution")
plt.xlabel("Number of Listings")
plt.ylabel("Room Type")

for i, value in enumerate(room_counts.values):
    plt.text(
        value + 300,
        i,
        f"{value:,}",
        va="center",
        fontweight="bold"
    )

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "02_room_type_distribution.png",
    dpi=300
)

plt.close()

# ==========================
# 03 Price by room type
# ==========================

price_room = (
    df.groupby("room type")["price"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure()

ax = sns.barplot(
    x=price_room.index,
    y=price_room.values,
    hue=price_room.index,
    palette="magma",
    legend=False
)

plt.title("Average Price by Room Type")
plt.xlabel("Room Type")
plt.ylabel("Average Price ($)")

for i, value in enumerate(price_room.values):
    plt.text(
        i,
        value + 5,
        f"${value:.0f}",
        ha="center",
        fontweight="bold"
    )

plt.xticks(rotation=20)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "03_price_by_room_type.png",
    dpi=300
)

plt.close()

# ==========================
# 04 Top hosts
# ==========================

top_hosts = (
    df.groupby("host name")[
        "calculated host listings count"
    ]
    .max()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure()

sns.barplot(
    x=top_hosts.values,
    y=top_hosts.index,
    hue=top_hosts.index,
    palette="crest",
    legend=False
)

plt.title("Top 10 Hosts by Number of Listings")
plt.xlabel("Listings Count")
plt.ylabel("Host")

for i, value in enumerate(top_hosts.values):
    plt.text(
        value + 2,
        i,
        f"{int(value)}",
        va="center",
        fontweight="bold"
    )

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "04_top_hosts_listings.png",
    dpi=300
)

plt.close()

# ==========================
# 05 Price distribution
# ==========================

plt.figure()

sns.histplot(
    df["price"],
    bins=30,
    kde=True,
    color="steelblue"
)

plt.title("Price Distribution")
plt.xlabel("Price ($)")
plt.ylabel("Frequency")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "05_price_distribution.png",
    dpi=300
)

plt.close()

# ==========================
# 06 Availability distribution
# ==========================

availability_df = df[
    (df["availability 365"] >= 0)
    & (df["availability 365"] <= 365)
]

plt.figure()

sns.histplot(
    availability_df["availability 365"],
    bins=30,
    kde=True,
    color="orange"
)

plt.title("Availability Distribution")
plt.xlabel("Days Available")
plt.ylabel("Frequency")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "06_availability_distribution.png",
    dpi=300
)

plt.close()

# ==========================
# 07 Most reviewed neighbourhoods
# ==========================

top_reviews = (
    df.groupby("neighbourhood")[
        "number of reviews"
    ]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure()

sns.barplot(
    x=top_reviews.values,
    y=top_reviews.index,
    hue=top_reviews.index,
    palette="rocket",
    legend=False
)

plt.title("Most Reviewed Neighbourhoods")
plt.xlabel("Total Reviews")
plt.ylabel("Neighbourhood")

for i, value in enumerate(top_reviews.values):
    plt.text(
        value + 2000,
        i,
        f"{int(value):,}",
        va="center",
        fontweight="bold"
    )

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "07_reviews_by_neighbourhood.png",
    dpi=300
)

plt.close()

# ==========================
# 08 Correlation heatmap
# ==========================

corr_cols = [
    "price",
    "service fee",
    "minimum nights",
    "number of reviews",
    "reviews per month",
    "review rate number",
    "calculated host listings count",
    "availability 365"
]

corr = df[corr_cols].corr()

plt.figure(figsize=(10, 8))

sns.heatmap(
    corr,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Correlation Heatmap")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "08_correlation_heatmap.png",
    dpi=300
)

plt.close()

print("\n✅ All visualizations generated successfully!")
print(f"Saved to: {OUTPUT_DIR}")