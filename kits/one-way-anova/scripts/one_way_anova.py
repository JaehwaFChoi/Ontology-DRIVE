# 1 Settings
file = "study.csv"
outcome = "posttest"
group = "method"
order = "usual, practice, feedback"
plan_first = "usual"      # the comparison planned in
plan_second = "feedback"  # advance; no plan: "" and ""

# 2 Read and check
import numpy as np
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
if sorted(names) != found:
    raise SystemExit(
        "The groups in the file are not those in order.")
if len(names) < 3:
    raise SystemExit(
        "Two groups: use the entry two-means.")
plan = [p for p in [plan_first, plan_second] if p != ""]
if len(plan) == 1 or not set(plan) <= set(names):
    raise SystemExit(
        "The planned groups are not in order.")
all_x = [data.loc[data[group] == name, outcome]
         for name in names]
x = [scores.dropna() for scores in all_x]
if min(len(scores) for scores in x) < 2:
    raise SystemExit(
        "Each group needs at least two values.")
if max(scores.std() for scores in x) == 0:
    raise SystemExit(
        "The values in each group are all the same.")

# 3 Analyze
every = np.concatenate(x)
ss_between = sum(len(s) * (s.mean() - every.mean())**2
                 for s in x)
ss_within = sum(((s - s.mean())**2).sum() for s in x)
df_between = len(x) - 1
df_within = len(every) - len(x)
ms_between = ss_between / df_between
ms_within = ss_within / df_within
anova = stats.f_oneway(*x)
eta = ss_between / (ss_between + ss_within)
omega = ((ss_between - df_between * ms_within)
         / (ss_between + ss_within + ms_within))
levene = stats.levene(*x, center="mean")
welch = stats.f_oneway(*x, equal_var=False)
n = np.array([len(s) for s in x])
weight = n / np.array([s.var() for s in x])
rest = (1 - weight / weight.sum())**2 / (n - 1)
welch_df = (len(x)**2 - 1) / (3 * rest.sum())
tukey = stats.tukey_hsd(*x)
ends = tukey.confidence_interval(0.95)

# 4 Report
result = {}
for i in range(len(names)):
    print(f"group {i + 1}: {names[i]}")
    result[f"n {i + 1}"] = len(x[i])
    result[f"missing {i + 1}"] = all_x[i].isna().sum()
    result[f"mean {i + 1}"] = x[i].mean()
    result[f"sd {i + 1}"] = x[i].std()
result.update({
    "SS between": ss_between, "SS within": ss_within,
    "df between": df_between, "df within": df_within,
    "MS between": ms_between, "MS within": ms_within,
    "F": anova.statistic, "p": anova.pvalue,
    "eta squared": eta, "omega squared": omega,
    "Levene F": levene.statistic,
    "Levene p": levene.pvalue,
    "Welch F": welch.statistic,
    "Welch df within": welch_df, "Welch p": welch.pvalue})
for i in range(len(names)):
    for j in range(i + 1, len(names)):
        pair = f"({j + 1} - {i + 1})"
        result["difference " + pair] = tukey.statistic[j, i]
        result["Tukey lower " + pair] = ends.low[j, i]
        result["Tukey upper " + pair] = ends.high[j, i]
        result["Tukey p " + pair] = tukey.pvalue[j, i]
if plan:
    a, b = [x[names.index(name)] for name in plan]
    d = b.mean() - a.mean()
    se = np.sqrt(ms_within * (1 / len(a) + 1 / len(b)))
    margin = stats.t.ppf(0.975, df_within) * se
    result["planned difference"] = d
    result["planned 95% lower"] = d - margin
    result["planned 95% upper"] = d + margin
    result["planned t"] = d / se
    result["planned p"] = 2 * stats.t.sf(abs(d / se),
                                         df_within)
for label, value in result.items():
    print(f"{label}: {value:.6g}")
