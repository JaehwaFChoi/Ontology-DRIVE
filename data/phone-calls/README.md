# Answered phone calls

**These data are simulated.** No real person, school or class is in them.

Four survey offices make ten phone calls a day and note how many are answered. Each set is one office and holds one hundred days.

| Column | Meaning |
|---|---|
| `day` | number of the day, from 1 to 100 |
| `answered` | number of the ten calls of that day that were answered |

| Set | File | Rows |
|:-:|---|--:|
| A | [calls-A.csv](calls-A.csv) | 100 |
| B | [calls-B.csv](calls-B.csv) | 100 |
| C | [calls-C.csv](calls-C.csv) | 100 |
| D | [calls-D.csv](calls-D.csv) | 100 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/phone-calls/calls-A.csv`

Used in: Introduction to Statistics, chapter 10.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
