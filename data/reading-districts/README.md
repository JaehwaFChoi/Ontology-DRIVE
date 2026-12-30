# What goes with reading scores in three districts

**These data are simulated.** No real person, school or class is in them.

Each set holds third-grade students in the schools of one district. Some schools in each district run a tutoring program in reading. The districts used the same reading test.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student in this district |
| `school` | number of the school in this district |
| `program` | whether the school runs the tutoring program: `yes` or `no` |
| `practice` | minutes of reading at home a day |
| `reading` | reading score at the end of the year |

| Set | File | Rows |
|:-:|---|--:|
| A | [readers-A.csv](readers-A.csv) | 1281 |
| B | [readers-B.csv](readers-B.csv) | 1161 |
| C | [readers-C.csv](readers-C.csv) | 1186 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/reading-districts/readers-A.csv`

Used in: Multilevel Modeling, chapter 5.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
