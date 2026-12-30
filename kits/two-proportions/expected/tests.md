# Tests of the scripts

Written by `bank.py test`. Each script ran in an empty folder with only the file named.

| File | Expected | Result |
|---|---|---|
| the example, usual teaching and practice with feedback | `answers.csv` | Python passed, R passed |
| one of four and three of four, checked by hand (z squared is 2), and one missing | `answers-tiny.csv` | Python passed, R passed |
| the answers written as 1 and 0 | `answers-numbers.csv` | Python passed, R passed |
| three different answers | stops: "More than two answers: use the entry chi-square." | Python passed, R passed |
| everybody gave the same answer | stops: "Everybody gave the same answer." | Python passed, R passed |
| an answer that is not in the file | stops: "The answer in the settings is not in the data." | Python passed, R passed |
| a group that is not in the file | stops: "A group in the settings is not in the data." | Python passed, R passed |
| a column that is not in the file | stops: "A column in the settings is not in the file." | Python passed, R passed |
