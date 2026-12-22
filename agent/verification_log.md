# Verification log

Every claim below is quoted from Reply 2 in `agent/run_1.md` and checked against the committed files. Final accountability for the shortlist stays with the analyst.

## Claims from the guided reply

| # | Claim (quoted from run_1.md) | Checked against (file: value) | Verdict |
|---|---|---|---|
| 1 | "the 6 districts that stay in the top ten across all four weight sets (1225 Jainagar, 1130 Jaigarh, 1150 Surnagar, 1146 Shivgarh, 1123 Devora, and 1148 Devganj)" | outputs/part_c_results.txt: stable_in_all_four_count = 6, stable_in_all_four_ids = 1123; 1130; 1146; 1148; 1150; 1225. Names from outputs/part_c_top10.csv | supported |
| 2 | Table row "1167 \| Ramwada \| Punjab \| 0.8868 \| borderline" (and the other nine rows) | outputs/part_c_top10.csv: all ten ids, names, states and scores match row by row (1225 1.9207 … 1167 0.8868). Stability labels: outputs/part_c_results.txt stable_in_all_four_ids = 1123; 1130; 1146; 1148; 1150; 1225, so the other four (1210, 1125, 1142, 1167) are borderline | supported |
| 3 | "District 1210 (Bhaur) drops to rank 22 under the digital weight set and district 1125 (Lakpally) drops to rank 12 under the digital weight set" | outputs/extra_stability_detail.csv: 1210 rank_digital = 22; 1125 rank_digital = 12 | supported |
| 4 | "The gap between rank 10 (0.8868) and rank 11 (0.7915) is 0.0953" | outputs/part_c_results.txt: rank_10_score = 0.8868, rank_11_score = 0.7915; 0.8868 − 0.7915 = 0.0953 | supported |
| 5 | "Alternative top-ten lists overlap with the base top ten by 9 under growth, 9 under literacy, and 7 under digital" | outputs/part_c_results.txt: overlap_with_base_growth = 9, overlap_with_base_literacy = 9, overlap_with_base_digital = 7 | supported |
| 6 | "received no weight because its correlation with internet use was 0.8077 (the only pair above 0.70" (abridged; the full sentence also lists pool means and three correlations, checked in row 9) | outputs/part_b_results.txt: corr_internet_income = 0.8077, pairs_above_0_70 = internet_users_pct & per_capita_income_inr, pairs_above_0_70_count = 1. The no-weight decision is recorded in docs/part_b_findings.md (b) | supported |
| 7 | "107 Tier-2 districts across 12 states" | outputs/part_a_results.txt: districts_Tier_2 = 107; outputs/part_b_results.txt: state_count_tier2 = 12 | supported |
| 8 | "remaining in the top ten under the four tested sets does not guarantee safety under every possible alternative weighting" | outputs/extra_results.txt: weightings_tested = 171, districts_in_top10_every_weighting = 1; outputs/extra_weight_sweep.csv: 1225 top10_count = 171, 1148 top10_count = 140 | supported (the assistant could not know this, but the caution holds) |
| 9 | "INR 85,338.1682 Tier-2 pool mean, alongside pool means of 11.3003% for growth, 75.5271% for literacy, and 27.3951% for internet" and "14 of 246 blank internet values were filled with 27.9530%" | outputs/part_a_results.txt: tier2_mean_income_inr = 85338.1682, tier2_mean_growth_pct = 11.3003, tier2_mean_literacy_pct = 75.5271, tier2_mean_internet_pct = 27.3951, blank_internet = 14, economy_rows = 246, mean_internet_observed = 27.9530 | supported |
| 10 | "12 duplicate rows were removed from 248 raw demographic rows, 10 economy-only rows were lost in the join, 2 districts were dropped (236 − 234 = 2)" | outputs/part_a_results.txt: raw_demographic_rows = 248, duplicate_rows = 12, economy_only_rows = 10, inner_merge_rows = 236, rows_after_dropping_zero_population = 234 | supported |

## Defects found across the two replies

1. **Baseline: no answer, and criteria from outside the data.** The baseline named no district at all. Its four "pillars" (demand and purchasing power, channel and logistics readiness, competitive headroom, execution and risk profile) are mostly built on measures that are not in our tables, such as logistics, competitors, credit norms and regulation. It also leaned on outside web sources (the labels "Anaxee Digital Runners" and "Somani Realtors"), which have nothing to do with this synthetic data. These are facts that are not in any grounding pack.
2. **Guided: the requested output format is followed only loosely.** The spec asked for "Three bullets" and a short one-line answer. Reply 2 gave the three points as long paragraphs, not bullets, and its one-line answer is a single 72-word sentence. Neither works for a leadership reader skimming the reply.
3. **Guided: "cause unknown" used where no causal question was asked.** The spec says to write "cause unknown" where the data cannot show a cause. Reply 2 attaches it to statements such as "whether any data cleaning step or criterion affects launch outcomes is cause unknown", which turns a rule about honesty into filler.
4. **Guided: a known risk is left out.** The reply lists "5 distinct states in the top ten" only under its sources. It never says that 7 of the ten are in Kerala (4) and Tamil Nadu (3), counted from outputs/part_c_top10.csv. A careful analyst would raise that concentration as a launch risk.

No guided claim contradicted the outputs. Every district id, name, state, score, rank, overlap, correlation, mean and count in Reply 2 was compared with the files in rows 1–10. The base weights (0.40, 0.30, 0.30) come from the brief and code/part_c.py, not from an output file.

## Baseline vs guided (three sentences)

The grounding pack turned a reply that named no districts and asked for our data into one that gave all ten districts, the six stable ones and each borderline district's drop-out rank, with every number traceable to a file in outputs/. It also carried over the analyst's caution: the guided reply refused to stretch "stable under four sets" into "safe under any weighting" and flagged that district-level income is missing. It did not fix the assistant's judgement: the reply stayed verbose, followed the requested format only loosely, and missed the state-concentration risk because the pack did not spell it out.
