# 1 Settings
file = "study.csv"
outcome = "passed"
yes = "yes"
group = "method"
first = "usual"
second = "feedback"

# 2 Read and check
import numpy as np
import pandas as pd
from scipy import stats

data = pd.read_csv(file, dtype={outcome: str, group: str})
if not {outcome, group} <= set(data.columns):
    raise SystemExit(
        "A column in the settings is not in the file.")
if "id" in data.columns and data["id"].duplicated().any():
    raise SystemExit(
        "An id appears twice. Count each person once.")
names = sorted(data[group].dropna().unique())
answers = sorted(data[outcome].dropna().unique())
print("groups in the file:", ", ".join(names))
print("answers in the file:", ", ".join(answers))
if first not in names or second not in names:
    raise SystemExit(
        "A group in the settings is not in the data.")
if yes not in answers:
    raise SystemExit(
        "The answer in the settings is not in the data.")
if len(answers) > 2:
    raise SystemExit(
        "More than two answers: use the entry chi-square.")
all_1 = data.loc[data[group] == first, outcome]
all_2 = data.loc[data[group] == second, outcome]
n1, n2 = all_1.notna().sum(), all_2.notna().sum()
if min(n1, n2) < 2:
    raise SystemExit(
        "Each group needs at least two answers.")
yes1, yes2 = (all_1 == yes).sum(), (all_2 == yes).sum()
if yes1 + yes2 in (0, n1 + n2):
    raise SystemExit("Everybody gave the same answer.")

# 3 Analyze
p1, p2 = yes1 / n1, yes2 / n2
difference = p2 - p1
# the interval: each group with its own proportion
se = np.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
z95 = stats.norm.ppf(0.975)
# the test: one proportion for both groups
p_all = (yes1 + yes2) / (n1 + n2)
se_test = np.sqrt(p_all * (1 - p_all) * (1 / n1 + 1 / n2))
z = difference / se_test
# the continuity correction makes the difference smaller
smaller = min(abs(difference), (1 / n1 + 1 / n2) / 2)
z_cc = (abs(difference) - smaller) / se_test
table = [[yes1, n1 - yes1], [yes2, n2 - yes2]]
fisher = stats.fisher_exact(table)

# 4 Report
print("group 1:", first)
print("group 2:", second)
print("counted answer:", yes)
result = {
    "n 1": n1, "n 2": n2,
    "missing 1": len(all_1) - n1,
    "missing 2": len(all_2) - n2,
    "count 1": yes1, "count 2": yes2,
    "proportion 1": p1, "proportion 2": p2,
    "difference (2 - 1)": difference,
    "95% lower": max(-1, difference - z95 * se),
    "95% upper": min(1, difference + z95 * se),
    "z": z, "p": 2 * stats.norm.sf(abs(z)),
    "z squared": z**2,
    "corrected z squared": z_cc**2,
    "corrected p": 2 * stats.norm.sf(z_cc),
    "Fisher p": fisher.pvalue,
    "smallest count": np.min(table),
}
if p1 > 0:
    result["ratio (2 / 1)"] = p2 / p1
for label, value in result.items():
    print(f"{label}: {value:.6g}")
