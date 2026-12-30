# Tests of the scripts

Written by `bank.py test`. Each script ran in an empty folder with only the file named.

| File | Expected | Result |
|---|---|---|
| the example, two simulated coders | `answers.csv` | Python passed, R passed |
| ten answers that can be checked by hand, and one without a second code | `answers-tiny.csv` | Python passed, R passed |
| a code that is spelled in two ways, and one with a typing error | stops: "Not a code of the codebook: Scale, typ" | Python passed, R passed |
| an answer that stands in two rows | stops: "An id appears twice." | Python passed, R passed |
| one answer with both codes | stops: "Fewer than two answers have both codes." | Python passed, R passed |
| one and the same code everywhere | stops: "Both used one and the same code." | Python passed, R passed |
| a column that is not in the file | stops: "A column in the settings is not in the file." | Python passed, R passed |
