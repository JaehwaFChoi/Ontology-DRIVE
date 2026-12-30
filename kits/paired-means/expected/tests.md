# Tests of the scripts

Written by `bank.py test`. Each script ran in an empty folder with only the file named.

| File | Expected | Result |
|---|---|---|
| the example, pretest and posttest of practice with feedback | `answers.csv` | Python passed, R passed |
| everybody in the study | `answers-all.csv` | Python passed, R passed |
| five changes that can be checked by hand (their mean is 2), and one missing | `answers-tiny.csv` | Python passed, R passed |
| a group that is not in the file | stops: "The group in the settings is not in the data." | Python passed, R passed |
| a column that is not in the file | stops: "A column in the settings is not in the file." | Python passed, R passed |
| two rows for one person | stops: "An id appears twice." | Python passed, R passed |
| text among the scores | stops: "A score column holds text." | Python passed, R passed |
| everybody changed by the same amount | stops: "Every pair has the same difference." | Python passed, R passed |
