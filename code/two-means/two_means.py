# 1 Settings
file = "study.csv"
outcome = "posttest"
group = "method"
first = "usual"
second = "feedback"

# 2 Read and check
import numpy as np
import pandas as pd
from scipy import stats

data = pd.read_csv(file)
if not {outcome, group} <= set(data.columns):
    raise SystemExit(
        "A column in the settings is not in the file.")
if "id" in data.columns and data["id"].duplicated().any():
    raise SystemExit(
        "An id appears twice. Are these repeated scores?")
if not pd.api.types.is_numeric_dtype(data[outcome]):
    raise SystemExit(
        "The outcome column holds text. Clean it first.")
names = sorted(data[group].dropna().unique())
if first not in names or second not in names:
    raise SystemExit(
        "A group in the settings is not in the data.")
print("groups in the file:", ", ".join(map(str, names)))
all_1 = data.loc[data[group] == first, outcome]
all_2 = data.loc[data[group] == second, outcome]
x1 = all_1.dropna()
x2 = all_2.dropna()
if min(len(x1), len(x2)) < 2:
    raise SystemExit(
        "Each group needs at least two values.")
if x1.std() == 0 and x2.std() == 0:
    raise SystemExit(
        "The values in each group are all the same.")

# 3 Analyze
welch = stats.ttest_ind(x2, x1, equal_var=False)
interval = welch.confidence_interval(0.95)
pooled = stats.ttest_ind(x2, x1, equal_var=True)
levene = stats.levene(x1, x2, center="mean")
n1, n2 = len(x1), len(x2)
s = np.sqrt(((n1 - 1) * x1.var() + (n2 - 1) * x2.var())
            / (n1 + n2 - 2))
d = (x2.mean() - x1.mean()) / s

# 4 Report
print("group 1:", first)
print("group 2:", second)
result = {
    "n 1": n1, "n 2": n2,
    "missing 1": all_1.isna().sum(),
    "missing 2": all_2.isna().sum(),
    "mean 1": x1.mean(), "mean 2": x2.mean(),
    "sd 1": x1.std(), "sd 2": x2.std(),
    "difference (2 - 1)": x2.mean() - x1.mean(),
    "95% lower": interval.low,
    "95% upper": interval.high,
    "Welch t": welch.statistic,
    "Welch df": welch.df,
    "Welch p": welch.pvalue,
    "pooled t": pooled.statistic,
    "pooled df": pooled.df,
    "pooled p": pooled.pvalue,
    "Levene F": levene.statistic,
    "Levene p": levene.pvalue,
    "Cohen's d": d,
}
for label, value in result.items():
    print(f"{label}: {value:.6g}")
