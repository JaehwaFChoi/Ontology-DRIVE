# Where students live and where they study

**These data are simulated.** No real person, school or class is in them.

Three colleges each asked a random sample of students. Each set is one college. The college of Set C has no café.

| Column | Meaning |
|---|---|
| `student` | a number for the student |
| `residence` | where the student lives: `campus` or `town` |
| `place` | where the student studies most: `home`, `library` or `cafe` |

| Set | File | Rows |
|:-:|---|--:|
| A | [study-A.csv](study-A.csv) | 200 |
| B | [study-B.csv](study-B.csv) | 150 |
| C | [study-C.csv](study-C.csv) | 62 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/housing-study-place/study-A.csv`

Used in: Introduction to Statistics, chapter 19.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
