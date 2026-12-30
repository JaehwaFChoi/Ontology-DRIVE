# Tests of the scripts

Written by `bank.py test`. Each script ran in an empty folder with only the file named.

| File | Expected | Result |
|---|---|---|
| the plan of the graph-reading study | `answers.csv` | Python passed, R passed |
| a small difference | `small-difference.csv` | Python passed, R passed |
| a very large difference | `large-difference.csv` | Python passed, R passed |
| stricter settings | `strict.csv` | Python passed, R passed |
| no difference named | stops: "difference is 0" | Python passed, R passed |
| a standard deviation of zero | stops: "sd must be above 0" | Python passed, R passed |
| power typed as a percentage | stops: "alpha and power must lie between" | Python passed, R passed |
| loss typed as a percentage | stops: "loss is a share" | Python passed, R passed |
