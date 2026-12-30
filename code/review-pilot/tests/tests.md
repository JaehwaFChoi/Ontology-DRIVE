# Tests of the scripts

Written by `bank.py test`. Each script ran in an empty folder with only the file named.

| File | Expected | Result |
|---|---|---|
| twelve invented people, one sent twice, one with A everywhere, one blank, one text that is no option | `answers.csv` | Python passed, R passed |
| letters in place of the option texts, and headings that are only item names | `answers-letters.csv` | Python passed, R passed |
| a heading without the item's name | stops: "Not exactly one column for item t3." | Python passed, R passed |
| another name for the column with the code | stops: "The export has no column with the code of the person." | Python passed, R passed |
| two items with three options, one blank there, and one text of the option that was dropped | `answers-three-options.csv` | Python passed, R passed |
