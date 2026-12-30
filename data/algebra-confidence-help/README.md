# Do confidence and help add to what a school knows about its algebra students?

**These data are simulated.** No real person, school or class is in them.

Each set holds the students who took algebra in one high school. The schools used the same examination.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student in this school |
| `prior` | mathematics score at the start of the course |
| `absent` | days absent during the course |
| `confidence` | confidence in mathematics, from 1 (low) to 5 (high) |
| `visits` | number of visits to the help room |
| `algebra` | score on the final examination |

| Set | File | Rows |
|:-:|---|--:|
| A | [algebra-A.csv](algebra-A.csv) | 180 |
| B | [algebra-B.csv](algebra-B.csv) | 180 |
| C | [algebra-C.csv](algebra-C.csv) | 260 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/algebra-confidence-help/algebra-A.csv`

Used in: Regression Analysis, chapter 7.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
