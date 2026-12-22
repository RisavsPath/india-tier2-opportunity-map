"""Pre-submit self-check against the brief. Run from the repo root: python3 code/check_submission.py
Exits with status 1 and lists every problem it finds."""
import os
import re
import sys

KEYS = {
    "outputs/part_a_results.txt": [
        "raw_demographic_rows", "duplicate_rows", "demographic_rows_after_dedupe",
        "distinct_state_spellings_before", "distinct_state_after", "impossible_literacy",
        "zero_population_2021", "median_valid_literacy", "blank_internet", "blank_smartphone",
        "mean_internet_observed", "mean_smartphone_observed", "economy_rows", "inner_merge_rows",
        "economy_only_rows", "rows_after_dropping_zero_population", "districts_Tier_1",
        "districts_Tier_2", "districts_Tier_3", "tier2_mean_growth_pct", "tier2_mean_literacy_pct",
        "tier2_mean_internet_pct", "tier2_mean_income_inr"],
    "outputs/part_b_results.txt": [
        "state_count_tier2", "top_state_by_growth", "top_state_growth_pct", "top_state_by_literacy",
        "top_state_literacy_pct", "top_state_by_internet", "top_state_internet_pct",
        "corr_growth_literacy", "corr_growth_internet", "corr_literacy_internet",
        "corr_internet_income", "corr_literacy_income", "pairs_above_0_70", "pairs_above_0_70_count"],
    "outputs/part_c_results.txt": [
        "rank_1_district_id", "rank_1_score", "rank_2_district_id", "rank_2_score",
        "rank_3_district_id", "rank_3_score", "rank_10_district_id", "rank_10_score", "rank_11_score",
        "overlap_with_base_growth", "overlap_with_base_literacy", "overlap_with_base_digital",
        "stable_in_all_four_count", "stable_in_all_four_ids", "top10_states_distinct"],
}
HEADERS = {
    "outputs/part_b_state_table.csv": ("state,districts,mean_growth_pct,mean_literacy_pct,mean_internet_pct", 12),
    "outputs/part_b_correlation.csv": ("indicator,growth_pct,literacy_pct,internet_users_pct,per_capita_income_inr", 4),
    "outputs/part_c_top10.csv": ("district_id,state,district,z_growth,z_literacy,z_internet,score", 10),
}
FINGERPRINT = ["demographics_raw.csv rows = 248", "digital_economy_raw.csv rows = 246",
               "sum of population_2011 = 375457282", "sum of per_capita_income_inr = 20888529"]
REQUIRED = ["README.md", "requirements.txt", "generate_data.py", "helpers.py",
            "code/part_a.py", "code/part_b.py", "code/part_c.py", "outputs/fingerprint.txt",
            "docs/kpi_tree.md", "docs/data_dictionary.md", "docs/part_b_findings.md",
            "docs/part_c_findings.md", "docs/chart_spec.md", "docs/executive_memo.md",
            "agent/agent_spec.md", "agent/grounding_pack.md", "agent/baseline_run.md",
            "agent/run_1.md", "agent/verification_log.md"] + list(KEYS) + list(HEADERS)
TEXT_EXT = (".py", ".txt", ".csv", ".md")
ALLOWED_OTHER = {".gitignore", ".gitattributes"}
VERBATIM = {"agent/baseline_run.md", "agent/run_1.md"}  # links inside pasted replies are allowed by the brief
SKIP_DIRS = {".git", "data", "__pycache__", "briefs"}


def text_files():
    for root, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            yield os.path.join(root, f).replace("\\", "/")[2:]


def check():
    problems = []
    for path in REQUIRED:
        if not os.path.isfile(path):
            problems.append(f"missing file: {path}")
    for path, keys in KEYS.items():
        if os.path.isfile(path):
            lines = open(path).read().splitlines()
            got = [line.split(" = ")[0] for line in lines]
            if got != keys:
                problems.append(f"{path}: keys or order differ from the brief")
            if any(not line.partition(" = ")[2].strip() for line in lines):
                problems.append(f"{path}: a key has no value")
    for path, (header, rows) in HEADERS.items():
        if os.path.isfile(path):
            lines = open(path).read().splitlines()
            if not lines or lines[0] != header:
                problems.append(f"{path}: header differs from the brief")
            n_cols = header.count(",") + 1
            if any(len(line.split(",")) != n_cols for line in lines[1:]):
                problems.append(f"{path}: a row has the wrong number of columns")
            if len(lines) - 1 != rows:
                problems.append(f"{path}: {len(lines) - 1} rows, expected {rows}")
    if os.path.isfile("outputs/fingerprint.txt"):
        if open("outputs/fingerprint.txt").read().splitlines() != FINGERPRINT:
            problems.append("outputs/fingerprint.txt does not match the brief")
        readme = open("README.md", encoding="utf-8").read().splitlines() if os.path.isfile("README.md") else []
        if not all(line in readme for line in FINGERPRINT):
            problems.append("README.md is missing a fingerprint line")
    if os.path.isfile("docs/executive_memo.md"):
        words = len(open("docs/executive_memo.md", encoding="utf-8").read().split())
        if words > 300:
            problems.append(f"docs/executive_memo.md has {words} words (max 300)")
    for path in text_files():
        if not path.endswith(TEXT_EXT) and path not in ALLOWED_OTHER:
            problems.append(f"only .py .txt .csv .md files are accepted: {path}")
        if path.endswith(TEXT_EXT) and path != "code/check_submission.py":
            body = open(path, encoding="utf-8").read()
            if path not in VERBATIM and re.search(r"https?://|www\.|\]\(", body):
                problems.append(f"link found in {path}")
            if re.search(r"\$\s?\d", body):
                problems.append(f"dollar amount found in {path}")
            if "TODO" in body:
                problems.append(f"unfinished TODO in {path}")
    return problems


if __name__ == "__main__":
    found = check()
    for p in found:
        print("FAIL:", p)
    print("all checks passed" if not found else f"{len(found)} problem(s)")
    sys.exit(1 if found else 0)
