# Training and customer ratings in three companies

**These data are simulated.** No real person, school or class is in them.

Each set holds the employees of one company, in its branches. The companies used the same form for the ratings.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `employee` | number of the employee in this company |
| `branch` | number of the branch in this company |
| `hours` | hours of training this year |
| `rating` | average rating of the employee's work by customers, in points |

| Set | File | Rows |
|:-:|---|--:|
| A | [training-A.csv](training-A.csv) | 1242 |
| B | [training-B.csv](training-B.csv) | 1140 |
| C | [training-C.csv](training-C.csv) | 1161 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/training-customer-ratings/training-A.csv`

Used in: Multilevel Modeling, chapter 7.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
