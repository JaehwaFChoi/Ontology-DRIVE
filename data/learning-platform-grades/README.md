# Which activities on a learning platform forecast the course grade?

**These data are simulated.** No real person, school or class is in them.

Each set holds the students of an online course at one university, in two files: the students (`platform-A.csv`) and the fold of each of them for ten-fold cross-validation (`platform-A-folds.csv`, with the columns `student` and `fold`). The three universities used the same platform. Each measure is a score with a mean near fifty; higher means more activity.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student at this university |
| `pages`, `articles`, `notes` | reading: pages read, articles opened, notes taken |
| `problems`, `worksheets`, `hints` | practice: problems solved, worksheets finished, hints used |
| `posts`, `replies`, `questions` | discussion: posts, replies and questions written |
| `quizzes`, `drafts`, `reviews` | assessment: quizzes taken, drafts handed in, reviews of other students' work |
| `grade` | course grade |

| Set | File | Rows |
|:-:|---|--:|
| A | [platform-A.csv](platform-A.csv) | 120 |
| A | [platform-A-folds.csv](platform-A-folds.csv) | 120 |
| B | [platform-B.csv](platform-B.csv) | 120 |
| B | [platform-B-folds.csv](platform-B-folds.csv) | 120 |
| C | [platform-C.csv](platform-C.csv) | 120 |
| C | [platform-C-folds.csv](platform-C-folds.csv) | 120 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/learning-platform-grades/platform-A.csv`

Used in: Regression Analysis, chapter 11.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
