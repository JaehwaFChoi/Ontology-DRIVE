# Tests of the scripts

Written by `bank.py test`. Each script ran in an empty folder with only the file named.

| File | Expected | Result |
|---|---|---|
| the columns of the study | `answers.csv` | Python passed, R passed |
| more rows and another start | `many-rows.csv` | Python passed, R passed |
| a data file in place of the list of columns | stops: "The first line must be: column,kind,values,empty" | Python passed, R passed |
| a kind the script does not know | stops: "A kind must be one of: id, group, whole, decimal" | Python passed, R passed |
| the highest value before the lowest | stops: "Give score two numbers, lowest;highest" | Python passed, R passed |
| a column name twice | stops: "A column name appears twice" | Python passed, R passed |
| an empty cell in the list | stops: "A cell of the list is empty" | Python passed, R passed |
| the study, three columns together | `count-alone.csv` | Python passed, R passed |
| six people and empty cells, to check by hand | `count-alone-six.csv` | Python passed, R passed |
| a column that is not in the file | stops: "There is no column named school" | Python passed, R passed |
