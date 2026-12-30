# Tests of the scripts

Written by `bank.py test`. Each script ran in an empty folder with only the file named.

| File | Expected | Result |
|---|---|---|
| the example, pretest, posttest and follow-up | `answers.csv` | Python passed, R passed |
| four people that can be checked by hand, and one who missed an occasion | `answers-tiny.csv` | Python passed, R passed |
| no groups named | `answers-no-group.csv` | Python passed, R passed |
| a file with several rows for one person | stops: "A person has more than one row." | Python passed, R passed |
| two occasions only | stops: "Two occasions: use the entry paired-means." | Python passed, R passed |
| a column that is not in the file | stops: "A column in the settings is not in the file." | Python passed, R passed |
| text among the scores | stops: "An occasion holds text." | Python passed, R passed |
| too few complete people | stops: "Too few people have every score." | Python passed, R passed |
| the file before it was cleaned | stops: "A person has more than one row." | Python passed, R passed |
