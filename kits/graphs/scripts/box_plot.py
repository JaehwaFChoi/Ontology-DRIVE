# 1 Settings
file = "study.csv"
outcome = "posttest"
group = "method"
groups = ["usual", "practice", "feedback"]
name = "Posttest score (0 to 20)"
save_as = "box_plot.png"

# 2 Read and check
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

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

# 3 Analyze
boxes = []
for g, x in zip(groups, values):
    q1, middle, q3 = np.percentile(x, [25, 50, 75])
    reach = 1.5 * (q3 - q1)
    inside = x[(x >= q1 - reach) & (x <= q3 + reach)]
    boxes.append({
        "label": g, "n": len(x), "lowest": x.min(),
        "whislo": inside.min(), "q1": q1, "med": middle,
        "q3": q3, "whishi": inside.max(),
        "highest": x.max(), "fliers": [],
        "beyond": len(x) - len(inside)})
fig, ax = plt.subplots(figsize=(6, 4))
ax.bxp(boxes, showfliers=False, widths=0.6)
for i, x in enumerate(values):
    side = (np.arange(len(x)) % 9 - 4) * 0.05
    ax.scatter(i + 1 + side, x, s=10, color="gray",
               alpha=0.6)
ax.set_ylabel(name)
ax.yaxis.get_major_locator().set_params(integer=True)
fig.tight_layout()
fig.savefig(save_as, dpi=200)

# 4 Report
words = {"n": "n", "lowest": "lowest",
         "whislo": "lower whisker ends at",
         "q1": "first quartile", "med": "median",
         "q3": "third quartile",
         "whishi": "upper whisker ends at",
         "highest": "highest",
         "beyond": "values beyond the whiskers"}
for i, b in enumerate(boxes):
    print(f"group {i + 1}:", b["label"])
    for key, word in words.items():
        print(f"{word} {i + 1}: {b[key]:.6g}")
