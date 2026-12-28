import pandas as pd

RAW_FILE = "orders_raw.csv"

def clean(raw, stores):
    df = raw.drop_duplicates()
    df = df[df["customer_id"] != "test_01"]
    df = df.drop(columns=["city"])
    df = df.merge(stores, on="store_id",
                  how="left", validate="many_to_one")
    return df

def check(raw, clean):
    print("Raw rows:", len(raw))
    print("Duplicates removed:", raw.duplicated().sum())
    print("Test records removed:",
          len(raw.drop_duplicates().query("customer_id == 'test_01'")))
    print("Clean rows:", len(clean))
    print("Cancelled:", (clean["status"] == "cancelled").sum())
    print("Delivered:", (clean["status"] == "delivered").sum())

    assert clean["order_id"].is_unique
    assert clean[["city", "cluster"]].notna().all().all()

def summarize(clean):
    delivered = clean[clean["status"] == "delivered"].copy()
    delivered["on_time"] = delivered["delivery_minutes"] <= 10

    print("\nOverall SLA:",
          round(delivered["on_time"].mean()*100, 2))

    print("\nCity SLA:")
    print((delivered.groupby("city")["on_time"]
           .mean()*100).round(2))

    clusters = delivered.groupby(["city", "cluster"])["on_time"].mean()*100

    print("\nWorst cluster:")
    print(clusters.sort_values().head(1).round(2))

raw = pd.read_csv(RAW_FILE)
stores = pd.read_csv("dark_stores.csv")

cleaned = clean(raw, stores)

check(raw, cleaned)
cleaned.to_csv("orders_clean.csv", index=False)
summarize(cleaned)
