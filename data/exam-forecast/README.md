# How well can a final exam score be forecast in the fourth week?

**These data are simulated.** No real person, school or class is in them.

Each set holds the students of a statistics course at one college, in three files: the students of last year (`forecast-A.csv`), the fold of each of them for ten-fold cross-validation (`forecast-A-folds.csv`, with the columns `student` and `fold`) and the students of this year (`forecast-A-new.csv`). The colleges used the same tests.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student in this file |
| `placement` | placement test score |
| `quiz` | average of the first quizzes |
| `attendance` | percent of classes attended so far |
| `homework` | percent of homework handed in so far |
| `forum` | posts in the course forum so far |
| `sleep` | hours of sleep a night |
| `work` | hours of paid work a week |
| `commute` | minutes from home to campus |
| `final` | final exam score |

| Set | File | Rows |
|:-:|---|--:|
| A | [forecast-A.csv](forecast-A.csv) | 120 |
| A | [forecast-A-new.csv](forecast-A-new.csv) | 400 |
| A | [forecast-A-folds.csv](forecast-A-folds.csv) | 120 |
| B | [forecast-B.csv](forecast-B.csv) | 40 |
| B | [forecast-B-new.csv](forecast-B-new.csv) | 400 |
| B | [forecast-B-folds.csv](forecast-B-folds.csv) | 40 |
| C | [forecast-C.csv](forecast-C.csv) | 400 |
| C | [forecast-C-new.csv](forecast-C-new.csv) | 400 |
| C | [forecast-C-folds.csv](forecast-C-folds.csv) | 400 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/exam-forecast/forecast-A.csv`

Used in: Regression Analysis, chapter 10.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
