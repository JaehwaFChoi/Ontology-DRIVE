# 1 Settings
file = "study.csv"
rows = "method"
order_rows = "usual, practice, feedback"
columns = "passed"
order_columns = "yes, no"

# 2 Read and check
import numpy as np
import pandas as pd
from scipy import stats

# str: a category written as 1, 2, 3 is a name here
data = pd.read_csv(file, dtype={rows: str, columns: str})
if not {rows, columns} <= set(data.columns):
    raise SystemExit(
        "A column in the settings is not in the file.")
if "id" in data.columns and data["id"].duplicated().any():
    raise SystemExit(
        "An id appears twice. Count each person once.")
names_r = [name.strip() for name in order_rows.split(",")]
names_c = [name.strip()
           for name in order_columns.split(",")]
found_r = sorted(data[rows].dropna().unique())
found_c = sorted(data[columns].dropna().unique())
print("rows in the file:", ", ".join(found_r))
print("columns in the file:", ", ".join(found_c))
if sorted(names_r) != found_r or sorted(names_c) != found_c:
    raise SystemExit(
        "The categories in the file differ from order.")
if min(len(names_r), len(names_c)) < 2:
    raise SystemExit(
        "Each variable needs two categories.")
used = data.dropna(subset=[rows, columns])
table = pd.crosstab(used[rows], used[columns])
table = table.reindex(index=names_r, columns=names_c,
                      fill_value=0)
if 0 in [*table.sum(axis=0), *table.sum(axis=1)]:
    raise SystemExit("A category has nobody in it.")

# 3 Analyze
o = table.to_numpy()
n = o.sum()
test = stats.chi2_contingency(o, correction=False)
e = test.expected_freq
v = np.sqrt(test.statistic / (n * (min(o.shape) - 1)))
share_r = o.sum(axis=1, keepdims=True) / n
share_c = o.sum(axis=0, keepdims=True) / n
adjusted = ((o - e)
            / np.sqrt(e * (1 - share_r) * (1 - share_c)))

# 4 Report
for i, name in enumerate(names_r, 1):
    print(f"row {i}: {name}")
for j, name in enumerate(names_c, 1):
    print(f"column {j}: {name}")
result = {"n": n, "left out": len(data) - n}
cells = [(i, j) for i in range(o.shape[0])
         for j in range(o.shape[1])]
for i, j in cells:
    cell = f"r{i + 1} c{j + 1}"
    result["count " + cell] = o[i, j]
    result["percent of row " + cell] = (
        100 * o[i, j] / o[i].sum())
    result["expected " + cell] = e[i, j]
    result["adjusted residual " + cell] = adjusted[i, j]
result["smallest expected count"] = e.min()
result["expected counts under 5"] = (e < 5).sum()
result["chi-square"] = test.statistic
result["df"] = test.dof
result["p"] = test.pvalue
result["Cramer's V"] = v
if o.shape == (2, 2):
    corrected = stats.chi2_contingency(o, correction=True)
    result["corrected chi-square"] = corrected.statistic
    result["corrected p"] = corrected.pvalue
    result["Fisher p"] = stats.fisher_exact(o).pvalue
pairs = len(names_r) * (len(names_r) - 1) / 2
for i in range(len(names_r)):
    for j in range(i + 1, len(names_r)):
        two = o[[i, j]]
        two = two[:, two.sum(axis=0) > 0]
        if pairs > 1 and two.shape[1] > 1:
            part = stats.chi2_contingency(two,
                                          correction=False)
            pair = f"(rows {i + 1} and {j + 1})"
            result["chi-square " + pair] = part.statistic
            result["Bonferroni p " + pair] = min(
                1, pairs * part.pvalue)
for label, value in result.items():
    print(f"{label}: {value:.6g}")
