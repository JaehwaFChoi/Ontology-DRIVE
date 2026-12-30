# Tests of the scripts

Written by `bank.py test`. Each script ran in an empty folder with only the file named.

| File | Expected | Result |
|---|---|---|
| find_problems: the raw file of the example | `answers.csv` | Python passed, R passed |
| find_problems: six rows that can be checked by eye | `answers-find-tiny.csv` | Python passed, R passed |
| find_problems: rules that lack a column | stops: "The rules and the file have different columns." | Python passed, R passed |
| find_problems: a row without an id | stops: "A row has no id." | Python passed, R passed |
| apply_changes: the example and its log | `answers-apply.csv` | Python passed, R passed |
| apply_changes: six rows that can be checked by eye | `answers-apply-tiny.csv` | Python passed, R passed |
| apply_changes: a change without a reason | stops: "A change has no reason." | Python passed, R passed |
| apply_changes: the file was sorted after the list was made | stops: "Another id stands in line 3" | Python passed, R passed |
| apply_changes: the old value is not what stands in the file | stops: "Another old value in line 5" | Python passed, R passed |
| apply_changes: an id is still there twice | stops: "An id still appears twice." | Python passed, R passed |
| apply_changes: the clean file would replace the original | stops: "Never write over the original file." | Python passed, R passed |
| compare_files: the raw and the clean file of the example, no log | `answers-compare.csv` | Python passed, R passed |
| compare_files: the same, with the log | `answers-compare-log.csv` | Python passed, R passed |
| compare_files: people lost and added, a value filled in, a new column | `answers-compare-tiny.csv` | Python passed, R passed |
| compare_files: a file without ids | stops: "The id column is not in a file." | Python passed, R passed |
