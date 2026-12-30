# Do reminders go with more visits to the help center?

**These data are simulated.** No real person, school or class is in them.

Each set holds the first-year students of one college. Some of them got a weekly text message about the mathematics help center.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student in this college |
| `weeks` | weeks the student was enrolled in the semester |
| `confidence` | confidence in mathematics, from 1 (low) to 5 (high) |
| `reminder` | whether the student got the weekly reminders: `yes` or `no` |
| `visits` | number of visits to the help center during the semester |

| Set | File | Rows |
|:-:|---|--:|
| A | [visits-A.csv](visits-A.csv) | 280 |
| B | [visits-B.csv](visits-B.csv) | 280 |
| C | [visits-C.csv](visits-C.csv) | 300 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/help-center-reminders/visits-A.csv`

Used in: Regression Analysis, chapter 19.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
