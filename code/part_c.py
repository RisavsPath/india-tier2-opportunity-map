import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")

import pandas as pd

from helpers import count_distinct, fmt
from part_a import tier2_pool, write_results

CRITERIA = {"z_growth": "growth_pct", "z_literacy": "literacy_pct", "z_internet": "internet_users_pct"}
BASE = (0.40, 0.30, 0.30)
ALTERNATIVES = {"growth": (0.60, 0.20, 0.20), "literacy": (0.20, 0.50, 0.30), "digital": (0.25, 0.25, 0.50)}
COLUMNS = ["district_id", "state", "district", "z_growth", "z_literacy", "z_internet", "score"]


def add_z(pool):
    df = pool.copy()
    for z, col in CRITERIA.items():
        df[z] = (df[col] - df[col].mean()) / df[col].std()
    return df


def score(df, weights):
    wg, wl, wi = weights
    return wg * df["z_growth"] + wl * df["z_literacy"] + wi * df["z_internet"]


def ranked(df, weights):
    out = df.copy()
    out["score"] = score(out, weights)
    return out.sort_values(by="score", ascending=False)


def analyse(pool):
    df = add_z(pool)
    base = ranked(df, BASE)
    top10 = base.head(10)[COLUMNS]
    base_ids = set(top10["district_id"])
    r = {}
    for n in (1, 2, 3, 10):
        r[f"rank_{n}_district_id"] = int(base["district_id"].iloc[n - 1])
        r[f"rank_{n}_score"] = float(base["score"].iloc[n - 1])
    r["rank_11_score"] = float(base["score"].iloc[10])
    stable = set(base_ids)
    for name, w in ALTERNATIVES.items():
        alt_ids = set(ranked(df, w).head(10)["district_id"])
        r[f"overlap_with_base_{name}"] = len(base_ids & alt_ids)
        stable &= alt_ids
    r["stable_in_all_four_count"] = len(stable)
    r["stable_in_all_four_ids"] = "; ".join(str(i) for i in sorted(stable)) if stable else "none"
    r["top10_states_distinct"] = count_distinct(top10["state"])
    return top10, r, df


def extras(df, top10):
    """Extra outputs (not in the brief's key lists): shortlist means for the KPI tree and,
    for every district in any top ten, its rank under each weight set."""
    means = {"shortlist_mean_score": top10["score"].mean()}
    for z in CRITERIA:
        means["shortlist_mean_" + z] = top10[z].mean()
    sets = {"base": BASE, **ALTERNATIVES}
    ranks = {}
    for name, w in sets.items():
        order = ranked(df, w)["district_id"].tolist()
        ranks["rank_" + name] = {d: order.index(d) + 1 for d in order}
    detail = pd.DataFrame(ranks)
    detail = detail[(detail <= 10).any(axis=1)].copy()
    detail["top10_in_sets"] = (detail <= 10).sum(axis=1)
    names = df.set_index("district_id")[["state", "district"]]
    detail = names.join(detail, how="inner").sort_values(by=["rank_base"])
    return means, detail


KEYS = ["rank_1_district_id", "rank_1_score", "rank_2_district_id", "rank_2_score",
        "rank_3_district_id", "rank_3_score", "rank_10_district_id", "rank_10_score", "rank_11_score",
        "overlap_with_base_growth", "overlap_with_base_literacy", "overlap_with_base_digital",
        "stable_in_all_four_count", "stable_in_all_four_ids", "top10_states_distinct"]

if __name__ == "__main__":
    top10, r, df = analyse(tier2_pool())
    top10.to_csv("outputs/part_c_top10.csv", index=False, float_format="%.4f")
    write_results("outputs/part_c_results.txt", KEYS, r)
    print(open("outputs/part_c_results.txt").read())
    print(open("outputs/part_c_top10.csv").read())
    means, detail = extras(df, top10)
    with open("outputs/extra_shortlist_means.txt", "w", newline="\n") as f:
        for k, v in means.items():
            f.write(f"{k} = {fmt(float(v))}\n")
    detail.to_csv("outputs/extra_stability_detail.csv", index_label="district_id")
    print(open("outputs/extra_shortlist_means.txt").read())
    print(open("outputs/extra_stability_detail.csv").read())
