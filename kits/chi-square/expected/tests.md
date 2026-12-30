# Tests of the scripts

Written by `bank.py test`. Each script ran in an empty folder with only the file named.

| File | Expected | Result |
|---|---|---|
| the example, three ways of teaching and the pass mark | `answers.csv` | Python passed, R passed |
| a table of 10, 10, 15 and 5, checked by hand (chi-square is 2.67), and one missing | `answers-tiny.csv` | Python passed, R passed |
| a category written as a number, five by three | `answers-small-counts.csv` | Python passed, R passed |
| a category that is spelled in another way | stops: "The categories in the file differ from order." | Python passed, R passed |
| a column that is not in the file | stops: "A column in the settings is not in the file." | Python passed, R passed |
| a person who is counted twice | stops: "An id appears twice." | Python passed, R passed |
