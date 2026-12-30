# Three kinds of feedback in a statistics course at three universities

**These data are simulated.** No real person, school or class is in them.

Each set holds the students of one university, in the order of the kind of feedback. The universities used the same pretest and the same final examination.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student in this university |
| `feedback` | feedback on the homework: `grade` (grade only), `written` (grade and written comments) or `video` (grade and video comments) |
| `pretest` | score at the start of the course |
| `final` | final examination score |

| Set | File | Rows |
|:-:|---|--:|
| A | [feedback-A.csv](feedback-A.csv) | 120 |
| B | [feedback-B.csv](feedback-B.csv) | 120 |
| C | [feedback-C.csv](feedback-C.csv) | 120 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/feedback-statistics-course/feedback-A.csv`

Used in: Regression Analysis, chapter 4.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
