# Reading on paper or on a tablet

**These data are simulated.** No real person, school or class is in them.

Five schools ran the same experiment. In each school, students were randomly assigned to read a text on paper or on a tablet and then took a comprehension test. Each set is one school.

| Column | Meaning |
|---|---|
| `student` | number of the student in this school |
| `format` | `paper` or `tablet`; the rows are sorted by this column |
| `score` | comprehension score, from 0 to 40 |

| Set | File | Rows |
|:-:|---|--:|
| A | [reading-A.csv](reading-A.csv) | 48 |
| B | [reading-B.csv](reading-B.csv) | 48 |
| C | [reading-C.csv](reading-C.csv) | 56 |
| D | [reading-D.csv](reading-D.csv) | 180 |
| E | [reading-E.csv](reading-E.csv) | 40 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/reading-paper-tablet/reading-A.csv`

Used in: Introduction to Statistics, chapter 14.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
