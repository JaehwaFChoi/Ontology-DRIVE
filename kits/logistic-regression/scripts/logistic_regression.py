# 1 Settings
file = "study.csv"
outcome = "passed"
event = "yes"
group = "method"
reference = "usual"
numbers = "pretest"
predict_at = "12"

# 2 Read and check
import warnings

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

data = pd.read_csv(file, keep_default_na=False,
                   na_values=["", "NA"],
                   dtype={group: str, outcome: str})
use = [n.strip() for n in numbers.split(",") if n.strip()]
at = [float(v) for v in predict_at.split(",") if v.strip()]
if not {outcome, group, *use} <= set(data.columns):
    raise SystemExit(
        "A column in the settings is not in the file.")
if len(at) != len(use):
    raise SystemExit("Give predict_at one value for each "
                     "column in numbers.")
if "id" in data.columns and data["id"].duplicated().any():
    raise SystemExit(
        "An id appears twice. Are these repeated scores?")
for name in use:
    if not pd.api.types.is_numeric_dtype(data[name]):
        raise SystemExit(
            "This column holds text. Clean it first: "
            + name)
full = data.dropna(subset=[outcome, group] + use)
if full[outcome].nunique() != 2:
    raise SystemExit("The outcome must have two values.")
if event not in full[outcome].unique():
    raise SystemExit(
        "The event is not in the outcome column.")
found = sorted(full[group].unique())
if reference not in found:
    raise SystemExit(
        "The reference group is not in the data.")
names = [reference] + [g for g in found if g != reference]
y = (full[outcome] == event) * 1.0
share = [y[full[group] == g].mean() for g in names]
if min(share) == 0 or max(share) == 1:
    raise SystemExit("In one group everybody has the same "
                     "outcome.")

# 3 Analyze
x = pd.DataFrame({"intercept": 1.0}, index=full.index)
for g in names[1:]:
    member = full[group] == g
    x[g + " against " + reference] = member * 1.0
for name in use:
    x[name] = full[name]
if np.linalg.matrix_rank(x) < x.shape[1]:
    raise SystemExit("One predictor repeats the others.")
warnings.simplefilter("ignore")
model = sm.GLM(y, x, family=sm.families.Binomial())
model = model.fit(tol=1e-12, maxiter=100)
if model.deviance < 0.001:
    raise SystemExit("The predictors tell the two outcomes "
                     "apart without error.")
if not model.converged:
    raise SystemExit("The model did not converge.")
fitted = model.fittedvalues
if fitted.min() < 1e-8 or fitted.max() > 1 - 1e-8:
    raise SystemExit("For some people the probability is "
                     "0 or 1. Look for a value that "
                     "decides the outcome.")
ends = model.conf_int(0.05)
chi2 = model.null_deviance - model.deviance
k = x.shape[1] - 1
rarer = min(y.sum(), len(y) - y.sum())
chances = []
for g in names:
    row = [1.0] + [(g == o) * 1.0 for o in names[1:]] + at
    log_odds = (np.array(row) * model.params).sum()
    chances.append(1 / (1 + np.exp(-log_odds)))

# 4 Report
print("outcome:", outcome)
print("event:", event)
for i, name in enumerate(x.columns):
    if i > 0:
        print(f"predictor {i}: {name}")
result = {
    "rows in the file": len(data),
    "rows left out": len(data) - len(full),
    "n": len(full),
    "n with the event": y.sum(),
    "rarer outcome for each predictor": rarer / k,
}
for i, name in enumerate(x.columns):
    result[f"b {i}"] = model.params[name]
    result[f"standard error {i}"] = model.bse[name]
    result[f"z {i}"] = model.tvalues[name]
    result[f"p {i}"] = model.pvalues[name]
    if i > 0:
        odds = np.exp([model.params[name], *ends.loc[name]])
        result[f"odds ratio {i}"] = odds[0]
        result[f"95% lower {i}"] = odds[1]
        result[f"95% upper {i}"] = odds[2]
result["chi-square of the model"] = chi2
result["df of the model"] = k
result["p of the model"] = stats.chi2.sf(chi2, k)
result["McFadden R squared"] = chi2 / model.null_deviance
for label, value in result.items():
    print(f"{label}: {value:.6g}")
for name, value in zip(use, at):
    print(f"predict at, {name}: {value:.6g}")
for g, part, chance in zip(names, share, chances):
    print(f"observed share of {g}: {part:.6g}")
    print(f"predicted probability of {g}: {chance:.6g}")
