# Which club does a student choose?

**These data are simulated.** No real person, school or class is in them.

Each set holds the seventh-grade students of one middle school. All three schools offer the same clubs and used the same questionnaire.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student in this school |
| `technology` | interest in technology; mean near 50, standard deviation near 10 |
| `performing` | interest in performing on a stage, on the same scale |
| `club` | club the student chose: `Robotics`, `Sports` or `Theater` |

| Set | File | Rows |
|:-:|---|--:|
| A | [clubs-A.csv](clubs-A.csv) | 300 |
| B | [clubs-B.csv](clubs-B.csv) | 300 |
| C | [clubs-C.csv](clubs-C.csv) | 260 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/club-choice/clubs-A.csv`

Used in: Regression Analysis, chapter 17.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
