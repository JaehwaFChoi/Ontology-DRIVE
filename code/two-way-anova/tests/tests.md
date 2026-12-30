# Tests of the scripts

Written by `bank.py test`. Each script ran in an empty folder with only the file named.

| File | Expected | Result |
|---|---|---|
| the example, three ways of teaching and three grades | `answers.csv` | Python passed, R passed |
| eight values that can be checked by hand (the three F are 16, 9 and 4) | `answers-tiny.csv` | Python passed, R passed |
| the two factors in the other order | `answers-other-order.csv` | Python passed, R passed |
| a grade that is not in the settings | stops: "The groups in the file are not those in order." | Python passed, R passed |
| a column that is not in the file | stops: "A column in the settings is not in the file." | Python passed, R passed |
| text in the outcome column | stops: "The outcome column holds text." | Python passed, R passed |
| a cell with one value | stops: "Each cell needs at least two values." | Python passed, R passed |
| the file before it was cleaned | stops: "An id appears twice." | Python passed, R passed |
