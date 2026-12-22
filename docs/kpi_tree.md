# KPI tree: launch attractiveness of the shortlist

All values come from files in `outputs/`. The shortlist means are written by `code/part_c.py` into `outputs/extra_shortlist_means.txt`, and they are the means of the ten rows of `outputs/part_c_top10.csv`.

## North Star

| Metric | Formula / column | Value | Owner |
|---|---|---|---|
| **Launch attractiveness of the shortlist** | mean of `score` over the ten rows of `outputs/part_c_top10.csv` | **1.2813** (`shortlist_mean_score`) | Head of Expansion Strategy |

## Influencing metrics

| Metric | Formula / column | Value | How it moves the North Star | Owner |
|---|---|---|---|---|
| Shortlist mean growth z-score | mean of `z_growth` in `part_c_top10.csv`; `z_growth = (growth_pct − pool mean) / pool std` | 1.5227 (`shortlist_mean_z_growth`) | Carries weight 0.40, so each +0.1 in this mean adds +0.04 to the North Star. | Market Research Analyst (demographics) |
| Shortlist mean literacy z-score | mean of `z_literacy` in `part_c_top10.csv` | 1.2624 (`shortlist_mean_z_literacy`) | Carries weight 0.30, so each +0.1 adds +0.03. | Market Research Analyst (demographics) |
| Shortlist mean internet z-score | mean of `z_internet` in `part_c_top10.csv` | 0.9782 (`shortlist_mean_z_internet`) | Carries weight 0.30, so each +0.1 adds +0.03. | Digital Channels Analyst |

**Check that the tree adds up:** 0.40 × 1.5227 + 0.30 × 1.2624 + 0.30 × 0.9782 = 0.6091 + 0.3787 + 0.2935 = 1.2813, which matches `shortlist_mean_score`.

**Why raising the pool means would not raise the North Star:** a z-score is centred on the Tier-2 pool mean, so if every district's growth, literacy or internet use rose (lifting `tier2_mean_growth_pct` = 11.3003, `tier2_mean_literacy_pct` = 75.5271, `tier2_mean_internet_pct` = 27.3951), the zero point would move with them. Only a district's position relative to the pool changes its score.

## Guardrails

| Guardrail | Formula / value | How pushing the North Star could damage it | Owner |
|---|---|---|---|
| Tier-2 purchasing power | `tier2_mean_income_inr` = INR 85,338.1682 (`part_a_results.txt`) | Income has no weight, so chasing a higher score could fill the list with districts whose income sits below this pool mean, and the launch would then reach shoppers who cannot afford the brand. | Pricing & Revenue Manager |
| Share of imputed internet values | `blank_internet / economy_rows` = 14 / 246 = 0.0569 (5.69%) | 14 districts carry the observed mean 27.9530 instead of a measured value. A team pushing the score could be tempted to accept more blanks (fill instead of chase the source) because filling is fast, and that raises this share and lowers trust in the internet criterion. | Data Engineering Lead |
| Districts lost to the join and to the zero-population rule | `economy_only_rows` = 10; step-7 drops = `inner_merge_rows − rows_after_dropping_zero_population` = 236 − 234 = 2 | Pressure to report a higher score could lead to tighter exclusion rules that remove weak or messy districts. That raises this count and makes the shortlist look better only because fewer districts were compared. | Data Engineering Lead |
| Shortlist state spread | `top10_states_distinct` = 5 (`part_c_results.txt`) | Maximising the score can pile the list into a few states, which raises regional supply and marketing risk. | Supply Chain Planning Manager |

## What kind of tree this is

The tree is **descriptive**: it shows how the current shortlist's score is built from data that already exists. Part C adds the **prescriptive** step: it ranks the districts, tests the ranking under three other weight sets, and recommends which districts to launch in.
