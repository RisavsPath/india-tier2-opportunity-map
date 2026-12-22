import sys
sys.path.insert(0, ".")

import pandas as pd

from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

SYNONYMS = {"m.p.": "Madhya Pradesh", "u.p.": "Uttar Pradesh",
            "tamilnadu": "Tamil Nadu", "w. bengal": "West Bengal"}


def clean_state(value):
    key = value.strip().lower()
    return SYNONYMS.get(key, key.title())


def build():
    """Run the pinned cleaning rules in order. Returns (joined clean table, Tier-2 pool, results dict)."""
    r = {}
    demo_raw = load_csv("data/demographics_raw.csv")
    econ = load_csv("data/digital_economy_raw.csv")

    # 1. duplicates
    demo = drop_exact_duplicates(demo_raw)
    r["raw_demographic_rows"] = len(demo_raw)
    r["duplicate_rows"] = len(demo_raw) - len(demo)
    r["demographic_rows_after_dedupe"] = len(demo)

    # 2. count defects (after dedupe, before any replacement)
    r["distinct_state_spellings_before"] = count_distinct(demo["state"])
    r["impossible_literacy"] = int((demo["literacy_pct"] > 100).sum())
    r["zero_population_2021"] = int((demo["population_2021"] == 0).sum())

    # 3. standardise state
    demo = demo.copy()
    demo["state"] = demo["state"].map(clean_state)
    r["distinct_state_after"] = count_distinct(demo["state"])
    assert r["distinct_state_after"] == 12

    # 4. impossible literacy -> median of valid values (computed before replacing)
    median_lit = demo.loc[demo["literacy_pct"] <= 100, "literacy_pct"].median()
    r["median_valid_literacy"] = float(median_lit)
    demo.loc[demo["literacy_pct"] > 100, "literacy_pct"] = median_lit

    # 5. blank digital indicators -> mean of the table as read (computed before filling)
    r["blank_internet"] = int(econ["internet_users_pct"].isna().sum())
    r["blank_smartphone"] = int(econ["smartphone_users_pct"].isna().sum())
    mean_int = econ["internet_users_pct"].mean()
    mean_smart = econ["smartphone_users_pct"].mean()
    r["mean_internet_observed"] = float(mean_int)
    r["mean_smartphone_observed"] = float(mean_smart)
    econ = econ.copy()
    econ["internet_users_pct"] = econ["internet_users_pct"].fillna(mean_int)
    econ["smartphone_users_pct"] = econ["smartphone_users_pct"].fillna(mean_smart)

    # 6. join
    df = pd.merge(demo, econ, on="district_id", how="inner")
    r["economy_rows"] = len(econ)
    r["inner_merge_rows"] = len(df)
    r["economy_only_rows"] = len(econ) - len(df)

    # 7. zero population
    df = df[df["population_2021"] > 0].copy()
    r["rows_after_dropping_zero_population"] = len(df)

    # 8. growth
    df["growth_pct"] = (df["population_2021"] - df["population_2011"]) / df["population_2011"] * 100

    for tier in ["Tier-1", "Tier-2", "Tier-3"]:
        r["districts_" + tier.replace("-", "_")] = int((df["city_tier"] == tier).sum())

    # 9. Tier-2 pool
    pool = df[df["city_tier"] == "Tier-2"].copy()
    r["tier2_mean_growth_pct"] = float(pool["growth_pct"].mean())
    r["tier2_mean_literacy_pct"] = float(pool["literacy_pct"].mean())
    r["tier2_mean_internet_pct"] = float(pool["internet_users_pct"].mean())
    r["tier2_mean_income_inr"] = float(pool["per_capita_income_inr"].mean())
    return df, pool, r


def tier2_pool():
    return build()[1]


KEYS = ["raw_demographic_rows", "duplicate_rows", "demographic_rows_after_dedupe",
        "distinct_state_spellings_before", "distinct_state_after", "impossible_literacy",
        "zero_population_2021", "median_valid_literacy", "blank_internet", "blank_smartphone",
        "mean_internet_observed", "mean_smartphone_observed", "economy_rows", "inner_merge_rows",
        "economy_only_rows", "rows_after_dropping_zero_population", "districts_Tier_1",
        "districts_Tier_2", "districts_Tier_3", "tier2_mean_growth_pct", "tier2_mean_literacy_pct",
        "tier2_mean_internet_pct", "tier2_mean_income_inr"]


def write_results(path, keys, r):
    with open(path, "w", newline="\n") as f:
        for k in keys:
            f.write(f"{k} = {fmt(r[k])}\n")


if __name__ == "__main__":
    import os
    os.makedirs("outputs", exist_ok=True)
    demo_raw = load_csv("data/demographics_raw.csv")
    econ_raw = load_csv("data/digital_economy_raw.csv")
    fp = [f"demographics_raw.csv rows = {len(demo_raw)}",
          f"digital_economy_raw.csv rows = {len(econ_raw)}",
          f"sum of population_2011 = {int(demo_raw['population_2011'].sum())}",
          f"sum of per_capita_income_inr = {int(econ_raw['per_capita_income_inr'].sum())}"]
    with open("outputs/fingerprint.txt", "w", newline="\n") as f:
        f.write("\n".join(fp) + "\n")
    print("\n".join(fp))
    _, _, results = build()
    write_results("outputs/part_a_results.txt", KEYS, results)
    print(open("outputs/part_a_results.txt").read())
