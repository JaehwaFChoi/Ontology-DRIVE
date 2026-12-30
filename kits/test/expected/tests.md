# Tests of the scripts

Written by `bank.py test`. Each script ran in an empty folder with only the file named.

| File | Expected | Result |
|---|---|---|
| a draft of eight items with five planted faults and one empty cell of the plan | `answers.csv` | Python passed, R passed |
| the repaired test of nine items | `answers-repaired.csv` | Python passed, R passed |
| two equal options, an item outside the plan, one item too many | `answers-more-faults.csv` | Python passed, R passed |
| a key that is not an option | stops: "A key is not one of the options." | Python passed, R passed |
| a file without the column solved | stops: "The draft needs the columns" | Python passed, R passed |
| an answer in words in the column solved | stops: "The column solved may hold only option letters." | Python passed, R passed |
| two items with three options, the last one left empty | `answers-three-options.csv` | Python passed, R passed |
| a key that names an empty option | stops: "A key names an empty option." | Python passed, R passed |
