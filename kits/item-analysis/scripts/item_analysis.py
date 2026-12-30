# 1 Settings
file = "test_answers.csv"
column = "time"
rows = "posttest"
key_file = "test_items.csv"
key_column = "key_B"
options = "ABCD"
share = 0.27

# 2 Read and check
import numpy as np
import pandas as pd

data = pd.read_csv(file, dtype=str)
plan = pd.read_csv(key_file, dtype=str)
if not {"item", key_column} <= set(plan.columns):
    raise SystemExit("The key file needs the columns "
                     "item and " + key_column + ".")
if column != "":
    if column not in data.columns:
        raise SystemExit(
            "A column in the settings is not in the file.")
    data = data[data[column] == rows]
if len(data) < 10:
    raise SystemExit("There are fewer than 10 students.")
if "id" in data.columns and data["id"].duplicated().any():
    raise SystemExit(
        "An id appears twice. Choose one test at a time.")
items = plan["item"].to_list()
if not set(items) <= set(data.columns):
    raise SystemExit(
        "An item of the key is not in the file.")
if len(items) < 3:
    raise SystemExit("There are fewer than 3 items.")
key = plan[key_column].to_list()
if not set(key) <= set(options):
    raise SystemExit("A key is not one of the options.")
answers = data[items]
if not answers.isin([*options, np.nan]).all(axis=None):
    raise SystemExit("An answer is not one of the options.")

# 3 Analyze
right = (answers == key).astype(int)
total = right.sum(axis=1)
n, k = len(right), len(items)
# High and low group: a share of the students at each end,
# and everyone who has the same total as the last of them.
size = int(share * n + 0.5)
ranked = total.sort_values()
high = right[total >= ranked.iloc[n - size]]
low = right[total <= ranked.iloc[size - 1]]
table = pd.DataFrame({"item": items, "key": key})
table["difficulty"] = right.mean().to_list()
table["discrimination"] = list(high.mean() - low.mean())
table["rest correlation"] = [
    right[i].corr(total - right[i])
    if right[i].nunique() > 1 else np.nan for i in items]
spread = right.var()
alpha = k / (k - 1) * (1 - spread.sum() / total.var())
table["alpha without"] = [
    (k - 1) / (k - 2) * (1 - (spread.sum() - spread[i])
                         / (total - right[i]).var())
    for i in items]
counts = []
for item, correct in zip(items, key):
    for option in options:
        chose = answers[item] == option
        counts.append([
            item, option,
            "key" if option == correct else "",
            chose.sum(), chose.mean(),
            chose[high.index].mean(),
            chose[low.index].mean()])
counts = pd.DataFrame(counts, columns=[
    "item", "option", "key", "n", "all", "high", "low"])
wrong = counts[counts["key"] == ""]
names = counts["item"] + " " + counts["option"]

# 4 Report
table.to_csv("item_table.csv", index=False)
counts.to_csv("option_table.csv", index=False)
print("students:", n)
print("items:", k)
print("answers left blank:", answers.isna().sum().sum())
print(f"mean score: {total.mean():.6g}")
print(f"sd of scores: {total.std():.6g}")
print(f"alpha: {alpha:.6g}")
error = total.std() * np.sqrt(1 - alpha)
print(f"standard error of measurement: {error:.6g}")
print("high group, students:", len(high))
print("low group, students:", len(low))
for label in table.columns[2:]:
    for i in range(k):
        value = f"{table[label][i]:.6g}"
        value = "none" if value == "nan" else value
        print(f"{label} {i + 1}: {value}")
weak = table["rest correlation"] < 0.2
print("items with a rest correlation below 0.2:",
      ", ".join(table["item"][weak]) or "none")
rare = wrong.index[wrong["all"] < 0.05]
print("wrong options chosen by fewer than 5 in 100:",
      ", ".join(names[rare]) or "none")
odd = wrong.index[wrong["high"] > wrong["low"]]
print("wrong options the high group chose more often:",
      ", ".join(names[odd]) or "none")
