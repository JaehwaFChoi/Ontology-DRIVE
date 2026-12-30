# Tests of the scripts

Written by `bank.py test`. Each script ran in an empty folder with only the file named.

| File | Expected | Result |
|---|---|---|
| the example, practice minutes and posttest | `answers.csv` | Python passed, R passed |
| five points that can be checked by hand, and one missing | `answers-tiny.csv` | Python passed, R passed |
| a perfect curve, for which a straight line is wrong | `answers-curve.csv` | Python passed, R passed |
| a column that is not in the file | stops: "A column in the settings is not in the file." | Python passed, R passed |
| the same people twice | stops: "An id appears twice." | Python passed, R passed |
| text in a column of numbers | stops: "This column holds text. Clean it first: y" | Python passed, R passed |
| only three complete rows | stops: "At least four complete rows are needed." | Python passed, R passed |
| one column without any spread | stops: "All values in one column are the same." | Python passed, R passed |
| the file before it was cleaned | stops: "An id appears twice." | Python passed, R passed |
| a prediction outside the data | stops: "predict_at is outside the data." | Python passed, R passed |
| predictor and outcome exchanged | `answers-exchanged.csv` | Python passed, R passed |
