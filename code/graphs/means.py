# 1 Settings
file = "study.csv"
outcome = "posttest"
group = "method"
groups = ["usual", "practice", "feedback"]
name = "Posttest score (0 to 20)"
axis_from = 0
axis_to = 20
save_as = "means.png"

# 2 Read and check
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

data = pd.read_csv(file)
if not {outcome, group} <= set(data.columns):
    raise SystemExit(
        "A column in the settings is not in the file.")
if not pd.api.types.is_numeric_dtype(data[outcome]):
    raise SystemExit(
        "The outcome column holds text. Clean it first.")
if not set(groups) <= set(data[group].dropna()):
    raise SystemExit(
        "A group in the settings is not in the data.")
values = [data.loc[data[group] == g, outcome].dropna()
          for g in groups]
if min(len(x) for x in values) < 2:
    raise SystemExit(
        "Each group needs at least two values.")
if (min(x.min() for x in values) < axis_from
        or max(x.max() for x in values) > axis_to):
    raise SystemExit("A value lies outside the axis.")

# 3 Analyze
rows = []
for x in values:
    n, mean, sd = len(x), x.mean(), x.std()
    se = sd / np.sqrt(n)
    reach = stats.t.ppf(0.975, n - 1) * se
    rows.append({"n": n, "mean": mean, "sd": sd,
                 "standard error": se,
                 "95% lower": mean - reach,
                 "95% upper": mean + reach})
fig, ax = plt.subplots(figsize=(6, 4))
for i, (x, r) in enumerate(zip(values, rows)):
    side = (np.arange(len(x)) % 9 - 4) * 0.05
    ax.scatter(i + side, x, s=10, color="silver",
               clip_on=False)
    ax.vlines(i, r["95% lower"], r["95% upper"],
              color="black", linewidth=2)
    ax.plot(i, r["mean"], "o", color="black")
ax.set_xticks(range(len(groups)), groups)
ax.set_ylim(axis_from, axis_to)
ax.set_ylabel(name)
ax.set_title("Dot: mean. Line: 95% interval of the mean.",
             fontsize=10)
ax.yaxis.get_major_locator().set_params(integer=True)
fig.tight_layout()
fig.savefig(save_as, dpi=200)

# 4 Report
for i, r in enumerate(rows):
    print(f"group {i + 1}:", groups[i])
    for label, value in r.items():
        print(f"{label} {i + 1}: {value:.6g}")
