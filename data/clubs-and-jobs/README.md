# Clubs and jobs

**These data are simulated.** No real person, school or class is in them.

Four schools asked every student two questions: Are you in a club? Do you have a job? Each set is one school and holds all of its students.

| Column | Meaning |
|---|---|
| `student` | number of the student in this school |
| `club` | `yes` if the student is in a club, otherwise `no` |
| `job` | `yes` if the student has a job, otherwise `no` |

| Set | File | Rows |
|:-:|---|--:|
| A | [after-school-A.csv](after-school-A.csv) | 200 |
| B | [after-school-B.csv](after-school-B.csv) | 150 |
| C | [after-school-C.csv](after-school-C.csv) | 180 |
| D | [after-school-D.csv](after-school-D.csv) | 160 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/clubs-and-jobs/after-school-A.csv`

Used in: Introduction to Statistics, chapter 9.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
