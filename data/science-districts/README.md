# What goes with science scores in three districts

**These data are simulated.** No real person, school or class is in them.

Each set holds the sixth-grade students of one school district. The districts used the same tests.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student in this district |
| `prior` | science score at the start of the year |
| `reading` | reading comprehension score at the start of the year |
| `homework` | hours of science homework a week |
| `science` | science score at the end of the year |

| Set | File | Rows |
|:-:|---|--:|
| A | [science-A.csv](science-A.csv) | 150 |
| B | [science-B.csv](science-B.csv) | 150 |
| C | [science-C.csv](science-C.csv) | 70 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/science-districts/science-A.csv`

Used in: Regression Analysis, chapter 3.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
