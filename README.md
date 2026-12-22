# India Tier-2 Opportunity Map: Decision Pack

**Domain:** Consumer Brand Market Expansion (India) · BITSoM Business Analytics with Gen & Agentic AI capstone

The question: which ten Tier-2 districts should a consumer brand shortlist for its launch, and how firm is that list? This repository cleans and joins two synthetic district tables, checks the indicators for double counting, scores every Tier-2 district, stress-tests the shortlist under three other weightings, and packages the result for leadership.

**Answer in one line:** six districts (1123, 1130, 1146, 1148, 1150, 1225) make the top ten under every weighting tested; the other 10 − 6 = 4 on the base list are borderline (`outputs/part_c_results.txt`).

## How to run

Python 3.9+ with pandas, numpy and scipy (versions in `requirements.txt`). Run every command **from the repository root**:

```
pip install -r requirements.txt
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
python3 code/extras.py             # optional: additional analysis
python3 code/check_submission.py   # optional: pre-submit self-check
```

`generate_data.py` writes `data/`, which is not committed. Each script rewrites its files in `outputs/`. Parts B and C import the cleaning steps from `code/part_a.py`, so the Tier-2 pool is built in one place only.

## Fingerprint

`outputs/fingerprint.txt`, printed by `code/part_a.py`:

```
demographics_raw.csv rows = 248
digital_economy_raw.csv rows = 246
sum of population_2011 = 375457282
sum of per_capita_income_inr = 20888529
```

## Why each cleaning rule is reasonable

1. **Duplicates are dropped (keep first):** an exact copy of a row is the same district recorded twice, so keeping it would double that district's weight in every mean.
2. **Defects are counted after de-duplication but before any fix:** counting after the duplicates are gone and before any replacement gives the true number of distinct defective districts, not copies of them or already-repaired values.
3. **States are standardised:** "M.P." and "madhya pradesh" are the same state, and leaving them apart would split the state table into 19 groups instead of 12.
4. **Impossible literacy (above 100) is replaced with the median of valid values:** the value is a typing error in an otherwise valid district, and the median is a typical value that outliers cannot pull.
5. **Blank internet and smartphone values are filled with the mean:** a blank means "not reported" rather than zero, and filling it with the mean keeps the district and its other indicators at a neutral value instead of dropping it.
6. **Inner join on district_id:** a district can only be scored when both its demographics and its digital indicators exist, and the 10 unmatched economy rows are counted rather than hidden.
7. **Zero 2021 population is dropped (not filled):** growth cannot be computed from a missing value, and any filled number would invent the criterion that carries the most weight.
8. **Growth % is derived from the two populations:** this puts districts of very different sizes on one comparable scale.
9. **Only Tier-2 is kept:** the brand's decision is about Tier-2, and Tier-1 or Tier-3 districts would shift the means and z-scores.

**Computed before they were used to replace values:** the median valid literacy (75.4000) was computed on the de-duplicated table before any literacy value was replaced. The observed internet mean (27.9530) and smartphone mean (25.1102) were computed over the whole digital-economy table as read, before the join and before filling.

## Repository map

| Path | What it holds |
|---|---|
| `code/part_a.py` | Pinned cleaning, join, growth, Tier-2 pool; writes the fingerprint and Part A results |
| `code/part_b.py` | State table and indicator correlation matrix |
| `code/part_c.py` | z-scores, weighted score, top ten, stress-test under three weight sets |
| `outputs/` | Every number quoted anywhere in this repository |
| `docs/` | KPI tree, data dictionary, Part B and C findings, chart specification, executive memo |
| `agent/` | Assistant specification, grounding pack, two runs and the verification log |

### Additional analysis (beyond the brief)

These files go further than the brief asks. None of them changes a required output, and every file name starts with `extra_`.

**From `code/part_c.py`:**
- `outputs/extra_shortlist_means.txt`: the shortlist's mean score and mean z-scores, used by the KPI tree.
- `outputs/extra_stability_detail.csv`: the rank, under each of the four weight sets, of the 14 districts that reach at least one of the four top tens.

**From `code/extras.py`** (headline values are in `outputs/extra_results.txt`):
- **Full weight sweep** (`outputs/extra_weight_sweep.csv`): this tests every weighting on a 0.05 grid with each weight at least 0.05, which is 171 weightings, instead of the brief's four. Only 1225 makes the top ten in every one. The six stable districts make it in between 140 and 171 of the 171 (81.8713% to 100.0000%). The four borderline districts make it in between 66 and 97 (38.5965% to 56.7251%), so the sweep agrees with the four-set test.
- **Income guardrail per district** (`outputs/extra_income_check.csv`): income has no weight in the score, so this shows where each shortlisted district sits against the Tier-2 mean income (INR 85,338.1682). Two are below it, 1210 (INR 76,130) and 1167 (INR 72,539), and both are already borderline.
- **Measured-data check** (`outputs/extra_measured_only_top10.csv`): this re-scores the pool without the 7 Tier-2 districts whose internet value was filled with the mean. Nine of the ten shortlisted districts remain. 1125 drops out and 1145 comes in, so the mean-filling decides only one borderline place.
- **Pre-submit self-check** (`code/check_submission.py`): this checks that every required file exists, that the results keys and their order and the CSV headers and row counts match the brief, that the fingerprint matches, and that the memo is at most 300 words. It also checks that there are no links, dollar amounts, image or PDF files, or unfinished placeholders.

## AI-help note

An AI coding assistant was used to help draft and review parts of the code (the structure of the cleaning function in `code/part_a.py` and the stress-test loop in `code/part_c.py`) and to review the written documents against the brief. Every script was run here, every number comes from the committed `outputs/` files, and I can explain every line. The two Part D runs in `agent/` are pasted verbatim from a free chat assistant, as the brief requires.
