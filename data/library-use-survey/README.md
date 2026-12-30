# Did you use a public library last month?

**These data are simulated.** No real person, school or class is in them.

Five towns put this question to a random sample of their adult residents. In the region as a whole, 40% of adults used one. Each set is one town.

| Column | Meaning |
|---|---|
| `resident` | number of the resident in this town's sample |
| `used` | `yes`, `no`, or an empty cell when the resident gave no answer |

| Set | File | Rows |
|:-:|---|--:|
| A | [library-A.csv](library-A.csv) | 150 |
| B | [library-B.csv](library-B.csv) | 150 |
| C | [library-C.csv](library-C.csv) | 16 |
| D | [library-D.csv](library-D.csv) | 1500 |
| E | [library-E.csv](library-E.csv) | 200 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/library-use-survey/library-A.csv`

Used in: Introduction to Statistics, chapter 20.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
