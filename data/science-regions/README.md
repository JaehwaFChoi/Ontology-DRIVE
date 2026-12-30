# What goes with science scores in three regions

**These data are simulated.** No real person, school or class is in them.

Each set holds students in the schools of one region. Some schools in each region ran a science program for a year. The regions used the same science test.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student in this region |
| `school` | number of the school in this region |
| `program` | whether the school ran the science program: `yes` or `no` |
| `study` | hours of study a week |
| `science` | science score at the end of the year |

| Set | File | Rows |
|:-:|---|--:|
| A | [science-A.csv](science-A.csv) | 836 |
| B | [science-B.csv](science-B.csv) | 860 |
| C | [science-C.csv](science-C.csv) | 840 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/science-regions/science-A.csv`

Used in: Multilevel Modeling, chapter 1.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
