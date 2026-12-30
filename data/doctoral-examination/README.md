# What goes with the comprehensive examination in three schools of education

**These data are simulated.** No real person, school or class is in them.

Each set holds the doctoral students of one school. An empty cell means that the value is missing.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student in this school |
| `coursework` | grade average in coursework, from 0 to 100 |
| `research` | hours of research a week |
| `support` | support from the advisor as the student reports it, from 1 (none) to 5 (a great deal) |
| `score` | score of the comprehensive examination |

| Set | File | Rows |
|:-:|---|--:|
| A | [doctoral-A.csv](doctoral-A.csv) | 170 |
| B | [doctoral-B.csv](doctoral-B.csv) | 52 |
| C | [doctoral-C.csv](doctoral-C.csv) | 170 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/doctoral-examination/doctoral-A.csv`

Used in: Regression Analysis, chapter 9.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
