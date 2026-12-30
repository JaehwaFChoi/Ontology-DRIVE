# Tests of the scripts

Written by `bank.py test`. Each script ran in an empty folder with only the file named.

| File | Expected | Result |
|---|---|---|
| the example, the posttest of the graph-reading study | `answers.csv` | Python passed, R passed |
| the example with another start, so that the errors stand elsewhere | `answers-other.csv` | Python passed, R passed |
| a small file with other columns and a highest score of 50 | `answers-small.csv` | Python passed, R passed |
| a file without an empty cell in the outcome | stops: "The file needs 20 scores and an empty cell in the outcome." | Python passed, R passed |
| a highest score that is too low | stops: "A score is outside 0 to the highest score." | Python passed, R passed |
| a column that is not in the file | stops: "A column in the settings is not in the file." | Python passed, R passed |
| a file that already has errors | stops: "The outcome column holds text. Clean it first." | Python passed, R passed |
