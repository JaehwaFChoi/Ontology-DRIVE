# Tests of the scripts

Written by `bank.py test`. Each script ran in an empty folder with only the file named.

| File | Expected | Result |
|---|---|---|
| the example for groups, one statement of the questionnaire | `answers.csv` | Python passed, R passed |
| two groups only | `answers-two-groups.csv` | Python passed, R passed |
| the example for pairs, pretest and posttest | `answers-pairs.csv` | Python passed, R passed |
| a group that is not in the file | stops: "A group in the settings is not in the data." | Python passed, R passed |
| very small groups | stops: "Under 5 values in a group: use an exact test." | Python passed, R passed |
| a column that is not in the file | stops: "A column in the settings is not in the file." | Python passed, R passed |
