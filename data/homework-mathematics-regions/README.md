# Homework and mathematics in three regions

**These data are simulated.** No real person, school or class is in them.

Each set holds students in the schools of one region. The regions used the same mathematics test.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student in this region |
| `school` | number of the school in this region |
| `feedback` | how much feedback the school gives on homework, from 1 (hardly any) to 5 (on every assignment) |
| `homework` | hours of homework a week |
| `math` | mathematics score at the end of the year |

| Set | File | Rows |
|:-:|---|--:|
| A | [homework-A.csv](homework-A.csv) | 1768 |
| B | [homework-B.csv](homework-B.csv) | 1769 |
| C | [homework-C.csv](homework-C.csv) | 1754 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/homework-mathematics-regions/homework-A.csv`

Used in: Multilevel Modeling, chapter 8.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
