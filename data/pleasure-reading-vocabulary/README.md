# Reading for pleasure and vocabulary in three regions

**These data are simulated.** No real person, school or class is in them.

Three regions asked their fourth-grade students how many hours a week they read for pleasure, and gave them the same vocabulary test. Some schools have a full-time librarian. Region A and Region B have many schools; Region C is a small rural region. Each set holds one region. A few students did not answer the question about hours; an empty cell is a missing value.

| Column | Meaning |
|:-------------|:-----------------------------------------------------------|
| `student` | number of the student in this region |
| `school` | number of the school in this region |
| `librarian` | whether the school has a full-time librarian: `yes` or `no` |
| `hours` | hours of reading for pleasure a week; empty if not answered |
| `vocabulary` | score on the vocabulary test |

| Set | File | Rows |
|:-:|---|--:|
| A | [vocabulary-A.csv](vocabulary-A.csv) | 1386 |
| B | [vocabulary-B.csv](vocabulary-B.csv) | 1361 |
| C | [vocabulary-C.csv](vocabulary-C.csv) | 112 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/pleasure-reading-vocabulary/vocabulary-A.csv`

Used in: Multilevel Modeling, chapter 25.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
