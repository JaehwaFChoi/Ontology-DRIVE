# An online course in three countries

**These data are simulated.** No real person, school or class is in them.

Each set holds the adults who took the course in the learning centers of one country. In every center, half of the learners were given a tutor by lottery. The final test was the same everywhere.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `learner` | number of the learner in this country |
| `center` | number of the learning center in this country |
| `city` | whether the center lies in a city: `yes` or `no` |
| `tutor` | whether the learner had a tutor: `yes` or `no` |
| `hours` | hours of study a week |
| `score` | score on the final test |

| Set | File | Rows |
|:-:|---|--:|
| A | [course-A.csv](course-A.csv) | 1178 |
| B | [course-B.csv](course-B.csv) | 1260 |
| C | [course-C.csv](course-C.csv) | 1266 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/online-course-countries/course-A.csv`

Used in: Multilevel Modeling, chapter 10.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
