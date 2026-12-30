# Supervised practice and the final examination in three regions

**These data are simulated.** No real person, school or class is in them.

Each set holds the apprentices in the firms of one region. The regions held the same final examination.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `apprentice` | number of the apprentice in this region |
| `firm` | number of the firm in this region |
| `sector` | sector of the firm: `crafts` or `services` |
| `hours` | hours of supervised practice a week |
| `score` | score on the final examination |

| Set | File | Rows |
|:-:|---|--:|
| A | [apprentices-A.csv](apprentices-A.csv) | 913 |
| B | [apprentices-B.csv](apprentices-B.csv) | 941 |
| C | [apprentices-C.csv](apprentices-C.csv) | 935 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/apprentices-supervised-practice/apprentices-A.csv`

Used in: Multilevel Modeling, chapter 11.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
