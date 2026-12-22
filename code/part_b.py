import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")

import pandas as pd

from part_a import tier2_pool, write_results

INDICATORS = ["growth_pct", "literacy_pct", "internet_users_pct", "per_capita_income_inr"]


def state_table(pool):
    g = pool.groupby("state")
    t = pd.DataFrame({"districts": g["district_id"].count(),
                      "mean_growth_pct": g["growth_pct"].mean(),
                      "mean_literacy_pct": g["literacy_pct"].mean(),
                      "mean_internet_pct": g["internet_users_pct"].mean()})
    return t.sort_values(by="mean_growth_pct", ascending=False)


def analyse(pool):
    r = {}
    t = state_table(pool)
    r["state_count_tier2"] = len(t)
    for label, col in [("growth", "mean_growth_pct"), ("literacy", "mean_literacy_pct"),
                       ("internet", "mean_internet_pct")]:
        top = t.sort_values(by=col, ascending=False)
        r[f"top_state_by_{label}"] = top.index[0]
        r[f"top_state_{label}_pct"] = float(top[col].iloc[0])

    corr = pool[INDICATORS].corr()
    r["corr_growth_literacy"] = float(corr.loc["growth_pct", "literacy_pct"])
    r["corr_growth_internet"] = float(corr.loc["growth_pct", "internet_users_pct"])
    r["corr_literacy_internet"] = float(corr.loc["literacy_pct", "internet_users_pct"])
    r["corr_internet_income"] = float(corr.loc["internet_users_pct", "per_capita_income_inr"])
    r["corr_literacy_income"] = float(corr.loc["literacy_pct", "per_capita_income_inr"])

    pairs = [f"{a} & {b}" for i, a in enumerate(INDICATORS) for b in INDICATORS[i + 1:]
             if abs(corr.loc[a, b]) > 0.70]
    r["pairs_above_0_70"] = "; ".join(pairs) if pairs else "none"
    r["pairs_above_0_70_count"] = len(pairs)
    return t, corr, r


KEYS = ["state_count_tier2", "top_state_by_growth", "top_state_growth_pct", "top_state_by_literacy",
        "top_state_literacy_pct", "top_state_by_internet", "top_state_internet_pct",
        "corr_growth_literacy", "corr_growth_internet", "corr_literacy_internet",
        "corr_internet_income", "corr_literacy_income", "pairs_above_0_70", "pairs_above_0_70_count"]

if __name__ == "__main__":
    t, corr, r = analyse(tier2_pool())
    t.to_csv("outputs/part_b_state_table.csv", index_label="state", float_format="%.4f")
    corr.to_csv("outputs/part_b_correlation.csv", index_label="indicator", float_format="%.4f")
    write_results("outputs/part_b_results.txt", KEYS, r)
    print(open("outputs/part_b_results.txt").read())
