# Tests of the scripts

Written by `bank.py test`. Each script ran in an empty folder with only the file named.

| File | Expected | Result |
|---|---|---|
| the study, pretest | `answers.csv` | Python passed, R passed |
| another file and another column, one empty cell | `small.csv` | Python passed, R passed |
| a column name that is not in the file | stops: "There is no column named Pretest" | Python passed, R passed |
| a word in a column of numbers | stops: "The column score holds text, such as absent" | Python passed, R passed |
| a column without a value | stops: "The column score is empty" | Python passed, R passed |
