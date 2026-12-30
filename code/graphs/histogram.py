# 1 Settings
file = "study.csv"
outcome = "posttest"
group = "method"
groups = ["usual", "practice", "feedback"]
name = "Posttest score (0 to 20)"
width = 2
save_as = "histogram.png"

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
low = np.floor(min(x.min() for x in values) / width) * width
high = max(x.max() for x in values)
bars = int((high - low) // width) + 1
edges = low + width * np.arange(bars + 1)
counts = [np.histogram(x, edges)[0] for x in values]
fig, rows = plt.subplots(
    len(groups), sharex=True, sharey=True,
    figsize=(6, 1.9 * len(groups)), squeeze=False)
for ax, g, c in zip(rows[:, 0], groups, counts):
    ax.bar(edges[:-1], c, width, align="edge",
           color="lightgray", edgecolor="black")
    ax.set_title(g, loc="left")
    ax.set_ylabel("People")
rows[-1, 0].set_xlabel(name)
rows[-1, 0].set_xticks(edges[::bars // 15 + 1])
fig.tight_layout()
fig.savefig(save_as, dpi=200)

# 4 Report
print("each bar begins at:",
      ", ".join(f"{e:g}" for e in edges[:-1]))
for i, g in enumerate(groups):
    k = i + 1
    print(f"group {k}:", g)
    print(f"n {k}:", len(values[i]))
    print(f"people in each bar {k}:",
          ", ".join(map(str, counts[i])))
    print(f"mean {k}: {values[i].mean():.6g}")
    print(f"median {k}: {values[i].median():.6g}")
