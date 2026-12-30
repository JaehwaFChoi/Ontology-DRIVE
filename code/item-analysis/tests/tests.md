# Tests of the scripts

Written by `bank.py test`. Each script ran in an empty folder with only the file named.

| File | Expected | Result |
|---|---|---|
| the example, the posttest of the graph-reading study | `answers.csv` | Python passed, R passed |
| the same answers with a key that has one item wrong | `answers-wrong-key.csv` | Python passed, R passed |
| ten students and four items, checked by hand; everyone has item 1 right | `answers-tiny.csv` | Python passed, R passed |
| all three tests at once | stops: "An id appears twice. Choose one test at a time." | Python passed, R passed |
| a column that is not in the file | stops: "A column in the settings is not in the file." | Python passed, R passed |
| a key column that is not in the key file | stops: "The key file needs the columns item and key." | Python passed, R passed |
| a test name that is not in the file | stops: "There are fewer than 10 students." | Python passed, R passed |
| an answer that is not an option | stops: "An answer is not one of the options." | Python passed, R passed |
| five students | stops: "There are fewer than 10 students." | Python passed, R passed |
