# What goes with reading growth in the elementary schools of three states?

**These data are simulated.** No real person, school or class is in them.

Each set holds the schools of one state, one row per school. The states used the same reading test.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `school` | number of the school in this state |
| `tutoring` | hours of tutoring per student in the year |
| `attendance` | average daily attendance, in percent |
| `punctual` | share of students who arrive on time, in percent |
| `growth` | mean growth on the reading test |

| Set | File | Rows |
|:-:|---|--:|
| A | [growth-A.csv](growth-A.csv) | 40 |
| B | [growth-B.csv](growth-B.csv) | 40 |
| C | [growth-C.csv](growth-C.csv) | 40 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/reading-growth-schools/growth-A.csv`

Used in: Regression Analysis, chapter 6.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
