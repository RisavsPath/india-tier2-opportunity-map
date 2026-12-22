# Part C findings: the launch shortlist and its caveats

Sources: `outputs/part_c_top10.csv`, `outputs/part_c_results.txt`, and the extra file `outputs/extra_stability_detail.csv` (each district's rank under every weight set). Score = 0.40 × z_growth + 0.30 × z_literacy + 0.30 × z_internet over the 107 Tier-2 districts (`districts_Tier_2`).

**(a) The shortlist**

| Rank | district_id | District | State | Score |
|---|---|---|---|---|
| 1 | 1225 | Jainagar | West Bengal | 1.9207 |
| 2 | 1130 | Jaigarh | Tamil Nadu | 1.5845 |
| 3 | 1150 | Surnagar | Kerala | 1.5521 |
| 4 | 1146 | Shivgarh | Kerala | 1.3984 |
| 5 | 1123 | Devora | Tamil Nadu | 1.2279 |
| 6 | 1148 | Devganj | Kerala | 1.1946 |
| 7 | 1210 | Bhaur | Odisha | 1.0724 |
| 8 | 1125 | Lakpally | Tamil Nadu | 1.0523 |
| 9 | 1142 | Laknagar | Kerala | 0.9229 |
| 10 | 1167 | Ramwada | Punjab | 0.8868 |

**(b) Stable vs borderline.** Six districts stay in the top ten under the base weights and all three alternative sets (`stable_in_all_four_count` = 6): **1123, 1130, 1146, 1148, 1150, 1225**. The other 10 − 6 = 4 are borderline:
- 1210 Bhaur drops out under the digital weights (rank 22).
- 1125 Lakpally drops out under the digital weights (rank 12).
- 1142 Laknagar drops out under the growth weights (rank 13).
- 1167 Ramwada drops out under both the literacy weights (rank 13) and the digital weights (rank 21).

The overlaps with the base list are 9 (growth), 9 (literacy) and 7 (digital). The digital weights disturb the list most. The six stable districts should go ahead to detailed launch planning (store scouting, distributor talks) now. The four borderline districts should be treated as a reserve list: each needs a check on the criterion it is weak on (usually internet use) before money is committed. District 1145 Narganj (Kerala) is the strongest reserve: it ranks 11th on the base weights but 4th under both the literacy and the digital weights.

**(c) The cut-off.** The tenth district scores 0.8868 and the eleventh 0.7915, a gap of 0.8868 − 0.7915 = 0.0953. That gap is small next to the spread of the list (1.9207 − 0.8868 = 1.0339 from first to tenth). So the line at ten is a budget choice rather than a natural break: ranks 9, 10 and 11 (0.9229, 0.8868, 0.7915) sit within 0.9229 − 0.7915 = 0.1314 of each other.

**(d) State spread.** The ten districts span 5 states (`top10_states_distinct` = 5): Kerala 4 (1150, 1146, 1148, 1142), Tamil Nadu 3 (1130, 1123, 1125), and West Bengal (1225), Odisha (1210) and Punjab (1167) 1 each, counted from `part_c_top10.csv`. So 4 + 3 = 7 of the ten are in two neighbouring southern states. That concentration is a business risk: one regional shock (a monsoon disruption, or a strong local competitor) would hit most of the launch at once. Meanwhile the three single-district states would each need their own distribution set-up for just one district.

**(e) Caveats.**
- The weights (0.40, 0.30, 0.30) are a judgement by leadership, not a finding. The data cannot say that growth matters more than literacy.
- The score assumes that growth, literacy and internet use mark a good launch market, but this data contains no launch results, so that link is assumed, not shown. Even the links between the indicators are correlations (for example literacy–internet 0.4018), so a high score does not show why a district would succeed: cause unknown.
- The data covers district averages from one census interval (2011 to a simulated 2021 estimate), and all values are simulated, so the shortlist shows the method rather than real launch targets.
