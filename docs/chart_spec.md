# Chart specification

## Shortlisted district scores

**Question.** Which shortlisted districts have the highest launch scores, and how far apart are their scores?

**Chart and rule.** Use a descending horizontal bar chart for comparison. Bar length on a shared linear scale makes score differences easy to compare.

**Axes.** The horizontal axis shows the weighted launch score in unitless standardised score units. The vertical axis shows district names with state and district ID for identification. The z-scores in the table support tooltips.

**Baseline and lie factor.** Bars start at zero, the reference score for a district at the pool mean on all scoring criteria. With bar lengths proportional to scores, the lie factor is 1.

**Colour.** Use a single colour-blind-friendly blue for all bars and a dark outline for selection. Avoid rainbow palettes.

**Values from `outputs/part_c_top10.csv`**

| district_id | state | district | z_growth | z_literacy | z_internet | score |
| --- | --- | --- | --- | --- | --- | --- |
| 1225 | West Bengal | Jainagar | 2.3349 | 2.1200 | 1.1693 | 1.9207 |
| 1130 | Tamil Nadu | Jaigarh | 2.4970 | 1.3896 | 0.5629 | 1.5845 |
| 1150 | Kerala | Surnagar | 1.4684 | 1.1326 | 2.0833 | 1.5521 |
| 1146 | Kerala | Shivgarh | 0.2341 | 1.6331 | 2.7161 | 1.3984 |
| 1123 | Tamil Nadu | Devora | 1.4711 | 0.6456 | 1.4857 | 1.2279 |
| 1148 | Kerala | Devganj | 1.4948 | 1.2678 | 0.7211 | 1.1946 |
| 1210 | Odisha | Bhaur | 2.1119 | 1.6195 | -0.8608 | 1.0724 |
| 1125 | Tamil Nadu | Lakpally | 1.7750 | 1.0920 | 0.0490 | 1.0523 |
| 1142 | Kerala | Laknagar | 0.2970 | 0.4562 | 2.2239 | 0.9229 |
| 1167 | Punjab | Ramwada | 1.5425 | 1.2678 | -0.3687 | 0.8868 |

## Mean population growth by state

**Question.** Which states have the highest mean population growth among their eligible Tier-2 districts?

**Chart and rule.** Use a descending horizontal bar chart for comparison. Compare the state means by bar length on a shared linear scale.

**Axes.** The horizontal axis shows mean district population growth over the census interval, in percent. The vertical axis shows state names. Include district counts, mean literacy and mean internet use in tooltips.

**Baseline and lie factor.** Bars start at zero, which represents no growth. This preserves proportional differences in bar lengths and gives a lie factor of 1.

**Colour.** Use a single colour-blind-friendly blue for the bars and a dark outline for the selected state. Avoid rainbow palettes.

**Values from `outputs/part_b_state_table.csv`**

| state | districts | mean_growth_pct | mean_literacy_pct | mean_internet_pct |
| --- | --- | --- | --- | --- |
| Tamil Nadu | 9 | 15.7766 | 81.8444 | 33.1392 |
| Odisha | 9 | 13.3074 | 76.6111 | 21.3281 |
| West Bengal | 9 | 12.2599 | 76.3333 | 29.6111 |
| Madhya Pradesh | 8 | 11.7846 | 73.1000 | 20.8625 |
| Rajasthan | 9 | 11.0295 | 70.6889 | 18.9556 |
| Kerala | 9 | 10.8830 | 81.6444 | 46.9667 |
| Punjab | 9 | 10.7597 | 73.3111 | 32.7562 |
| Gujarat | 9 | 10.4663 | 73.8333 | 30.2111 |
| Uttar Pradesh | 9 | 9.9677 | 76.0778 | 23.3111 |
| Karnataka | 9 | 9.9246 | 74.8778 | 26.2778 |
| Maharashtra | 9 | 9.7517 | 73.5667 | 29.1066 |
| Bihar | 9 | 9.7468 | 74.1667 | 15.4889 |

## Indicator correlations

**Question.** Which indicators move together across eligible Tier-2 districts and could double-count the same signal in a launch score?

**Chart and rule.** Use an annotated heatmap for relationships. Matching row and column categories show which indicator pairs have positive, negative or near-zero Pearson correlations.

**Axes.** Both axes list the same indicator categories. Growth, literacy and internet use are percentages, and per-capita income is in INR per person per year. Cell labels and the colour legend show unitless Pearson correlation coefficients.

**Baseline and lie factor.** The colour scale is centred at zero, which represents no linear correlation. Use symmetric limits equal to the negative and positive of the self-correlation shown in the matrix. A length-based lie factor does not apply to equal-area cells. Exact cell labels show the coefficients directly.

**Colour.** Use colour-blind-friendly blue for positive coefficients and orange for negative coefficients, with an off-white midpoint. Increase saturation with absolute correlation on both sides. Avoid rainbow palettes.

**Values from `outputs/part_b_correlation.csv`**

| indicator | growth_pct | literacy_pct | internet_users_pct | per_capita_income_inr |
| --- | --- | --- | --- | --- |
| growth_pct | 1.0000 | 0.1664 | -0.0237 | 0.0356 |
| literacy_pct | 0.1664 | 1.0000 | 0.4018 | 0.3111 |
| internet_users_pct | -0.0237 | 0.4018 | 1.0000 | 0.8077 |
| per_capita_income_inr | 0.0356 | 0.3111 | 0.8077 | 1.0000 |

## Dashboard layout

Use a tiled layout with the shortlist across the top and the state growth chart and correlation heatmap side by side below it. Selecting a state bar filters the shortlist to districts from that state; the heatmap stays on the pooled Tier-2 matrix shown below, because with 8 or 9 districts per state a state-level correlation would be unreliable. Give readers a State filter with an All states default and keep it in sync with the bar selection. The tables above show the All states view.
