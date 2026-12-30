# Do guided worked examples go with better exam scores, and for whom?

**These data are simulated.** No real person, school or class is in them.

Each set holds the students of an algebra course at one college. The students decided how many hours a week they spent on the guided examples. The colleges used the same tests.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student in this college |
| `guidance` | hours a week with guided worked examples |
| `prior` | score on a test of prior knowledge before the course, from 0 to 100 |
| `exam` | exam score at the end of the course |

| Set | File | Rows |
|:-:|---|--:|
| A | [guidance-A.csv](guidance-A.csv) | 200 |
| B | [guidance-B.csv](guidance-B.csv) | 200 |
| C | [guidance-C.csv](guidance-C.csv) | 200 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/worked-examples-exam/guidance-A.csv`

Used in: Regression Analysis, chapter 12.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
