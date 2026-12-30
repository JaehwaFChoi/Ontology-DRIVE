# A morning and an evening section

**These data are simulated.** No real person, school or class is in them.

Three teachers each gave one test to a morning section and an evening section of the same course. Each set is one teacher.

| Column | Meaning |
|---|---|
| `student` | number of the student in this set |
| `section` | `morning` or `evening`; the rows are sorted by this column |
| `score` | test score, from 0 to 100 |

| Set | File | Rows |
|:-:|---|--:|
| A | [sections-A.csv](sections-A.csv) | 48 |
| B | [sections-B.csv](sections-B.csv) | 48 |
| C | [sections-C.csv](sections-C.csv) | 50 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/test-morning-evening/sections-A.csv`

Used in: Introduction to Statistics, chapter 5, Introduction to Quantitative Research, chapter 4.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
