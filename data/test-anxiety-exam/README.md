# Test anxiety and exam scores

**These data are simulated.** No real person, school or class is in them.

In three courses the students filled in a test anxiety scale just before an exam. Each set is one course.

| Column | Meaning |
|---|---|
| `student` | number of the student in this course |
| `anxiety` | test anxiety, from 10 (calm) to 50 (very anxious) |
| `score` | exam score, from 0 to 100 |

| Set | File | Rows |
|:-:|---|--:|
| A | [anxiety-A.csv](anxiety-A.csv) | 40 |
| B | [anxiety-B.csv](anxiety-B.csv) | 40 |
| C | [anxiety-C.csv](anxiety-C.csv) | 40 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/test-anxiety-exam/anxiety-A.csv`

Used in: Introduction to Statistics, chapter 8, Introduction to Quantitative Research, chapter 6.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
