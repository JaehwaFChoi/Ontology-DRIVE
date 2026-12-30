# What goes with writing scores in a county

**These data are simulated.** No real person, school or class is in them.

Each set holds one school year in the two districts of a county. A set has two files: one row per student in the first, and one row per school in the second. Join them before you start.

The file for students (`coaching-A.csv`, `coaching-B.csv`, `coaching-C.csv`):

| Column | Meaning |
|:-----------|:-------------------------------------------------------------|
| `student` | number of the student in the county |
| `district` | school district: `North` or `South` |
| `school` | number of the school, as the district gives it |
| `absent` | days absent during the school year |
| `writing` | writing score at the end of the year |

The file for schools (`coaching-A-schools.csv`, `coaching-B-schools.csv`, `coaching-C-schools.csv`):

| Column | Meaning |
|:-----------|:-------------------------------------------------------------|
| `district` | school district: `North` or `South` |
| `school` | number of the school, as the district gives it |
| `coaching` | hours of coaching that the teachers of the school received |

| Set | File | Rows |
|:-:|---|--:|
| A | [coaching-A.csv](coaching-A.csv) | 981 |
| A | [coaching-A-schools.csv](coaching-A-schools.csv) | 48 |
| B | [coaching-B.csv](coaching-B.csv) | 908 |
| B | [coaching-B-schools.csv](coaching-B-schools.csv) | 48 |
| C | [coaching-C.csv](coaching-C.csv) | 965 |
| C | [coaching-C-schools.csv](coaching-C-schools.csv) | 48 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/writing-coaching-county/coaching-A.csv`

Used in: Multilevel Modeling, chapter 3.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
