
import pandas as pd

# Load the raw datasets
raw = pd.read_csv("orders_raw.csv")
stores = pd.read_csv("dark_stores.csv")

# Step 1: Remove exact duplicate rows
raw_count = len(raw)

clean = raw.drop_duplicates().copy()

duplicates_removed = raw_count - len(clean)

# Step 2: Remove test records
before_test_removal = len(clean)

clean = clean[clean["customer_id"] != "test_01"].copy()

test_removed = before_test_removal - len(clean)

# Step 3: Standardize city names and add clusters
clean = clean.drop(columns=["city"])

clean = clean.merge(
    stores,
    on="store_id",
    how="left",
    validate="many_to_one"
)

# Step 4: Validate the cleaned dataset
assert clean["order_id"].is_unique
assert clean[["city", "cluster"]].notna().all().all()
assert clean["city"].nunique() == 2
assert clean["cluster"].nunique() == 8

assert clean.loc[
    clean["status"] == "delivered",
    "delivery_minutes"
].notna().all()

# Step 5: Save the cleaned dataset
clean.to_csv("orders_clean.csv", index=False)

# Step 6: Create the reconciliation table
reconciliation = pd.DataFrame({
    "Metric": [
        "Raw rows",
        "Duplicates removed",
        "Test records removed",
        "Clean rows",
        "Cancelled",
        "Delivered"
    ],
    "Count": [
        raw_count,
        duplicates_removed,
        test_removed,
        len(clean),
        (clean["status"] == "cancelled").sum(),
        (clean["status"] == "delivered").sum()
    ]
})

# Print the reconciliation table
print("DATA CLEANING RECONCILIATION")
print(reconciliation.to_string(index=False))
