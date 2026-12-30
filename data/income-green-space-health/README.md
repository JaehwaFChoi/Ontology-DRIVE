# Income, green space and health in three cities

**These data are simulated.** No real person, school or class is in them.

Each set holds residents in the neighborhoods of one city. The cities used the same health survey.

| Column | Meaning |
|:--------------|:------------------------------------------------------------|
| `resident` | number of the resident in this city |
| `neighborhood` | number of the neighborhood in this city |
| `green` | percentage of the neighborhood that is green space |
| `income` | yearly income of the household, in 10,000 dollars |
| `health` | health score of the resident |

| Set | File | Rows |
|:-:|---|--:|
| A | [health-A.csv](health-A.csv) | 2256 |
| B | [health-B.csv](health-B.csv) | 2246 |
| C | [health-C.csv](health-C.csv) | 406 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/income-green-space-health/health-A.csv`

Used in: Multilevel Modeling, chapter 9.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
