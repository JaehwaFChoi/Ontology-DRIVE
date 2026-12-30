# How much vocabulary growth goes with independent reading?

**These data are simulated.** No real person, school or class is in them.

Each set holds the fourth-grade students of one elementary school. The schools used the same test.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student in this school |
| `minutes` | minutes of independent reading on an average day |
| `growth` | change on the vocabulary test from fall to spring; below zero when the score fell |

| Set | File | Rows |
|:-:|---|--:|
| A | [vocabulary-A.csv](vocabulary-A.csv) | 80 |
| B | [vocabulary-B.csv](vocabulary-B.csv) | 80 |
| C | [vocabulary-C.csv](vocabulary-C.csv) | 80 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/vocabulary-independent-reading/vocabulary-A.csv`

Used in: Regression Analysis, chapter 8.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
