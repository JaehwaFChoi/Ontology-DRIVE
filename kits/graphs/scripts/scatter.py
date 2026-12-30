# 1 Settings
file = "study.csv"
across = "practice_minutes"
up = "posttest"
group = "method"
groups = ["usual", "practice", "feedback"]
name_across = "Practice time (minutes)"
name_up = "Posttest score (0 to 20)"
save_as = "scatter.png"

# 2 Read and check
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

data = pd.read_csv(file)
if not {across, up, group} <= set(data.columns):
    raise SystemExit(
        "A column in the settings is not in the file.")
for c in (across, up):
    if not pd.api.types.is_numeric_dtype(data[c]):
        raise SystemExit(
            "A number column holds text. Clean it first.")
if not set(groups) <= set(data[group].dropna()):
    raise SystemExit(
        "A group in the settings is not in the data.")
data = data[data[group].isin(groups)]
pairs = data.dropna(subset=[across, up])
parts = [pairs[pairs[group] == g] for g in groups]
if min(len(p) for p in parts) < 3:
    raise SystemExit(
        "Each group needs at least three people.")

# 3 Analyze
r_all = pairs[across].corr(pairs[up])
r_in = [p[across].corr(p[up]) for p in parts]
far = pairs.loc[pairs[across].idxmax()]
fig, ax = plt.subplots(figsize=(6, 4))
for g, p, sign in zip(groups, parts, "o^sDvP"):
    ax.scatter(p[across], p[up], s=22, marker=sign,
               facecolors="none", label=g,
               edgecolors=f"C{groups.index(g)}")
ax.set_xlabel(name_across)
ax.set_ylabel(name_up)
ax.legend(title=group)
ax.yaxis.get_major_locator().set_params(integer=True)
fig.tight_layout()
fig.savefig(save_as, dpi=200)

# 4 Report
print("people in the graph:", len(pairs))
print("people left out:", len(data) - len(pairs))
print(f"correlation, everyone: {r_all:.6g}")
for i, p in enumerate(parts):
    k = i + 1
    print(f"group {k}:", groups[i])
    print(f"n {k}:", len(p))
    print(f"correlation {k}: {r_in[i]:.6g}")
    print(f"mean across {k}: {p[across].mean():.6g}")
    print(f"mean up {k}: {p[up].mean():.6g}")
print(f"farthest right, across: {far[across]:.6g}")
print(f"farthest right, up: {far[up]:.6g}")
