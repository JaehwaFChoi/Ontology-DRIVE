# Tests of the scripts

Written by `bank.py test`. Each script ran in an empty folder with only the file named.

| File | Expected | Result |
|---|---|---|
| the example, usual teaching and practice with feedback | `answers.csv` | Python passed, R passed |
| six values that can be checked by hand, and one missing | `answers-tiny.csv` | Python passed, R passed |
| a group name that is not in the file | stops: "A group in the settings is not in the data." | Python passed, R passed |
| a column that is not in the file | stops: "A column in the settings is not in the file." | Python passed, R passed |
| the same people twice | stops: "An id appears twice." | Python passed, R passed |
| text in the outcome column | stops: "The outcome column holds text." | Python passed, R passed |
| a group with one value | stops: "Each group needs at least two values." | Python passed, R passed |
| no spread in either group | stops: "The values in each group are all the same." | Python passed, R passed |
| the file before it was cleaned | stops: "An id appears twice." | Python passed, R passed |
