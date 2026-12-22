"""Additional analysis beyond the brief. Run after part_c.py: python3 code/extras.py
Writes only outputs/extra_*.csv / .txt; never touches the graded files."""
import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")

import pandas as pd

from helpers import fmt, load_csv
from part_a import tier2_pool
from part_c import add_z, ranked, BASE

STEP = 0.05  # weight grid step


def weight_grid(step=STEP):
    """Every (w_growth, w_literacy, w_internet) on a step grid with each weight >= step and summing to 1."""
    n = round(1 / step)
    assert abs(n * step - 1) < 1e-9, "step must divide 1"
    return [(g * step, l * step, (n - g - l) * step)
            for g in range(1, n) for l in range(1, n - g)]


def weight_sweep(df):
    """Share of all grid weightings in which each district makes the top ten."""
    grid = weight_grid()
    hits = {}
    for w in grid:
        for d in ranked(df, w).head(10)["district_id"]:
            hits[d] = hits.get(d, 0) + 1
    names = df.set_index("district_id")[["state", "district"]]
    out = pd.DataFrame({"top10_count": pd.Series(hits)})
    out["top10_share_pct"] = out["top10_count"] / len(grid) * 100
    out = names.join(out, how="inner").sort_values(by=["top10_count"], ascending=False)
    return out, len(grid)


def income_check(df, top10_ids):
    """Each shortlisted district's income against the Tier-2 pool mean (income has no weight in the score)."""
    pool_mean = df["per_capita_income_inr"].mean()
    t = df[df["district_id"].isin(top10_ids)].set_index("district_id")
    out = t[["state", "district", "per_capita_income_inr"]].copy()
    out["pool_mean_income_inr"] = pool_mean
    out["income_vs_pool_pct"] = (out["per_capita_income_inr"] / pool_mean - 1) * 100
    out["below_pool_mean"] = (out["per_capita_income_inr"] < pool_mean).map({True: "yes", False: "no"})
    return out.loc[list(top10_ids)]


def measured_only(pool):
    """Re-run the base score on districts whose internet value was measured, not mean-filled."""
    econ = load_csv("data/digital_economy_raw.csv")
    filled = set(econ.loc[econ["internet_users_pct"].isna(), "district_id"])
    kept = pool[~pool["district_id"].isin(filled)]
    return ranked(add_z(kept), BASE).head(10), len(pool) - len(kept)


if __name__ == "__main__":
    pool = tier2_pool()
    df = add_z(pool)
    base_top = ranked(df, BASE).head(10)
    base_ids = list(base_top["district_id"])

    sweep, n = weight_sweep(df)
    sweep.to_csv("outputs/extra_weight_sweep.csv", index_label="district_id", float_format="%.4f")

    inc = income_check(pool, base_ids)
    inc.to_csv("outputs/extra_income_check.csv", index_label="district_id", float_format="%.4f")

    alt_top, dropped = measured_only(pool)
    alt_ids = set(alt_top["district_id"])
    alt_top[["district_id", "state", "district", "score"]].to_csv(
        "outputs/extra_measured_only_top10.csv", index=False, float_format="%.4f")

    r = {"weight_grid_step": STEP,
         "weightings_tested": n,
         "districts_ever_in_top10": len(sweep),
         "districts_in_top10_every_weighting": int((sweep["top10_count"] == n).sum()),
         "shortlist_below_pool_mean_income": int((inc["below_pool_mean"] == "yes").sum()),
         "tier2_districts_with_filled_internet": int(dropped),
         "measured_only_overlap_with_base": len(alt_ids & set(base_ids)),
         "measured_only_new_ids": "; ".join(str(i) for i in sorted(alt_ids - set(base_ids))) or "none",
         "base_ids_lost_when_measured_only": "; ".join(str(i) for i in sorted(set(base_ids) - alt_ids)) or "none"}
    with open("outputs/extra_results.txt", "w", newline="\n") as f:
        for k, v in r.items():
            f.write(f"{k} = {fmt(v)}\n")
    print(open("outputs/extra_results.txt").read())
    print(sweep.head(15).to_string())
    print(inc.to_string())
