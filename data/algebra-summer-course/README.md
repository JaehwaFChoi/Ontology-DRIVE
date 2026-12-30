# Who fails algebra, and does the summer course help?

**These data are simulated.** No real person, school or class is in them.

Each set holds the ninth-grade students of one high school. The schools used the same placement test.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student in this school |
| `placement` | score on the placement test in spring, from 0 to 100 |
| `bridge` | whether the student went to the summer bridge course: `yes` or `no` |
| `failed` | whether the student failed algebra: `yes` or `no` |

| Set | File | Rows |
|:-:|---|--:|
| A | [algebra-A.csv](algebra-A.csv) | 320 |
| B | [algebra-B.csv](algebra-B.csv) | 320 |
| C | [algebra-C.csv](algebra-C.csv) | 400 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/algebra-summer-course/algebra-A.csv`

Used in: Regression Analysis, chapter 15.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
