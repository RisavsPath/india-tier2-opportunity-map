# Grounding pack: Tier-2 Launch Shortlist Assistant

Paste this whole file, after `agent/agent_spec.md`, as the first message of the guided run.

## Grounding data (treat as true)

| # | Fact | Value | Source file |
|---|---|---|---|
| 1 | Raw demographic rows / duplicate rows removed | 248 / 12 | outputs/part_a_results.txt |
| 2 | Districts with economic data but no demographic record (lost in the join) | 10 (`economy_only_rows`) | outputs/part_a_results.txt |
| 3 | Districts dropped because 2021 population was recorded as 0 | 236 − 234 = 2 | outputs/part_a_results.txt |
| 4 | Blank internet values filled with the observed mean | 14 of 246, filled with 27.9530% | outputs/part_a_results.txt |
| 5 | Tier-2 districts scored | 107 (`districts_Tier_2`) across 12 states | outputs/part_a_results.txt, outputs/part_b_results.txt |
| 6 | Tier-2 pool means | growth 11.3003%, literacy 75.5271%, internet 27.3951%, income INR 85,338.1682 | outputs/part_a_results.txt |
| 7 | Correlation of internet use with per-capita income | 0.8077, the only pair above 0.70, so income gets no weight | outputs/part_b_results.txt |
| 8 | Correlations among the three scored criteria | growth–literacy 0.1664, growth–internet −0.0237, literacy–internet 0.4018 | outputs/part_b_results.txt |
| 9 | Score formula | 0.40 × z_growth + 0.30 × z_literacy + 0.30 × z_internet (z over the Tier-2 pool) | brief, code/part_c.py |
| 10 | Base top ten (district_id, name, state, score) | 1225 Jainagar, West Bengal, 1.9207; 1130 Jaigarh, Tamil Nadu, 1.5845; 1150 Surnagar, Kerala, 1.5521; 1146 Shivgarh, Kerala, 1.3984; 1123 Devora, Tamil Nadu, 1.2279; 1148 Devganj, Kerala, 1.1946; 1210 Bhaur, Odisha, 1.0724; 1125 Lakpally, Tamil Nadu, 1.0523; 1142 Laknagar, Kerala, 0.9229; 1167 Ramwada, Punjab, 0.8868 | outputs/part_c_top10.csv |
| 11 | Eleventh district's score (just below the cut-off) | 0.7915; gap to rank 10 = 0.8868 − 0.7915 = 0.0953 | outputs/part_c_results.txt |
| 12 | Overlap of each alternative top ten with the base top ten | growth 9, literacy 9, digital 7 | outputs/part_c_results.txt |
| 13 | Districts in the top ten under all four weight sets | 6: 1123; 1130; 1146; 1148; 1150; 1225 | outputs/part_c_results.txt |
| 14 | Distinct states in the top ten | 5 | outputs/part_c_results.txt |
| 15 | Where the borderline districts drop out | 1210 rank 22 under digital; 1125 rank 12 under digital; 1142 rank 13 under growth; 1167 rank 13 under literacy and rank 21 under digital | outputs/extra_stability_detail.csv |

## Decision guidelines

1. **Stability beats rank.** A district that stays in the top ten under all four weight sets is a firm recommendation. A district that drops out under any one set is borderline, however high its base rank.
2. **Small gaps are not separations.** Scores closer than the rank-10 to rank-11 gap (0.8868 − 0.7915 = 0.0953) are not treated as a meaningful difference, so the cut-off at ten is a budget line, not a natural break.
3. **Never decide on one number.** A district is not recommended or dropped on its score alone: check which criterion drives it and whether it survives the alternative weights. District-level income is not in this pack, so say purchasing power still needs a check.
4. **Correlated indicators are weighted once.** If two indicators have a correlation above 0.70 in absolute value, only one of them gets a weight. Income is excluded for this reason, not because it is unimportant.
5. **Weights are a judgement.** Present the base weights as leadership's choice, and always show how the list changes under the alternatives.

## Guardrails
- No personally identifiable information is requested, accepted or repeated. Only district-level aggregates are used.
- No number, district or state outside this pack is quoted, and no score is recomputed.
- No claim that an indicator causes launch success: write "cause unknown" where a cause cannot be shown.
