# 1 Settings
file = "study.csv"
items = ["c1", "c2", "c3", "c4",
         "c5", "c6", "c7", "c8"]
turned = ["c3", "c6", "c8"]
lowest = 1
highest = 5
needed = 6

# 2 Read and check
import numpy as np
import pandas as pd

data = pd.read_csv(file)
if not set(items) <= set(data.columns):
    raise SystemExit(
        "An item in the settings is not in the file.")
if not set(turned) <= set(items):
    raise SystemExit(
        "A turned item is not in the list of items.")
if "id" in data.columns and data["id"].duplicated().any():
    raise SystemExit(
        "An id appears twice. One row for each person.")
raw = data[items]
kinds = [pd.api.types.is_numeric_dtype(raw[i])
         for i in items]
if not all(kinds):
    raise SystemExit(
        "An item holds text. Store answers as numbers.")
if ((raw < lowest) | (raw > highest)).any().any():
    raise SystemExit(
        "An answer lies outside of the scale.")
raw = raw[raw.notna().any(axis=1)]

# 3 Analyze
scored = raw.copy()
for i in turned:
    scored[i] = lowest + highest - raw[i]
full = scored.dropna()
k = len(items)
total = full.sum(axis=1)
alpha = k / (k - 1) * (1 - full.var().sum() / total.var())
rows = {}
for i in items:
    others = full.drop(columns=i)
    rest = others.sum(axis=1)
    rows[f"{i} mean"] = full[i].mean()
    rows[f"{i} sd"] = full[i].std()
    rows[f"{i} with the rest"] = full[i].corr(rest)
    rows[f"alpha without {i}"] = (
        (k - 1) / (k - 2)
        * (1 - others.var().sum() / rest.var()))
enough = scored.notna().sum(axis=1) >= needed
score = scored[enough].mean(axis=1)
same = raw.dropna().nunique(axis=1) == 1

# 4 Report
print("turned items:", ", ".join(turned))
result = {
    "people with answers": len(raw),
    "all items answered": len(full),
    "missing answers": raw.isna().sum().sum(),
    "same answer to every item": same.sum(),
    **rows,
    "alpha": alpha,
    "people with a score": enough.sum(),
    "score mean": score.mean(),
    "score sd": score.std(),
}
for label, value in result.items():
    print(f"{label}: {value:.6g}")
