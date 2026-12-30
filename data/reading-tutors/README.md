# How much reading tutors differ, in three schools

**These data are simulated.** No real person, school or class is in them.

Each set holds the students of one school who worked with a reading tutor for a year. Every student had one tutor. All three schools used the same reading test at the start and at the end of the year.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student in this school |
| `tutor` | number of the tutor in this school |
| `gain` | gain in reading score from the start to the end of the year |

| Set | File | Rows |
|:-:|---|--:|
| A | [tutors-A.csv](tutors-A.csv) | 1014 |
| B | [tutors-B.csv](tutors-B.csv) | 59 |
| C | [tutors-C.csv](tutors-C.csv) | 150 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/reading-tutors/tutors-A.csv`

Used in: Multilevel Modeling, chapter 21.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
