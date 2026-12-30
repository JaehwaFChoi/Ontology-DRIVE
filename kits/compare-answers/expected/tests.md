# Tests of the scripts

Written by `bank.py test`. Each script ran in an empty folder with only the file named.

| File | Expected | Result |
|---|---|---|
| three made-up answers beside the tested code of two-means | `answers.csv` | Python passed, R passed |
| rounding, small numbers written in two ways, a typeset minus sign, words | `answers-small.csv` | Python passed, R passed |
| a label that stands there twice | stops: "A label appears twice." | Python passed, R passed |
| an empty cell in the key | stops: "The key has an empty cell." | Python passed, R passed |
| a key that is not in the file | stops: "The file needs a column label and the column named in key." | Python passed, R passed |
| no answer beside the key | stops: "There is no answer to compare." | Python passed, R passed |
