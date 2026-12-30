# Who passes the state exam in three states

**These data are simulated.** No real person, school or class is in them.

Each set holds students in the schools of one state. Some schools in each state offer a tutoring program. The states have their own exams, with their own standard for passing.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student in this state |
| `school` | number of the school in this state |
| `tutoring` | whether the school offers the tutoring program: `yes` or `no` |
| `prior` | score of the year before, in standard deviations from the mean of the state |
| `passed` | whether the student passed the exam: `yes` or `no` |

| Set | File | Rows |
|:-:|---|--:|
| A | [exam-A.csv](exam-A.csv) | 1407 |
| B | [exam-B.csv](exam-B.csv) | 1390 |
| C | [exam-C.csv](exam-C.csv) | 1329 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/state-exam-passing/exam-A.csv`

Used in: Multilevel Modeling, chapter 17.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
