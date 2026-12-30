# Taking notes in words or in drawings

**These data are simulated.** No real person, school or class is in them.

In four schools, students heard the same talk. Chance decided who took notes in words and who took notes in drawings. A week later everyone took the same test. Each set is one school.

| Column | Meaning |
|---|---|
| `student` | number of the student in this school |
| `notes` | `drawings` or `words`; the rows are sorted by this column |
| `points` | points in the test, from 0 to 30; an empty cell means that the student missed the test |

| Set | File | Rows |
|:-:|---|--:|
| A | [notes-A.csv](notes-A.csv) | 40 |
| B | [notes-B.csv](notes-B.csv) | 48 |
| C | [notes-C.csv](notes-C.csv) | 44 |
| D | [notes-D.csv](notes-D.csv) | 58 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/notes-words-drawings/notes-A.csv`

Used in: Introduction to Statistics, chapter 23.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
