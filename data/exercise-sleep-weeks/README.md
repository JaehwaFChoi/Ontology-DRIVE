# Exercise and sleep in three studies

**These data are simulated.** No real person, school or class is in them.

Each set holds the adults of one study. For eight weeks they noted how many hours they had exercised and whether they had slept well in most nights. The file has one row for each person and week.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `person` | number of the person in this study |
| `week` | week of the study, 1 to 8 |
| `exercise` | hours of exercise in the week, to the nearest half hour |
| `slept_well` | 1 if the person slept well in most nights of the week, 0 if not |

| Set | File | Rows |
|:-:|---|--:|
| A | [sleep-A.csv](sleep-A.csv) | 2400 |
| B | [sleep-B.csv](sleep-B.csv) | 2400 |
| C | [sleep-C.csv](sleep-C.csv) | 2400 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/exercise-sleep-weeks/sleep-A.csv`

Used in: Multilevel Modeling, chapter 16.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
