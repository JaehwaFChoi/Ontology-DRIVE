# Does practice at home go with better mathematics scores?

**These data are simulated.** No real person, school or class is in them.

Each set holds the fifth-grade students of twenty classrooms in one school district. The districts used the same tests.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student in this district |
| `classroom` | classroom of the student, `room01` to `room20` |
| `practice` | hours of mathematics practice at home in a month |
| `prior` | mathematics score at the start of the year |
| `mathematics` | mathematics score at the end of the year |

| Set | File | Rows |
|:-:|---|--:|
| A | [mathematics-A.csv](mathematics-A.csv) | 240 |
| B | [mathematics-B.csv](mathematics-B.csv) | 240 |
| C | [mathematics-C.csv](mathematics-C.csv) | 240 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/mathematics-practice-home/mathematics-A.csv`

Used in: Regression Analysis, chapter 5.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
