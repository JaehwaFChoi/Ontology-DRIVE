# How satisfied teachers are in three states

**These data are simulated.** No real person, school or class is in them.

Each set holds teachers of the schools that one state drew for its survey. The states used the same questions.

| Column | Meaning |
|:---------------|:---------------------------------------------------------|
| `teacher` | number of the teacher in this state |
| `school` | number of the school in this state |
| `satisfaction` | satisfaction with work, from 0 to 100 |

| Set | File | Rows |
|:-:|---|--:|
| A | [satisfaction-A.csv](satisfaction-A.csv) | 1185 |
| B | [satisfaction-B.csv](satisfaction-B.csv) | 1094 |
| C | [satisfaction-C.csv](satisfaction-C.csv) | 149 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/teacher-satisfaction/satisfaction-A.csv`

Used in: Multilevel Modeling, chapter 4.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
