# Reading tutoring in three districts

**These data are simulated.** No real person, school or class is in them.

Each set holds the fourth-grade students who took part in the reading tutoring of one school district. The districts used the same reading test.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student in this district |
| `minutes` | minutes of tutoring a week |
| `entry` | reading score at the start of the year, from 0 to 100 |
| `score` | reading score at the end of the year, from 0 to 100 |

| Set | File | Rows |
|:-:|---|--:|
| A | [tutoring-A.csv](tutoring-A.csv) | 24 |
| B | [tutoring-B.csv](tutoring-B.csv) | 800 |
| C | [tutoring-C.csv](tutoring-C.csv) | 400 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/reading-tutoring-districts/tutoring-A.csv`

Used in: Regression Analysis, chapter 21.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
