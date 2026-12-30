# 1 Settings
file = "study.csv"
first = "pretest"
second = "posttest"

# 2 Read and check
import pandas as pd
from scipy import stats

data = pd.read_csv(file)
if not {first, second} <= set(data.columns):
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
pairs = data.dropna(subset=[first, second])
change = pairs[second] - pairs[first]
moved = change[change != 0]
if len(moved) < 10:
    raise SystemExit(
        "Under 10 changes: use an exact test.")

# 3 Analyze
test = stats.wilcoxon(moved, correction=False,
                      method="asymptotic")
ranks = moved.abs().rank()
up = ranks[moved > 0].sum()
down = ranks[moved < 0].sum()

# 4 Report
print("first score:", first)
print("second score:", second)
result = {
    "pairs": len(pairs),
    "left out": len(data) - len(pairs),
    "median 1": pairs[first].median(),
    "median 2": pairs[second].median(),
    "median change (2 - 1)": change.median(),
    "went up": (change > 0).sum(),
    "stayed the same": (change == 0).sum(),
    "went down": (change < 0).sum(),
    "rank sum up": up, "rank sum down": down,
    "Wilcoxon p": test.pvalue,
}
for label, value in result.items():
    print(f"{label}: {value:.6g}")
