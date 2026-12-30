# Books and vocabulary in three districts

**These data are simulated.** No real person, school or class is in them.

Each set holds the fifth-grade students in fifty schools of one school district. The districts used the same vocabulary test.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student in this district |
| `school` | number of the school in this district |
| `books` | number of books the student read in the school year |
| `vocabulary` | vocabulary score at the end of the year |

| Set | File | Rows |
|:-:|---|--:|
| A | [vocabulary-A.csv](vocabulary-A.csv) | 1043 |
| B | [vocabulary-B.csv](vocabulary-B.csv) | 1011 |
| C | [vocabulary-C.csv](vocabulary-C.csv) | 1002 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/books-vocabulary-districts/vocabulary-A.csv`

Used in: Regression Analysis, chapter 23.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
