# A reading program in three schools

**These data are simulated.** No real person, school or class is in them.

Three schools tested the same program. Each has students in Grades 9 to 12: 240, 160, 160 and 80 of them. Each school drew a stratified sample from its student list, one student in eight in every grade, and divided the sample at random, half in each grade, between the program and the usual lessons. All took a reading test before and after. Each set is one school and has two files.

`school-A.csv`, the student list:

| Column | Meaning |
|---|---|
| `student` | number of the student on the list |
| `grade` | grade, 9 to 12 |
| `ticket` | random number for the sample: in each grade the smallest tickets are drawn |
| `coin` | random number for the groups: in each grade the half of the sample with the smallest numbers gets the program |

`school-A-trial.csv`, the results of the students drawn:

| Column | Meaning |
|---|---|
| `student`, `grade` | as on the list |
| `group` | `program` or `usual`; the rows are sorted by this column |
| `before` | reading score before the program, from 0 to 60 |
| `after` | reading score at the end, from 0 to 60; empty if the student has no result |

| Set | File | Rows |
|:-:|---|--:|
| A | [school-A.csv](school-A.csv) | 640 |
| A | [school-A-trial.csv](school-A-trial.csv) | 80 |
| B | [school-B.csv](school-B.csv) | 560 |
| B | [school-B-trial.csv](school-B-trial.csv) | 70 |
| C | [school-C.csv](school-C.csv) | 640 |
| C | [school-C-trial.csv](school-C-trial.csv) | 80 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/reading-program-schools/school-A.csv`

Used in: Introduction to Statistics, chapter 2.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
