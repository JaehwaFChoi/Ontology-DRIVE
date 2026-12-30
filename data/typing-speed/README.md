# Typing speed in two classes

**These data are simulated.** No real person, school or class is in them.

In four schools, a morning class and an afternoon class practiced typing for a month and then took the same test. The test lasts one minute and its text has 150 words. Each set is one school.

| Column | Meaning |
|---|---|
| `student` | number of the student in this school |
| `class` | `morning` or `afternoon`; the rows are sorted by class and speed |
| `speed` | typing speed in words per minute |

| Set | File | Rows |
|:-:|---|--:|
| A | [typing-A.csv](typing-A.csv) | 48 |
| B | [typing-B.csv](typing-B.csv) | 48 |
| C | [typing-C.csv](typing-C.csv) | 53 |
| D | [typing-D.csv](typing-D.csv) | 56 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/typing-speed/typing-A.csv`

Used in: Introduction to Statistics, chapter 6.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
