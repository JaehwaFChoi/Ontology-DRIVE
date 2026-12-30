# Tests of the scripts

Written by `bank.py test`. Each script ran in an empty folder with only the file named.

| File | Expected | Result |
|---|---|---|
| the example, three ways of teaching | `answers.csv` | Python passed, R passed |
| nine values that can be checked by hand (F is 21), and one missing | `answers-tiny.csv` | Python passed, R passed |
| groups named 1, 2 and 3, and no planned comparison | `answers-numbers.csv` | Python passed, R passed |
| a group name that is spelled in another way | stops: "The groups in the file are not those in order." | Python passed, R passed |
| only two of the three groups named | stops: "The groups in the file are not those in order." | Python passed, R passed |
| a planned group that does not exist | stops: "The planned groups are not in order." | Python passed, R passed |
| a column that is not in the file | stops: "A column in the settings is not in the file." | Python passed, R passed |
| the same people in every group | stops: "An id appears twice." | Python passed, R passed |
| text in the outcome column | stops: "The outcome column holds text." | Python passed, R passed |
| a group with one value | stops: "Each group needs at least two values." | Python passed, R passed |
| no spread in any group | stops: "The values in each group are all the same." | Python passed, R passed |
| the file before it was cleaned | stops: "An id appears twice." | Python passed, R passed |
