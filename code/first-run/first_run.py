# 1 Settings
file = "study.csv"
column = "pretest"

# 2 Read and check
import pandas as pd

data = pd.read_csv(file)
if column not in data.columns:
    raise SystemExit(
        f"There is no column named {column}. "
        f"The file has: {', '.join(data.columns)}")
values = data[column]
numbers = pd.to_numeric(values, errors="coerce")
text = values[values.notna() & numbers.isna()]
if len(text) > 0:
    raise SystemExit(
        f"The column {column} holds text, such as "
        f"{text.iloc[0]}. A mean needs numbers.")
if numbers.count() == 0:
    raise SystemExit(f"The column {column} is empty.")

# 3 Analyze
n = numbers.count()
missing = numbers.isna().sum()
mean = numbers.sum() / n

# 4 Report
print(f"column: {column}")
print(f"rows: {len(data)}")
print(f"missing: {missing}")
print(f"n: {n}")
print(f"smallest: {numbers.min():.6g}")
print(f"largest: {numbers.max():.6g}")
print(f"mean: {mean:.6g}")
