# 1 Settings
file = "study.csv"
outcome = "posttest"
group = "method"
highest = 20
start = 7

# 2 Read and check
import pandas as pd

data = pd.read_csv(file, dtype=str, keep_default_na=False)
if not {outcome, group} <= set(data.columns):
    raise SystemExit(
        "A column in the settings is not in the file.")
names = sorted(set(data[group]) - {""})
if len(names) < 2:
    raise SystemExit("The file needs at least two groups.")
score = pd.to_numeric(data[outcome], errors="coerce")
if (score.isna() & (data[outcome] != "")).any():
    raise SystemExit(
        "The outcome column holds text. Clean it first.")
if score.min() < 0 or score.max() > highest:
    raise SystemExit(
        "A score is outside 0 to the highest score.")
usable = score.notna() & (data[group] != "")
usable = list(data.index[usable])
empty = list(data.index[data[outcome] == ""])
if len(usable) < 20 or len(empty) == 0:
    raise SystemExit("The file needs 20 scores and "
                     "an empty cell in the outcome.")

# 3 Analyze
x = start
rows = []
while len(rows) < 7:
    x = x * 16807 % 2147483647
    row = usable[x % len(usable)]
    if row not in rows:
        rows.append(row)
x = x * 16807 % 2147483647
rows.append(empty[x % len(empty)])
old = [score[r] for r in rows]
name = data[group]
others = [n for n in names if n != name[rows[5]]]
within = highest - old[4]
if within == old[4]:
    within = within - 1
plan = [
    ("a group name without its last letter", group,
     name[rows[0]][:-1]),
    ("a score above the highest score", outcome,
     f"{old[1] + highest + 1:g}"),
    ("999 typed over a score", outcome, "999"),
    ("a word after the score", outcome,
     data[outcome][rows[3]] + " points"),
    ("another possible score", outcome, f"{within:g}"),
    ("another group", group, others[0]),
    ("the whole row twice", "(row)", "twice"),
    ("0 typed for an empty cell", outcome, "0"),
]
planted = data.copy()
kept = []
for r, (what, column, new) in zip(rows, plan):
    was = "once"
    if column != "(row)":
        was = data.loc[r, column]
        planted.loc[r, column] = new
    kept.append((r, column, was, new, what))
planted = pd.concat([planted, planted.loc[[rows[6]]]])
planted = planted.sort_values(data.columns[0],
                              kind="stable")
hidden = pd.DataFrame(
    kept, columns=["line", "column", "was", "now", "what"])
hidden["line"] = [2 + list(planted.index).index(r)
                  for r in hidden["line"]]
planted.to_csv("planted.csv", index=False)
hidden.to_csv("planted_key.csv", index=False)

# 4 Report
print("rows before:", len(data))
print("rows after:", len(planted))
print("errors planted:", len(hidden))
print("check number:",
      sum(k * v for k, v in enumerate(hidden["line"], 1)))
print("look for the errors in: planted.csv")
print("open only afterwards: planted_key.csv")
