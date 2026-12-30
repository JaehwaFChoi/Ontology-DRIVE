# Is a science test fair to students who speak another language at home?

**These data are simulated.** No real person, school or class is in them.

Each set holds the answers of the students of one testing program to its test of twelve items.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student in this program |
| `school` | number of the school in this program |
| `language` | language spoken at home: `english` or `other` |
| `i01` to `i12` | answers to the twelve items: `1` correct, `0` wrong |

| Set | File | Rows |
|:-:|---|--:|
| A | [science-A.csv](science-A.csv) | 433 |
| B | [science-B.csv](science-B.csv) | 426 |
| C | [science-C.csv](science-C.csv) | 447 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/science-test-fairness/science-A.csv`

Used in: Multilevel Modeling, chapter 20.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
