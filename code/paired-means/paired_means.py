# 1 Settings
file = "study.csv"
first = "pretest"
second = "posttest"
group = "method"    # keep the people of one group only;
keep = "feedback"   # everybody: group = "" and keep = ""

# 2 Read and check
import pandas as pd
from scipy import stats

data = pd.read_csv(file, dtype={group: str})
needed = [first, second] + [g for g in [group] if g != ""]
if not set(needed) <= set(data.columns):
    raise SystemExit(
        "A column in the settings is not in the file.")
if "id" in data.columns and data["id"].duplicated().any():
    raise SystemExit(
        "An id appears twice. "
        "Make one row for each person first.")
if not (pd.api.types.is_numeric_dtype(data[first])
        and pd.api.types.is_numeric_dtype(data[second])):
    raise SystemExit(
        "A score column holds text. Clean it first.")
if group != "":
    if keep not in set(data[group]):
        raise SystemExit(
            "The group in the settings is not in the data.")
    data = data[data[group] == keep]
pairs = data.dropna(subset=[first, second])
if len(pairs) < 2:
    raise SystemExit("At least two complete pairs needed.")
x1 = pairs[first]
x2 = pairs[second]
change = x2 - x1
if change.nunique() == 1:
    raise SystemExit("Every pair has the same difference.")

# 3 Analyze
test = stats.ttest_rel(x2, x1)
ends = test.confidence_interval(0.95)
d_z = change.mean() / change.std()
d_av = change.mean() / ((x1.var() + x2.var()) / 2)**0.5

# 4 Report
print("first score:", first)
print("second score:", second)
print("people:", "all" if group == "" else keep)
result = {
    "pairs": len(pairs), "left out": len(data) - len(pairs),
    "mean 1": x1.mean(), "mean 2": x2.mean(),
    "sd 1": x1.std(), "sd 2": x2.std(),
    "correlation": x1.corr(x2),
    "mean change (2 - 1)": change.mean(),
    "sd of the changes": change.std(),
    "95% lower": ends.low, "95% upper": ends.high,
    "paired t": test.statistic, "df": test.df,
    "p": test.pvalue,
    "d (sd of the changes)": d_z,
    "d (sd of the scores)": d_av,
    "went up": (change > 0).sum(),
    "stayed the same": (change == 0).sum(),
    "went down": (change < 0).sum(),
}
for label, value in result.items():
    print(f"{label}: {value:.6g}")
