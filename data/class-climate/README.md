# How students see the climate in their class, in three districts

**These data are simulated.** No real person, school or class is in them.

Each set holds the students of one district. They answered the same six questions about their class. A higher number is a more favorable answer.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student in this district |
| `class` | number of the class in this district |
| `q1` to `q6` | answers to the six questions |

| Set | File | Rows |
|:-:|---|--:|
| A | [climate-A.csv](climate-A.csv) | 2154 |
| B | [climate-B.csv](climate-B.csv) | 2121 |
| C | [climate-C.csv](climate-C.csv) | 2221 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/class-climate/climate-A.csv`

Used in: Multilevel Modeling, chapter 19.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
