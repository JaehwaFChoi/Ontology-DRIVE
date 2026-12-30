# 1 Settings
file = "study.csv"
outcome = "posttest"
predictor = "practice_minutes"
predict_at = 90

# 2 Read and check
import matplotlib.pyplot as plt
import pandas as pd
import statsmodels.api as sm

data = pd.read_csv(file, keep_default_na=False,
                   na_values=["", "NA"])
if not {outcome, predictor} <= set(data.columns):
    raise SystemExit(
        "A column in the settings is not in the file.")
if "id" in data.columns and data["id"].duplicated().any():
    raise SystemExit(
        "An id appears twice. Are these repeated scores?")
for name in [outcome, predictor]:
    if not pd.api.types.is_numeric_dtype(data[name]):
        raise SystemExit(
            "This column holds text. Clean it first: "
            + name)
both = data.dropna(subset=[outcome, predictor])
x, y = both[predictor], both[outcome]
if len(both) < 4:
    raise SystemExit(
        "At least four complete rows are needed.")
if x.nunique() == 1 or y.nunique() == 1:
    raise SystemExit(
        "All values in one column are the same.")
if predict_at < x.min() or predict_at > x.max():
    raise SystemExit("predict_at is outside the data.")

# 3 Analyze
line = sm.OLS(y, sm.add_constant(x)).fit()
b0, b1 = line.params
lower, upper = line.conf_int(0.05).loc[predictor]
new = pd.DataFrame({"const": [1], predictor: [predict_at]})
at = line.get_prediction(new).summary_frame(0.05).iloc[0]
cook = line.get_influence().cooks_distance[0]
i = cook.argmax()
x2, y2 = x.drop(x.index[i]), y.drop(y.index[i])
without = sm.OLS(y2, sm.add_constant(x2)).fit()
plt.scatter(line.fittedvalues, line.resid, alpha=0.5)
plt.axhline(0)
plt.xlabel("predicted " + outcome)
plt.ylabel("residual")
plt.savefig("residuals.png")

# 4 Report
print("outcome:", outcome)
print("predictor:", predictor)
result = {
    "rows in the file": len(data),
    "rows left out": len(data) - len(both),
    "n": len(both),
    "predictor smallest": x.min(),
    "predictor largest": x.max(),
    "outcome smallest": y.min(),
    "outcome largest": y.max(),
    "intercept": b0,
    "slope": b1,
    "standard error of the slope": line.bse.iloc[1],
    "95% lower": lower,
    "95% upper": upper,
    "t": line.tvalues.iloc[1],
    "df": line.df_resid,
    "p": line.pvalues.iloc[1],
    "r squared": line.rsquared,
    "typical residual": line.mse_resid ** 0.5,
    "predict at": predict_at,
    "prediction": at["mean"],
    "mean of such people, lower": at["mean_ci_lower"],
    "mean of such people, upper": at["mean_ci_upper"],
    "one such person, lower": at["obs_ci_lower"],
    "one such person, upper": at["obs_ci_upper"],
    "strongest pull, predictor value": x.iloc[i],
    "strongest pull, outcome value": y.iloc[i],
    "its Cook's distance": cook[i],
    "slope without it": without.params.iloc[1],
    "p without it": without.pvalues.iloc[1],
}
for label, value in result.items():
    print(f"{label}: {value:.6g}")
