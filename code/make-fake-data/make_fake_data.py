# 1 Settings
file = "columns.csv"
rows = 12
start = 1
save_as = "fake.csv"

# 2 Read and check
import pandas as pd

plan = pd.read_csv(file, dtype=str)
if list(plan.columns) != ["column", "kind",
                          "values", "empty"]:
    raise SystemExit("The first line must be: "
                     "column,kind,values,empty")
if plan.isna().any().any():
    raise SystemExit("A cell of the list is empty.")
if plan["column"].duplicated().any():
    raise SystemExit("A column name appears twice.")
kinds = ["id", "group", "whole", "decimal"]
if not plan["kind"].isin(kinds).all():
    raise SystemExit(
        f"A kind must be one of: {', '.join(kinds)}")
for c in plan.index[plan["kind"].isin(kinds[2:])]:
    ends = plan["values"][c].split(";")
    if len(ends) != 2 or float(ends[0]) > float(ends[1]):
        raise SystemExit(
            f"Give {plan['column'][c]} two numbers, "
            "lowest;highest")

# 3 Analyze
number = start
table = []
for r in range(rows):
    line = []
    for c in range(len(plan)):
        # two draws between 0 and 1
        number = number * 16807 % 2147483647
        draw = number / 2147483647
        number = number * 16807 % 2147483647
        gap = number / 2147483647
        kind = plan["kind"][c]
        parts = plan["values"][c].split(";")
        if kind == "id":
            value = f"{parts[0]}{r + 1:03d}"
        elif kind == "group":
            value = parts[int(draw * len(parts))]
        elif kind == "whole":
            low, high = int(parts[0]), int(parts[1])
            value = str(low + int(draw * (high - low + 1)))
        else:
            low, high = float(parts[0]), float(parts[1])
            value = f"{low + draw * (high - low):.2f}"
        if gap < float(plan["empty"][c]):
            value = ""
        line.append(value)
    table.append(line)
fake = pd.DataFrame(table, columns=plan["column"])

# 4 Report
fake.to_csv(save_as, index=False)
print(f"saved as: {save_as}")
print(f"rows: {rows}")
print(f"columns: {len(plan)}")
print(f"empty cells: {(fake == '').sum().sum()}")
print("the rows, to copy:")
print(fake.to_csv(index=False).strip())
