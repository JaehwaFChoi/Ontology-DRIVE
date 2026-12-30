# 1 Settings
difference = 2
sd = 4
alpha = 0.05
power = 0.80
loss = 0.20

# 2 Read and check
from math import ceil, sqrt

from scipy.stats import norm, t
from statsmodels.stats.power import TTestIndPower

if difference == 0:
    raise SystemExit("difference is 0. Name the smallest "
                     "difference that would matter.")
if sd <= 0:
    raise SystemExit("sd must be above 0.")
if not 0 < alpha < power < 1:
    raise SystemExit("alpha and power must lie between "
                     "0 and 1, and power above alpha.")
if not 0 <= loss < 1:
    raise SystemExit("loss is a share: 0.20 means that "
                     "one in five has no score.")

# 3 Analyze
d = abs(difference) / sd
z = norm.ppf(1 - alpha / 2)
quick = 2 * ((z + norm.ppf(power)) / d)**2 + z**2 / 4
quick = ceil(round(quick, 6))
test = TTestIndPower()
n = max(quick - 5, 2)
while test.power(d, n, alpha) < power:
    n = n + 1
chance = test.power(d, n, alpha)
invite = ceil(round(n / (1 - loss), 6))
half = t.ppf(1 - alpha / 2, 2 * n - 2) * sd * sqrt(2 / n)

# 4 Report
print(f"difference in standard deviations: {d:.6g}")
print(f"n per group, quick formula: {quick}")
print(f"n per group: {n}")
print(f"n in all: {2 * n}")
print(f"chance of a significant result: {chance:.6g}")
print(f"half-width of the interval: {half:.6g}")
print(f"to invite per group: {invite}")
print(f"to invite in all: {2 * invite}")
