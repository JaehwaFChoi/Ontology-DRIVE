# Tests of the scripts

Written by `bank.py test`. Each script ran in an empty folder with only the file named.

| File | Expected | Result |
|---|---|---|
| the example, usual teaching and practice with feedback | `answers.csv` | Python passed, R passed |
| eight people that can be checked by hand | `answers-tiny.csv` | Python passed, R passed |
| the outcome is complete | stops: "No value of the outcome is missing." | Python passed, R passed |
| text in the outcome column | stops: "A number column holds text." | Python passed, R passed |
| a group with one value | stops: "Each group needs at least two values." | Python passed, R passed |
| a group name that is not in the file | stops: "A group in the settings is not in the data." | Python passed, R passed |
| the file before it was cleaned | stops: "An id appears twice." | Python passed, R passed |
