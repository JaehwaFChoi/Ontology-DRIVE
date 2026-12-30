# Neighborhoods and schools in three cities

**These data are simulated.** No real person, school or class is in them.

Each set holds ninth-grade students of one city, with the neighborhood where they live and the school they attend. The cities used the same mathematics test.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student in this city |
| `neighborhood` | number of the neighborhood where the student lives |
| `income` | average household income of the neighborhood, in thousands of dollars |
| `school` | number of the school that the student attends |
| `math` | mathematics score at the end of the year |

| Set | File | Rows |
|:-:|---|--:|
| A | [cities-A.csv](cities-A.csv) | 1200 |
| B | [cities-B.csv](cities-B.csv) | 1200 |
| C | [cities-C.csv](cities-C.csv) | 1200 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/neighborhoods-schools/cities-A.csv`

Used in: Multilevel Modeling, chapter 13.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
