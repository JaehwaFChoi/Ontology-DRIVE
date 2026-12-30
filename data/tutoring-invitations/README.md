# Two ways to invite students to tutoring

**These data are simulated.** No real person, school or class is in them.

Five schools offered free tutoring after class. Some students received a personal letter, the others heard a general announcement. In Schools A to D chance decided who received a letter; in School E the teachers decided. Each set is one school.

| Column | Meaning |
|---|---|
| `student` | number of the student in this school |
| `invitation` | `personal` or `general`; the rows are sorted by this column |
| `attended` | `yes` if the student came to tutoring at least once, otherwise `no` |

| Set | File | Rows |
|:-:|---|--:|
| A | [invite-A.csv](invite-A.csv) | 215 |
| B | [invite-B.csv](invite-B.csv) | 187 |
| C | [invite-C.csv](invite-C.csv) | 26 |
| D | [invite-D.csv](invite-D.csv) | 2000 |
| E | [invite-E.csv](invite-E.csv) | 198 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/tutoring-invitations/invite-A.csv`

Used in: Introduction to Statistics, chapter 21.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
