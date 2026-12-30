# 1 Settings
file = "study.csv"
person = "id"
occasions = "pretest, posttest, followup"
group = "method"  # to count who is missing; none: ""

# 2 Read and check
import numpy as np
import pandas as pd
from scipy import stats

data = pd.read_csv(file, dtype={group: str})
names = [name.strip() for name in occasions.split(",")]
needed = [person] + names + [g for g in [group] if g != ""]
if not set(needed) <= set(data.columns):
    raise SystemExit(
        "A column in the settings is not in the file.")
if data[person].duplicated().any():
    raise SystemExit(
        "A person has more than one row. "
        "Make one row for each person first.")
for name in names:
    if not pd.api.types.is_numeric_dtype(data[name]):
        raise SystemExit(
            "An occasion holds text. Clean it first.")
if len(names) < 3:
    raise SystemExit(
        "Two occasions: use the entry paired-means.")
wide = data.dropna(subset=names)
out = data[data[names].isna().any(axis=1)]
if len(wide) <= len(names):
    raise SystemExit("Too few people have every score.")

# 3 Analyze
# the long table: one row for each score
long = wide.melt(id_vars=person, value_vars=names,
                 var_name="occasion", value_name="score")
n, k = len(wide), len(names)
y = wide[names].to_numpy(dtype=float)
grand = y.mean()
ss_people = k * ((y.mean(axis=1) - grand)**2).sum()
ss_time = n * ((y.mean(axis=0) - grand)**2).sum()
ss_error = ((y - grand)**2).sum() - ss_people - ss_time
df_time = k - 1
df_error = (k - 1) * (n - 1)
f = (ss_time / df_time) / (ss_error / df_error)
p = stats.f.sf(f, df_time, df_error)
partial = ss_time / (ss_time + ss_error)
# what is left when people and occasions are taken out
rest = (y - y.mean(axis=1, keepdims=True)
        - y.mean(axis=0) + grand)
s = rest.T @ rest
gg = np.trace(s)**2 / (df_time * (s**2).sum())
hf = ((n * df_time * gg - 2)
      / (df_time * (n - 1 - df_time * gg)))
hf = min(1, hf)
gg_p = stats.f.sf(f, df_time * gg, df_error * gg)
hf_p = stats.f.sf(f, df_time * hf, df_error * hf)

# 4 Report
for i in range(k):
    print(f"occasion {i + 1}: {names[i]}")
result = {
    "people in the file": len(data),
    "people with every score": n,
    "people left out": len(out),
    "rows in the long table": len(long),
    "people in the long table": long[person].nunique()}
for i in range(k):
    result[f"mean {i + 1}"] = y[:, i].mean()
    result[f"sd {i + 1}"] = y[:, i].std(ddof=1)
result.update({
    "SS occasions": ss_time, "SS people": ss_people,
    "SS error": ss_error, "df occasions": df_time,
    "df error": df_error, "F": f,
    "p without correction": p,
    "Greenhouse-Geisser epsilon": gg,
    "df occasions (GG)": df_time * gg,
    "df error (GG)": df_error * gg, "p (GG)": gg_p,
    "Huynh-Feldt epsilon": hf, "p (HF)": hf_p,
    "partial eta squared": partial})
pairs = k * (k - 1) / 2
for i in range(k):
    for j in range(i + 1, k):
        pair = f"({j + 1} - {i + 1})"
        test = stats.ttest_rel(y[:, j], y[:, i])
        ends = test.confidence_interval(1 - 0.05 / pairs)
        result["change " + pair] = (y[:, j]
                                    - y[:, i]).mean()
        result["Bonferroni lower " + pair] = ends.low
        result["Bonferroni upper " + pair] = ends.high
        result["t " + pair] = test.statistic
        result["Bonferroni p " + pair] = min(
            1, pairs * test.pvalue)
for i in range(k):
    there = out[names[i]].dropna()
    result[f"left out, with score {i + 1}"] = len(there)
    if len(there) > 0:
        result[f"left out, mean {i + 1}"] = there.mean()
for label, value in result.items():
    print(f"{label}: {value:.6g}")
if group != "":
    for name in sorted(data[group].dropna().unique()):
        there = wide[wide[group] == name]
        print(f"{name}, with every score: {len(there)}")
        print(f"{name}, left out: "
              f"{(out[group] == name).sum()}")
        for i in range(k):
            print(f"{name}, mean {i + 1}: "
                  f"{there[names[i]].mean():.6g}")
