# How much practice pays off?

**These data are simulated.** No real person, school or class is in them.

Each set holds the learners of one evening course that teaches adults to read a new alphabet. All courses used the same test.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `learner` | number of the learner in this course |
| `hours` | hours of practice, up to 40 |
| `score` | percentage of the words of the test read correctly |

| Set | File | Rows |
|:-:|---|--:|
| A | [alphabet-A.csv](alphabet-A.csv) | 140 |
| B | [alphabet-B.csv](alphabet-B.csv) | 140 |
| C | [alphabet-C.csv](alphabet-C.csv) | 140 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/alphabet-practice/alphabet-A.csv`

Used in: Regression Analysis, chapter 20.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
