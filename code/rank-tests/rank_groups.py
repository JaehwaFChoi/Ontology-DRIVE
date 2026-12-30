# 1 Settings
file = "study.csv"
outcome = "c1"
group = "method"
order = "usual, practice, feedback"

# 2 Read and check
import pandas as pd
from scipy import stats

data = pd.read_csv(file, dtype={group: str})
if not {outcome, group} <= set(data.columns):
    raise SystemExit(
        "A column in the settings is not in the file.")
if "id" in data.columns and data["id"].duplicated().any():
    raise SystemExit(
        "An id appears twice. Are these repeated scores?")
if not pd.api.types.is_numeric_dtype(data[outcome]):
    raise SystemExit(
        "The outcome column holds text. Clean it first.")
names = [name.strip() for name in order.split(",")]
found = sorted(data[group].dropna().unique())
print("groups in the file:", ", ".join(found))
if len(names) < 2 or not set(names) <= set(found):
    raise SystemExit(
        "A group in the settings is not in the data.")
used = data[data[group].isin(names)]
missing = used[outcome].isna().groupby(used[group]).sum()
used = used.dropna(subset=[outcome])
x = [used.loc[used[group] == name, outcome]
     for name in names]
if min(len(values) for values in x) < 5:
    raise SystemExit(
        "Under 5 values in a group: use an exact test.")
if used[outcome].nunique() == 1:
    raise SystemExit("All values are the same.")

# 3 Analyze
ranks = used[outcome].rank()
kruskal = stats.kruskal(*x)

# 4 Report
result = {}
for i, name in enumerate(names):
    print(f"group {i + 1}: {name}")
    result[f"n {i + 1}"] = len(x[i])
    result[f"missing {i + 1}"] = missing[name]
    result[f"median {i + 1}"] = x[i].median()
    mine = ranks[used[group] == name]
    result[f"mean rank {i + 1}"] = mine.mean()
result["Kruskal-Wallis H"] = kruskal.statistic
result["df"] = len(names) - 1
result["p"] = kruskal.pvalue
pairs = len(names) * (len(names) - 1) / 2
for i in range(len(names)):
    for j in range(i + 1, len(names)):
        test = stats.mannwhitneyu(
            x[j], x[i], use_continuity=False,
            method="asymptotic")
        pair = f"({j + 1} over {i + 1})"
        higher = test.statistic / (len(x[i]) * len(x[j]))
        result["chance of higher " + pair] = higher
        result["Mann-Whitney U " + pair] = test.statistic
        result["Bonferroni p " + pair] = min(
            1, pairs * test.pvalue)
for label, value in result.items():
    print(f"{label}: {value:.6g}")
