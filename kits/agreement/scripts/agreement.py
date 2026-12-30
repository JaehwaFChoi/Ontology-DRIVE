# 1 Settings
file = "two_coders.csv"
codebook = "codebook.csv"
first = "coder_a"
second = "coder_b"

# 2 Read and check
import numpy as np
import pandas as pd

data = pd.read_csv(file, dtype=str,
                   keep_default_na=False,
                   na_values=["", "NA"])
codes = list(pd.read_csv(codebook, dtype=str)["code"])
if not {"id", first, second} <= set(data.columns):
    raise SystemExit(
        "A column in the settings is not in the file.")
if data["id"].duplicated().any():
    raise SystemExit(
        "An id appears twice. Give each answer one row.")
used = pd.concat([data[first], data[second]]).dropna()
unknown = sorted(set(used) - set(codes))
if unknown:
    raise SystemExit("Not a code of the codebook: "
                     + ", ".join(unknown))
both = data.dropna(subset=[first, second])
a, b = both[first], both[second]
n = len(both)
if n < 2:
    raise SystemExit(
        "Fewer than two answers have both codes.")
if a.nunique() == 1 and set(a) == set(b):
    raise SystemExit(
        "Both used one and the same code. No kappa.")

# 3 Analyze
table = pd.crosstab(a, b).reindex(
    index=codes, columns=codes, fill_value=0)
p = table.to_numpy() / n
row, column = p.sum(axis=1), p.sum(axis=0)
agree = np.trace(p)
chance = (row * column).sum()
kappa = (agree - chance) / (1 - chance)
# standard error of kappa for a large number of answers
sums = np.add.outer(column, row)
part_1 = (np.diag(p) * (1 - (row + column)
                        * (1 - kappa)) ** 2).sum()
part_2 = (1 - kappa) ** 2 * (
    (p * sums ** 2).sum()
    - (np.diag(p) * (row + column) ** 2).sum())
part_3 = (kappa - chance * (1 - kappa)) ** 2
error = np.sqrt(max(part_1 + part_2 - part_3, 0) / n
                ) / (1 - chance)

# 4 Report
print("first:", first)
print("second:", second)
result = {
    "answers in the file": len(data),
    "answers with both codes": n,
    "answers with the same code": np.trace(table),
    "agreement": agree,
    "agreement by chance": chance,
    "kappa": kappa,
    "95% lower": kappa - 1.96 * error,
    "95% upper": min(kappa + 1.96 * error, 1),
}
for label, value in result.items():
    print(f"{label}: {value:.6g}")
for code in codes:
    n_1, n_2 = (a == code).sum(), (b == code).sum()
    same = table.loc[code, code]
    print(f"code {code}: first {n_1}, second {n_2}, "
          f"both {same}")
pairs = [(table.loc[x, y] + table.loc[y, x], x, y)
         for i, x in enumerate(codes) for y in codes[i+1:]]
most = max(m for m, x, y in pairs)
mixed = [f"{x} and {y}" for m, x, y in pairs if m == most]
if most > 0:
    print(f"mixed up most, {most} times: "
          + "; ".join(mixed))
