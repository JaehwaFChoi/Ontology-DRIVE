# 1 Settings
file = "study.csv"
first = "practice_minutes"
second = "posttest"

# 2 Read and check
import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats

data = pd.read_csv(file, keep_default_na=False,
                   na_values=["", "NA"])
if not {first, second} <= set(data.columns):
    raise SystemExit(
        "A column in the settings is not in the file.")
if "id" in data.columns and data["id"].duplicated().any():
    raise SystemExit(
        "An id appears twice. Are these repeated scores?")
for name in [first, second]:
    if not pd.api.types.is_numeric_dtype(data[name]):
        raise SystemExit(
            "This column holds text. Clean it first: "
            + name)
both = data.dropna(subset=[first, second])
x, y = both[first], both[second]
if len(both) < 4:
    raise SystemExit(
        "At least four complete rows are needed.")
if x.nunique() == 1 or y.nunique() == 1:
    raise SystemExit(
        "All values in one column are the same.")

# 3 Analyze
plt.scatter(x, y, alpha=0.5)
plt.xlabel(first)
plt.ylabel(second)
plt.savefig("scatter.png")
pearson = stats.pearsonr(x, y)
interval = pearson.confidence_interval(0.95)
r = pearson.statistic
df = len(both) - 2
t = r * (df / (1 - r**2)) ** 0.5
rho = stats.spearmanr(x, y).statistic

# 4 Report
print("first:", first)
print("second:", second)
result = {
    "rows in the file": len(data),
    "rows left out": len(data) - len(both),
    "n": len(both),
    "first smallest": x.min(), "first largest": x.max(),
    "second smallest": y.min(), "second largest": y.max(),
    "r": r,
    "95% lower": interval.low,
    "95% upper": interval.high,
    "t": t,
    "df": df,
    "p": pearson.pvalue,
    "Spearman rho": rho,
}
for label, value in result.items():
    print(f"{label}: {value:.6g}")
