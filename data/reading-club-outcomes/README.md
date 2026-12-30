# Do members of the reading club do better?

**These data are simulated.** No real person, school or class is in them.

Each set holds the students of one school. The schools run the same reading club, but each recorded a different outcome.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student in this school |
| `hours` | hours the student reads in a week |
| `club` | whether the student is a member of the reading club: `yes` or `no` |
| `outcome` | Set A: finished the summer reading list (1 = yes, 0 = no). Set B: number of books borrowed from the library during the year. Set C: score on a reading test |

| Set | File | Rows |
|:-:|---|--:|
| A | [reading-A.csv](reading-A.csv) | 260 |
| B | [reading-B.csv](reading-B.csv) | 240 |
| C | [reading-C.csv](reading-C.csv) | 220 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/reading-club-outcomes/reading-A.csv`

Used in: Regression Analysis, chapter 18.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
