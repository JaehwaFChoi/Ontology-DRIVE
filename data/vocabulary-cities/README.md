# What goes with vocabulary scores in three cities

**These data are simulated.** No real person, school or class is in them.

Each set holds fifth-grade students in the schools of one city. The cities used the same vocabulary test.

| Column | Meaning |
|:-------------|:-----------------------------------------------------------|
| `student` | number of the student in this city |
| `school` | number of the school in this city |
| `minutes` | minutes of reading for pleasure a day |
| `vocabulary` | vocabulary score |

| Set | File | Rows |
|:-:|---|--:|
| A | [vocabulary-A.csv](vocabulary-A.csv) | 600 |
| B | [vocabulary-B.csv](vocabulary-B.csv) | 695 |
| C | [vocabulary-C.csv](vocabulary-C.csv) | 554 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/vocabulary-cities/vocabulary-A.csv`

Used in: Multilevel Modeling, chapter 2.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
