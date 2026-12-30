# 1 Settings
file = "study.csv"
outcome = "posttest"
factor_a = "method"
order_a = "usual, practice, feedback"
factor_b = "grade"
order_b = "9, 10, 11"

# 2 Read and check
import pandas as pd
from scipy import stats
from statsmodels.formula.api import ols
from statsmodels.stats.anova import anova_lm

# str: a grade such as 9 is a name here, not a number
data = pd.read_csv(file, dtype={factor_a: str,
                                factor_b: str})
if not {outcome, factor_a, factor_b} <= set(data.columns):
    raise SystemExit(
        "A column in the settings is not in the file.")
if "id" in data.columns and data["id"].duplicated().any():
    raise SystemExit(
        "An id appears twice. Are these repeated scores?")
if not pd.api.types.is_numeric_dtype(data[outcome]):
    raise SystemExit(
        "The outcome column holds text. Clean it first.")
names_a = [name.strip() for name in order_a.split(",")]
names_b = [name.strip() for name in order_b.split(",")]
found_a = sorted(data[factor_a].dropna().unique())
found_b = sorted(data[factor_b].dropna().unique())
print("groups of factor a:", ", ".join(found_a))
print("groups of factor b:", ", ".join(found_b))
if sorted(names_a) != found_a or sorted(names_b) != found_b:
    raise SystemExit(
        "The groups in the file are not those in order.")
used = pd.DataFrame({"y": data[outcome],
                     "a": data[factor_a],
                     "b": data[factor_b]}).dropna()
n = pd.crosstab(used["a"], used["b"])
n = n.reindex(index=names_a, columns=names_b, fill_value=0)
if n.min().min() < 2:
    raise SystemExit(
        "Each cell needs at least two values.")

# 3 Analyze
formula = "y ~ C(a, Sum) * C(b, Sum)"
model = ols(formula, data=used).fit()
type1 = anova_lm(model, typ=1)
type2 = anova_lm(model, typ=2)
type3 = anova_lm(model, typ=3).drop("Intercept")
ss = type2["sum_sq"].to_numpy()
df = type2["df"].to_numpy()
ms_within = ss[3] / df[3]
partial = ss[:3] / (ss[:3] + ss[3])
m = used.pivot_table(values="y", index="a", columns="b")
m = m.loc[names_a, names_b]
s = used.groupby(["a", "b"])["y"].std()

# 4 Report
print("factor a:", factor_a)
for i, name in enumerate(names_a, 1):
    print(f"a {i}: {name}")
print("factor b:", factor_b)
for i, name in enumerate(names_b, 1):
    print(f"b {i}: {name}")
print("sums of squares for a and b: type 2")
result = {"left out": len(data) - len(used)}
for i, a in enumerate(names_a, 1):
    for j, b in enumerate(names_b, 1):
        result[f"n a{i} b{j}"] = n.loc[a, b]
        result[f"mean a{i} b{j}"] = m.loc[a, b]
        result[f"sd a{i} b{j}"] = s[(a, b)]
for i, name in enumerate(["a", "b", "a by b"]):
    result["SS " + name] = ss[i]
    result["df " + name] = df[i]
    result["F " + name] = type2["F"].iloc[i]
    result["p " + name] = type2["PR(>F)"].iloc[i]
    result["partial eta squared " + name] = partial[i]
result["SS within"] = ss[3]
result["df within"] = df[3]
result["MS within"] = ms_within
for i, name in enumerate(["a", "b", "a by b"]):
    result[f"type 1 F {name}"] = type1["F"].iloc[i]
    result[f"type 3 F {name}"] = type3["F"].iloc[i]
# the effect of a inside each group of b
df_a = len(names_a) - 1
for j, b in enumerate(names_b, 1):
    middle = (n[b] * m[b]).sum() / n[b].sum()
    ss_a = (n[b] * (m[b] - middle)**2).sum()
    f = ss_a / df_a / ms_within
    result[f"F of a in b{j}"] = f
    result[f"p of a in b{j}"] = stats.f.sf(f, df_a, df[3])
for label, value in result.items():
    print(f"{label}: {value:.6g}")
