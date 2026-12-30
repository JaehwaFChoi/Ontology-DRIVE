# 1 Settings
file = "study.csv"
outcome = "posttest"
group = "method"
first = "usual"
second = "feedback"
known = "pretest"
lower_by = 3

# 2 Read and check
import pandas as pd
from scipy import stats

data = pd.read_csv(file)
if not {outcome, group, known} <= set(data.columns):
    raise SystemExit(
        "A column in the settings is not in the file.")
if "id" in data.columns and data["id"].duplicated().any():
    raise SystemExit("An id appears twice. Clean first.")
for c in (outcome, known):
    if not pd.api.types.is_numeric_dtype(data[c]):
        raise SystemExit(
            "A number column holds text. Clean it first.")
names = sorted(data[group].dropna().unique())
if first not in names or second not in names:
    raise SystemExit(
        "A group in the settings is not in the data.")
if data[outcome].notna().all():
    raise SystemExit("No value of the outcome is missing.")
print("groups in the file:", ", ".join(map(str, names)))
in_1 = data[group] == first
in_2 = data[group] == second
gone = data[outcome].isna()
if min((in_1 & ~gone).sum(), (in_2 & ~gone).sum()) < 2:
    raise SystemExit(
        "Each group needs at least two values.")

# 3 Analyze
everyone = data[outcome]
complete = everyone.where(data.notna().all(axis=1))
filled = everyone.fillna(everyone.mean())
known_there = data.loc[~gone, known].mean()
known_gone = data.loc[gone, known].mean()
ways = {"values we have": everyone,
        "complete rows only": complete,
        "mean filled in": filled}
result = {
    "people 1": in_1.sum(), "people 2": in_2.sum(),
    "missing 1": gone[in_1].sum(),
    "missing 2": gone[in_2].sum(),
    "percent missing 1": 100 * gone[in_1].mean(),
    "percent missing 2": 100 * gone[in_2].mean(),
    "missing, all groups": gone.sum(),
    "known mean, outcome there": known_there,
    "known mean, outcome missing": known_gone,
}
for way, x in ways.items():
    x1, x2 = x[in_1].dropna(), x[in_2].dropna()
    test = stats.ttest_ind(x2, x1, equal_var=False)
    interval = test.confidence_interval(0.95)
    result["n 1, " + way] = len(x1)
    result["n 2, " + way] = len(x2)
    result["sd 1, " + way] = x1.std()
    result["sd 2, " + way] = x2.std()
    result["difference, " + way] = x2.mean() - x1.mean()
    result["95% lower, " + way] = interval.low
    result["95% upper, " + way] = interval.high
x1, x2 = everyone[in_1], everyone[in_2]
worse = x2.fillna(x2.mean() - lower_by)
result["difference, if the missing of group 2 are lower"
       ] = worse.mean() - x1.mean()

# 4 Report
print("group 1:", first)
print("group 2:", second)
print("each difference: group 2 minus group 1")
print("known column:", known)
print("filled in with: mean of all groups")
print("points lower for the missing of group 2:",
      f"{lower_by:.6g}")
holes = data.isna().sum()
holes = holes[holes > 0]
print("missing in each column:", ", ".join(
    f"{c} {n}" for c, n in holes.items()))
for label, value in result.items():
    print(f"{label}: {value:.6g}")
