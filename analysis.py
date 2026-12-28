
import pandas as pd
import sqlite3

# Load the cleaned dataset
orders_clean = pd.read_csv("orders_clean.csv")

# Filter delivered orders
delivered = orders_clean[
    orders_clean["status"] == "delivered"
].copy()

# Create SLA indicators
delivered["on_time"] = (
    delivered["delivery_minutes"] <= 10
).astype(int)

delivered["late"] = (
    delivered["delivery_minutes"] > 10
).astype(int)

# A2: SLA threshold comparison
total_delivered = len(delivered)
on_time_inclusive = delivered["on_time"].sum()

on_time_strict = (
    delivered["delivery_minutes"] < 10
).sum()

exactly_10 = (
    delivered["delivery_minutes"] == 10
).sum()

late_orders = delivered["late"].sum()

compliance_inclusive = (
    on_time_inclusive / total_delivered
) * 100

compliance_strict = (
    on_time_strict / total_delivered
) * 100

print("A2 - SLA COMPLIANCE ANALYSIS")
print("Total delivered orders:", total_delivered)
print("On-time orders (<= 10):", on_time_inclusive)
print("On-time orders (< 10):", on_time_strict)
print("Exactly 10-minute orders:", exactly_10)
print("Late orders:", late_orders)

print(f"Compliance (<= 10): {compliance_inclusive:.2f}%")
print(f"Compliance (< 10): {compliance_strict:.2f}%")

print(
    f"Difference: "
    f"{compliance_inclusive - compliance_strict:.2f} "
    "percentage points"
)

print("SLA target: 90%")
print(
    f"Shortfall against target: "
    f"{90 - compliance_inclusive:.2f} percentage points"
)

# Validate SLA calculations
assert on_time_inclusive + late_orders == total_delivered
assert on_time_strict + exactly_10 == on_time_inclusive

print("All SLA calculation checks passed.")

# A3: Overall SLA compliance using pandas
overall_pandas = pd.DataFrame({
    "delivered_orders": [len(delivered)],
    "on_time_orders": [delivered["on_time"].sum()],
    "late_orders": [delivered["late"].sum()],
    "sla_compliance_pct": [
        round(delivered["on_time"].mean() * 100, 2)
    ]
})

print("\nA3 - OVERALL SLA - PANDAS")
print(overall_pandas.to_string(index=False))

# A3: City-level SLA compliance using pandas
city_pandas = delivered.groupby("city").agg(
    delivered_orders=("order_id", "count"),
    on_time_orders=("on_time", "sum"),
    late_orders=("late", "sum"),
    sla_compliance_pct=("on_time", "mean")
).reset_index()

city_pandas["sla_compliance_pct"] = (
    city_pandas["sla_compliance_pct"] * 100
).round(2)

city_pandas = city_pandas.sort_values(
    "sla_compliance_pct"
).reset_index(drop=True)

print("\nA3 - CITY-LEVEL SLA - PANDAS")
print(city_pandas.to_string(index=False))

# Create SQLite database and load cleaned data
con = sqlite3.connect("qc.db")

orders_clean.to_sql(
    "orders_clean",
    con,
    if_exists="replace",
    index=False
)

# Execute SQL files
with open("sql/A3_overall.sql") as file:
    overall_sql = pd.read_sql_query(file.read(), con)

with open("sql/A3_city.sql") as file:
    city_sql = pd.read_sql_query(file.read(), con)

with open("sql/A3_weekly.sql") as file:
    weekly_sql = pd.read_sql_query(file.read(), con)

# Print SQL results
print("\nA3 - OVERALL SLA - SQL")
print(overall_sql.to_string(index=False))

print("\nA3 - CITY-LEVEL SLA - SQL")
print(city_sql.to_string(index=False))

print("\nA3 - WEEKLY SLA - SQL")
print(weekly_sql.to_string(index=False))

# Validate SQL and pandas agreement
pd.testing.assert_frame_equal(
    overall_sql.reset_index(drop=True),
    overall_pandas.reset_index(drop=True),
    check_dtype=False
)

pd.testing.assert_frame_equal(
    city_sql.sort_values("city").reset_index(drop=True),
    city_pandas.sort_values("city").reset_index(drop=True),
    check_dtype=False
)

print("\nOverall SLA: SQL and pandas results match.")
print("City-level SLA: SQL and pandas results match.")

# Calculate weekly decline using full precision
weekly_exact = (
    weekly_sql["on_time_orders"]
    / weekly_sql["delivered_orders"]
) * 100

week1 = weekly_exact[weekly_sql["week"] == 1].iloc[0]
week4 = weekly_exact[weekly_sql["week"] == 4].iloc[0]

print("\nWEEKLY DECLINE - FULL PRECISION")
print(f"Week 1: {week1:.4f}%")
print(f"Week 4: {week4:.4f}%")
print(f"Decline: {week1 - week4:.2f} percentage points")

# Close database connection
con.close()

# B3: Category analysis
delivered["hour"] = pd.to_datetime(
    delivered["order_ts"]
).dt.hour

delivered["daypart"] = pd.cut(
    delivered["hour"],
    bins=[6, 10, 14, 18, 21, 23],
    labels=["Morning", "Midday", "Afternoon",
            "Evening", "Night"]
)

assert delivered["daypart"].notna().all()

delivered["period"] = delivered["daypart"].apply(
    lambda x: "Evening" if x == "Evening"
    else "Other hours"
).astype(str)

def segment_metrics(data, columns):
    result = data.groupby(
        columns, observed=True
    ).agg(
        delivered_orders=("order_id", "count"),
        late_orders=("late", "sum")
    ).reset_index()

    result["sla_compliance_pct"] = 100 * (
        1 - result["late_orders"]
        / result["delivered_orders"]
    )

    return result

