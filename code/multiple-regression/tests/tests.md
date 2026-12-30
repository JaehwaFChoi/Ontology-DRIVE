# Tests of the scripts

Written by `bank.py test`. Each script ran in an empty folder with only the file named.

| File | Expected | Result |
|---|---|---|
| the example, method and pretest | `answers.csv` | Python passed, R passed |
| method alone | `answers-method-alone.csv` | Python passed, R passed |
| another reference group | `answers-other-reference.csv` | Python passed, R passed |
| practice minutes added | `answers-minutes-added.csv` | Python passed, R passed |
| the example with the people of the model with practice minutes | `answers-same-people.csv` | Python passed, R passed |
| six people, and one missing | `answers-tiny.csv` | Python passed, R passed |
| groups that are named 1, 2 and 3 | `answers-numbers-as-groups.csv` | Python passed, R passed |
| one predictor is a copy of another | stops: "One predictor repeats the others." | Python passed, R passed |
| a reference group that is not in the file | stops: "The reference group is not in the data." | Python passed, R passed |
| a column that is not in the file | stops: "A column in the settings is not in the file." | Python passed, R passed |
| the same people twice | stops: "An id appears twice." | Python passed, R passed |
| text in a column of numbers | stops: "This column holds text. Clean it first: before" | Python passed, R passed |
| a group with one person | stops: "At least two groups with three rows are needed." | Python passed, R passed |
| the file before it was cleaned | stops: "An id appears twice." | Python passed, R passed |
