# 1 Settings
file = "study.csv"
columns = "method;grade;practice_minutes"

# 2 Read and check
import pandas as pd

data = pd.read_csv(file, dtype=str).fillna("(empty)")
names = columns.split(";")
for name in names:
    if name not in data.columns:
        raise SystemExit(
            f"There is no column named {name}. "
            f"The file has: {', '.join(data.columns)}")

# 3 Analyze
together = data[names].agg(" + ".join, axis=1)
group = together.map(together.value_counts())
alone = (group == 1).sum()
under_5 = (group < 5).sum()

# 4 Report
print(f"columns: {' + '.join(names)}")
print(f"people: {len(data)}")
print(f"combinations: {together.nunique()}")
print(f"smallest group: {group.min()}")
print(f"people alone: {alone}")
print(f"percent alone: {100 * alone / len(data):.6g}")
print(f"people in groups under 5: {under_5}")