category_metrics = segment_metrics(
    delivered, ["category"]
).sort_values("sla_compliance_pct")

print("\nB3 - CATEGORY COMPLIANCE")
print(category_metrics.round(2).to_string(index=False))

# Identify the two weakest categories
weakest_categories = category_metrics.head(2)[
    "category"
].tolist()

weak_categories = delivered[
    delivered["category"].isin(weakest_categories)
]

category_split = segment_metrics(
    weak_categories,
    ["category", "city", "period"]
)

print("\nB3 - TWO WEAKEST CATEGORIES")
print(category_split.round(2).to_string(index=False))

assert category_metrics["delivered_orders"].sum() == len(delivered)
assert category_metrics["late_orders"].sum() == delivered["late"].sum()
assert len(category_split) == 8

print("\nB3 validation passed.")

# B4: Excess late deliveries

overall_late_rate = delivered["late"].mean()

def excess_late_analysis(columns):
    result = segment_metrics(delivered, columns)

    result["expected_late"] = (
        result["delivered_orders"] * overall_late_rate
    )

    result["excess_late"] = (
        result["late_orders"] - result["expected_late"]
    )

    return result.sort_values(
        "excess_late", ascending=False
    ).reset_index(drop=True)

daypart_excess = excess_late_analysis(["daypart"])

cluster_excess = excess_late_analysis(
    ["city", "cluster"]
)

category_excess = excess_late_analysis(
    ["city", "category"]
)

families = {
    "Daypart": daypart_excess,
    "Cluster": cluster_excess,
    "City x Category": category_excess
}

top_patterns = []

for family, result in families.items():

    print(f"\nB4 - {family.upper()}")
    print(result.round(2).to_string(index=False))

    # Validate each segment family
    assert result["delivered_orders"].sum() == len(delivered)
    assert result["late_orders"].sum() == delivered["late"].sum()
    assert abs(result["excess_late"].sum()) < 0.000001

    top = result.iloc[0].to_dict()
    top["family"] = family
    top_patterns.append(top)

top_three = pd.DataFrame(top_patterns).sort_values(
    "excess_late", ascending=False
).reset_index(drop=True)

top_three.insert(0, "rank", range(1, 4))

print("\nB4 - TOP THREE BOTTLENECK PATTERNS")
print(top_three.fillna("-").round(2).to_string(index=False))

print("\nB4 validation passed.")

# B5: Mean differences and 95% confidence intervals

import math

def compare_means(name, group_a, group_b):

    a = group_a["delivery_minutes"]
    b = group_b["delivery_minutes"]

    n1, n2 = len(a), len(b)

    mean1, mean2 = a.mean(), b.mean()
    s1, s2 = a.std(ddof=1), b.std(ddof=1)

    gap = mean1 - mean2

    se = math.sqrt(
        (s1 ** 2 / n1) + (s2 ** 2 / n2)
    )

    lower = gap - 1.96 * se
    upper = gap + 1.96 * se

    return {
        "comparison": name,
        "n1": n1,
        "n2": n2,
        "mean1": mean1,
        "mean2": mean2,
        "sd1": s1,
        "sd2": s2,
        "mean_gap": gap,
        "SE": se,
        "CI_lower": lower,
        "CI_upper": upper,
        "includes_zero": lower <= 0 <= upper
    }

evening = delivered["daypart"] == "Evening"

whitefield = (
    (delivered["city"] == "Bengaluru") &
    (delivered["cluster"] == "Whitefield")
)

mumbai = delivered["city"] == "Mumbai"

fruits = delivered["category"] == "Fruits & Vegetables"

ice_cream = delivered["category"] == "Ice Cream & Frozen"

grocery = delivered["category"] == "Grocery & Staples"

comparisons = [

    compare_means(
        "Evening vs other dayparts",
        delivered[evening],
        delivered[~evening]
    ),

    compare_means(
        "Whitefield vs all other clusters",
        delivered[whitefield],
        delivered[~whitefield]
    ),

    compare_means(
        "Mumbai Fruits vs Mumbai other categories",
        delivered[mumbai & fruits],
        delivered[mumbai & ~fruits]
    ),

    compare_means(
        "Ice Cream vs Grocery - all hours",
        delivered[ice_cream],
        delivered[grocery]
    ),

    compare_means(
        "Ice Cream vs Grocery - outside Evening",
        delivered[ice_cream & ~evening],
        delivered[grocery & ~evening]
    )
]

confidence_results = pd.DataFrame(comparisons)

print("\nB5 - STATISTICAL EVIDENCE")
print(
    confidence_results.round(3).to_string(index=False)
)

assert len(confidence_results) == 5
assert (confidence_results["SE"] > 0).all()

print("\nB5 validation passed.")

# E3 - X3: Weekly Evening analysis

delivered["week"] = (
    pd.to_datetime(delivered["order_ts"])
    .dt.strftime("%W").astype(int) - 43
)

print("\nE3 - WEEKLY EVENING ANALYSIS")

results = []

for week in range(1, 5):

    data = delivered[delivered["week"] == week]

    eve = data[data["daypart"] == "Evening"]
    other = data[data["daypart"] != "Evening"]

    results.append({
        "Week": week,
        "Total orders": len(data),
        "Evening orders": len(eve),
        "Evening share %": len(eve)/len(data)*100,
        "Evening SLA %": eve["on_time"].mean()*100,
        "Other hours SLA %": other["on_time"].mean()*100,
        "Overall SLA %": data["on_time"].mean()*100
    })

weekly_evening = pd.DataFrame(results)

print(weekly_evening.round(2).to_string(index=False))

assert weekly_evening["Total orders"].sum() == len(delivered)

print("\nE3 validation passed.")
