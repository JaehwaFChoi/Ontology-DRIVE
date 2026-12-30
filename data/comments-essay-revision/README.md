# How do written comments on drafts relate to the final essay?

**These data are simulated.** No real person, school or class is in them.

Each set holds the students of a writing course at one college. The idea behind the comments is that they lead students to spend more time revising. The colleges used the same rubric for the essay.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student in this college |
| `comments` | number of written comments the student received during the term |
| `revising` | hours a week spent revising |
| `essay` | score of the final essay |

| Set | File | Rows |
|:-:|---|--:|
| A | [feedback-A.csv](feedback-A.csv) | 200 |
| B | [feedback-B.csv](feedback-B.csv) | 200 |
| C | [feedback-C.csv](feedback-C.csv) | 200 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/comments-essay-revision/feedback-A.csv`

Used in: Regression Analysis, chapter 13.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
