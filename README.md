# India Tier-2 Opportunity Map

Domain: Consumer Brand Market Expansion (India). Capstone for the BITSoM Business Analytics with Gen & Agentic AI programme.

A consumer brand wants to launch in ten Tier-2 districts next year and needs to know which ten, and how much it can trust the list. I cleaned and joined the two district tables, checked whether any indicators overlap, scored all 107 Tier-2 districts and then re-ran the scoring with three other sets of weights to see which districts hold their place.

Short answer: six districts (1123, 1130, 1146, 1148, 1150, 1225) are in the top ten under every weighting I tested. The other 10 − 6 = 4 on the base list are borderline (`outputs/part_c_results.txt`).

## How to run

You need Python 3.9 or newer with pandas, numpy and scipy (the versions I used are in `requirements.txt`). Run everything from the repository root, not from inside `code/`:

```
pip install -r requirements.txt
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
python3 code/extras.py             # optional: additional analysis
python3 code/check_submission.py   # optional: pre-submit self-check
```

`generate_data.py` creates the `data/` folder, which is not committed. Each script rewrites its own files in `outputs/`. Parts B and C import the cleaning function from `code/part_a.py`, so the Tier-2 pool is only built in one place.

## Fingerprint

`code/part_a.py` prints these lines and writes them to `outputs/fingerprint.txt`. They match the brief:

```
demographics_raw.csv rows = 248
digital_economy_raw.csv rows = 246
sum of population_2011 = 375457282
sum of per_capita_income_inr = 20888529
```

## Why each cleaning rule makes sense

1. Exact duplicate rows are dropped, keeping the first, because a copied row is the same district recorded twice and would count double in every mean.
2. The defects are counted after removing duplicates and before fixing anything, so each count is the number of distinct districts with that problem.
3. State names are standardised because "M.P." and "madhya pradesh" are the same state, and without this the state table would have 19 groups instead of 12.
4. Literacy above 100 is replaced with the median of the valid values, since it is a typing error in an otherwise usable row and the median is not pulled around by outliers.
5. Blank internet and smartphone values are filled with the column mean, because a blank means "not reported" and the mean lets the district stay in with a neutral value.
6. The tables are joined with an inner join on district_id, because a district can only be scored if both its demographic and its digital data exist; the 10 economy rows with no match are counted and reported.
7. Rows with a 2021 population of 0 are dropped, because growth can't be calculated from a missing value and growth carries the largest weight.
8. Growth is calculated as a percentage so that small and large districts can be compared on the same scale.
9. Only Tier-2 districts are kept, because the launch decision is about Tier-2 and the other tiers would shift the means and z-scores.

The replacement values were all computed before anything was replaced. The median valid literacy (75.4000) comes from the de-duplicated table before any literacy value changed. The internet mean (27.9530) and smartphone mean (25.1102) come from the whole digital-economy table as read, before the join and before filling.

## What's in the repository

| Path | Contents |
|---|---|
| `code/part_a.py` | Cleaning, join, growth and the Tier-2 pool; writes the fingerprint and Part A results |
| `code/part_b.py` | State table and the correlation matrix |
| `code/part_c.py` | z-scores, the weighted score, the top ten and the stress-test |
| `outputs/` | Every number used anywhere in the docs |
| `docs/` | KPI tree, data dictionary, Part B and C findings, chart spec, executive memo |
| `agent/` | Assistant spec, grounding pack, the two chat runs and the verification log |

### Extra analysis

I added a few checks the brief doesn't ask for. They write separate files that start with `extra_`, and none of them touch the required outputs.

`code/part_c.py` also writes:
- `outputs/extra_shortlist_means.txt`, the shortlist's mean score and mean z-scores, which the KPI tree uses.
- `outputs/extra_stability_detail.csv`, the rank under each of the four weight sets for the 14 districts that make at least one of the four top tens.

`code/extras.py` writes the rest, with the headline numbers in `outputs/extra_results.txt`:
- A full weight sweep (`outputs/extra_weight_sweep.csv`). Instead of four weight sets, it tries every combination on a 0.05 grid where each weight is at least 0.05, which comes to 171. Only 1225 is in the top ten every time. The six stable districts make it in 140 to 171 of the 171 runs (81.8713% to 100.0000%), and the four borderline ones in 66 to 97 (38.5965% to 56.7251%). So the bigger sweep tells the same story as the four-set test.
- An income check (`outputs/extra_income_check.csv`). Income isn't in the score, so this compares each shortlisted district with the Tier-2 mean income of INR 85,338.1682. Two fall below it, 1210 (INR 76,130) and 1167 (INR 72,539), and both were already borderline.
- A measured-data check (`outputs/extra_measured_only_top10.csv`). It re-scores the pool without the 7 Tier-2 districts whose internet value was filled in with the mean. Nine of the ten stay; 1125 drops out and 1145 comes in, so the filling only affects one borderline place.
- A pre-submit checker (`code/check_submission.py`). It confirms the required files exist, the result keys, CSV headers and row counts match the brief, the fingerprint is right and the memo is under 300 words. It also flags links, dollar amounts, non-text files and leftover placeholders.

## AI-help note

I used an AI coding assistant to help draft and debug parts of the code, mainly the structure of the cleaning function in `code/part_a.py` and the stress-test loop in `code/part_c.py`, and to check the written documents against the brief. I ran all the scripts myself, all the numbers come from the committed `outputs/` files, and I can explain each line. The two Part D runs in `agent/` are copied word for word from a free chat assistant, as the brief asks.
