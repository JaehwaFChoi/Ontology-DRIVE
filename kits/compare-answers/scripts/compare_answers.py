# 1 Settings
file = "answers.csv"
key = "tested code"

# 2 Read and check
import re
import pandas as pd

data = pd.read_csv(file, dtype=str, keep_default_na=False)
if "label" not in data.columns or key not in data.columns:
    raise SystemExit("The file needs a column label "
                     "and the column named in key.")
if data["label"].duplicated().any():
    raise SystemExit("A label appears twice.")
if (data[key].str.strip() == "").any():
    raise SystemExit("The key has an empty cell.")
answers = [c for c in data.columns
           if c not in ("label", key)]
if len(answers) == 0:
    raise SystemExit("There is no answer to compare.")

# 3 Analyze
form = r"(<?)\s*([-+]?[0-9]*\.?([0-9]*))(?:e([-+]?[0-9]+))?"
status = {}
for a in answers:
    status[a] = []
    for x, y in zip(data[key], data[a]):
        x = x.strip().lower().replace("\u2212", "-")
        y = y.strip().lower().replace("\u2212", "-")
        mx = re.fullmatch(form, x)
        my = re.fullmatch(form, y)
        if y == "":
            status[a].append("missing")
        elif x == y:
            status[a].append("same")
        elif not mx or not my:
            status[a].append("different")
        else:
            power_x = int(mx[4] or 0)
            power_y = int(my[4] or 0)
            vx = float(mx[2]) * 10 ** power_x
            vy = float(my[2]) * 10 ** power_y
            step = max(10.0 ** (power_x - len(mx[3])),
                       10.0 ** (power_y - len(my[3])))
            if mx[1] and my[1]:
                good = vx == vy
            elif mx[1]:
                good = vy < vx
            elif my[1]:
                good = vx < vy
            else:
                good = abs(vx - vy) <= step * 0.500001
            word = "same" if good else "different"
            status[a].append(word)
table = pd.DataFrame(status)

# 4 Report
print("labels:", len(data))
print("answers:", len(answers))
for a in answers:
    for word in ["same", "different", "missing"]:
        print(f"{a}, {word}:", (table[a] == word).sum())
    wrong = data["label"][table[a] != "same"]
    first = wrong.iloc[0] if len(wrong) else "none"
    print(f"{a}, first difference:", first)
for i, label in enumerate(data["label"]):
    for a in answers:
        if table[a][i] == "different":
            print(f"{label}, {a}: {data[a][i].strip()}"
                  f" (key {data[key][i].strip()})")
