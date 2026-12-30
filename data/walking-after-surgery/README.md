# Walking after a knee operation in three clinics

**These data are simulated.** No real person, school or class is in them.

Each set holds the patients of one clinic, who were tested every month for eight months. Some patients of each clinic took part in an exercise program. It was supervised until month 3; after that the patients exercised at home. The file has one row for each patient and month.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `patient` | number of the patient in this clinic |
| `program` | whether the patient takes part in the exercise program: `yes` or `no` |
| `month` | months since the first test, 0 to 7 |
| `distance` | meters walked in six minutes |

| Set | File | Rows |
|:-:|---|--:|
| A | [walking-A.csv](walking-A.csv) | 1120 |
| B | [walking-B.csv](walking-B.csv) | 1120 |
| C | [walking-C.csv](walking-C.csv) | 1120 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/walking-after-surgery/walking-A.csv`

Used in: Multilevel Modeling, chapter 15.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
