# 1 Settings
file = "study.csv"
outcome = "posttest"
group = "method"
reference = "usual"
numbers = "pretest"
same_rows_as = ""

# 2 Read and check
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm

data = pd.read_csv(file, keep_default_na=False,
                   na_values=["", "NA"], dtype={group: str})
use = [n.strip() for n in numbers.split(",") if n.strip()]
more = [n.strip() for n in same_rows_as.split(",")
        if n.strip()]
if not {outcome, group, *use, *more} <= set(data.columns):
    raise SystemExit(
        "A column in the settings is not in the file.")
if "id" in data.columns and data["id"].duplicated().any():
    raise SystemExit(
        "An id appears twice. Are these repeated scores?")
for name in [outcome] + use:
    if not pd.api.types.is_numeric_dtype(data[name]):
        raise SystemExit(
            "This column holds text. Clean it first: "
            + name)
full = data.dropna(subset=[outcome, group] + use + more)
found = sorted(full[group].unique())
if reference not in found:
    raise SystemExit(
        "The reference group is not in the data.")
names = [reference] + [g for g in found if g != reference]
n = [(full[group] == g).sum() for g in names]
if len(names) < 2 or min(n) < 3:
    raise SystemExit(
        "At least two groups with three rows are needed.")

# 3 Analyze
y = full[outcome]
x = pd.DataFrame({"intercept": 1.0}, index=full.index)
for g in names[1:]:
    member = full[group] == g
    x[g + " against " + reference] = member * 1.0
for name in use:
    x[name] = full[name]
if np.linalg.matrix_rank(x) < x.shape[1]:
    raise SystemExit("One predictor repeats the others.")
model = sm.OLS(y, x).fit()
ends = model.conf_int(0.05)
no_groups = sm.OLS(y, x[["intercept"] + use]).fit()
groups_f = model.compare_f_test(no_groups)
adjusted = []
for i in range(len(names)):
    at = x.mean()
    at.iloc[1:len(names)] = 0
    if i > 0:
        at.iloc[i] = 1
    adjusted.append((at * model.params).sum())
cook = model.get_influence().cooks_distance[0]
plt.scatter(model.fittedvalues, model.resid, alpha=0.5)
plt.axhline(0)
plt.xlabel("predicted " + outcome)
plt.ylabel("residual")
plt.savefig("residuals.png")

# 4 Report
print("outcome:", outcome)
for i, name in enumerate(x.columns):
    if i > 0:
        print(f"predictor {i}: {name}")
result = {
    "rows in the file": len(data),
    "rows left out": len(data) - len(full),
    "n": len(full),
}
for i, name in enumerate(x.columns):
    result[f"b {i}"] = model.params[name]
    result[f"standard error {i}"] = model.bse[name]
    result[f"95% lower {i}"] = ends.loc[name, 0]
    result[f"95% upper {i}"] = ends.loc[name, 1]
    result[f"t {i}"] = model.tvalues[name]
    result[f"p {i}"] = model.pvalues[name]
result["df"] = model.df_resid
result["R squared"] = model.rsquared
result["adjusted R squared"] = model.rsquared_adj
result["typical residual"] = model.mse_resid ** 0.5
result["F for the groups"] = groups_f[0]
result["df for the groups"] = groups_f[2]
result["p for the groups"] = groups_f[1]
for label, value in result.items():
    print(f"{label}: {value:.6g}")
for g, size, mean in zip(names, n, adjusted):
    print(f"n of {g}: {size}")
    print(f"adjusted mean of {g}: {mean:.6g}")
for name in use:
    rest = sm.OLS(x[name], x.drop(columns=name)).fit()
    print(f"VIF of {name}: {1 / (1 - rest.rsquared):.6g}")
if len(use) > 0:
    own = x.copy()
    for g in x.columns[1:len(names)]:
        for name in use:
            own[g + name] = x[g] * x[name]
    slopes = sm.OLS(y, own).fit().compare_f_test(model)
    print(f"F for different slopes: {slopes[0]:.6g}")
    print(f"p for different slopes: {slopes[1]:.6g}")
print(f"largest Cook's distance: {cook.max():.6g}")
