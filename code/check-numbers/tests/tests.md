# Tests of the scripts

Written by `bank.py test`. Each script ran in an empty folder with only the file named.

| File | Expected | Result |
|---|---|---|
| a report on the example of two-means, with three planted mistakes | `answers.csv` | Python passed, R passed |
| two output files, a thousands comma, a percentage, no zero before the point, a typeset minus sign | `answers-second.csv` | Python passed, R passed |
| a file that is not there | stops: "A file in the settings is not there: output.txt" | Python passed, R passed |
| an output without results | stops: "The output has no line that ends with a label, a colon and a number." | Python passed, R passed |
| a report without numbers | stops: "The report has no number to check." | Python passed, R passed |
