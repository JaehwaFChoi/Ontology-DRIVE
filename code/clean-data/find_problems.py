# 1 Settings
file = "study_raw.csv"
rules_file = "rules.csv"
id_column = "id"
save_as = "problems.csv"

# 2 Read and check
import pandas as pd

as_text = {"dtype": str, "keep_default_na": False}
data = pd.read_csv(file, **as_text)
rules = pd.read_csv(rules_file, **as_text)
if id_column not in data.columns:
    raise SystemExit("The id column is not in the file.")
if set(rules["column"]) != set(data.columns):
    raise SystemExit(
        "The rules and the file have different columns.")
if (data[id_column].str.strip() == "").any():
    raise SystemExit("A row has no id.")

# 3 Analyze
again = data[id_column].duplicated()
copy = data.duplicated()
found = []
for i in data.index:
    row = data.loc[i]
    problems = []
    if again[i]:
        same = "a copy" if copy[i] else "the same id"
        problems.append(["(row)", same, "id seen before"])
    for r in rules.to_dict("records"):
        value = row[r["column"]]
        if value == "" or r["kind"] == "id":
            continue
        problem = ""
        if r["kind"] == "name":
            if value not in r["allowed"].split("|"):
                problem = "name not in the rules"
        else:
            number = pd.to_numeric(value, errors="coerce")
            if pd.isna(number):
                problem = "text in a number column"
            elif r["low"] and number < float(r["low"]):
                problem = "below the lowest value"
            elif r["high"] and number > float(r["high"]):
                problem = "above the highest value"
        if problem:
            problems.append([r["column"], value, problem])
    for p in problems:
        found.append([i + 2, row[id_column], *p, "", ""])
problems = pd.DataFrame(found, columns=[
    "line", "id", "column", "old", "problem", "new",
    "reason"])
problems.to_csv(save_as, index=False)

# 4 Report
print("rows:", len(data))
print("different ids:", data[id_column].nunique())
print("rows with an id seen before:", again.sum())
print("rows that are full copies:", copy.sum())
for kind in ["name not in the rules",
             "text in a number column",
             "below the lowest value",
             "above the highest value"]:
    count = (problems["problem"] == kind).sum()
    print(kind + ":", count)
print("empty cells:", (data == "").sum().sum())
print("lines in the list of problems:", len(problems))
