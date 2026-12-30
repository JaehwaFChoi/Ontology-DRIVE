# Tests of the scripts

Written by `bank.py test`. Each script ran in an empty folder with only the file named.

| File | Expected | Result |
|---|---|---|
| the example, eight statements about confidence in reading graphs | `answers.csv` | Python passed, R passed |
| four people and three items that can be checked by hand, one answer missing | `answers-tiny.csv` | Python passed, R passed |
| an item that is not in the file | stops: "An item in the settings is not in the file." | Python passed, R passed |
| a turned item that is not an item | stops: "A turned item is not in the list of items." | Python passed, R passed |
| an answer of 55 instead of 5 | stops: "An answer lies outside of the scale." | Python passed, R passed |
| the words of the answer instead of its number | stops: "An item holds text. Store answers as numbers." | Python passed, R passed |
| the same person twice | stops: "An id appears twice." | Python passed, R passed |
