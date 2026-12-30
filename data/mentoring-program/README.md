# A mentoring program in three districts

**These data are simulated.** No real person, school or class is in them.

Three districts ran the same mentoring program in science for one year: once a week, a mentored seventh-grade student worked with an older student. Each set holds all seventh-grade students of one district. The districts filled the program in different ways.

* **Set A.** There was money for half of the schools. The district drew these schools by lot, and all their seventh-grade students were mentored.
* **Set B.** Every school offered the program, and the central office invited all families with the same letter. Students decided for themselves whether to sign up.
* **Set C.** Every school offered the program and invited its own students in its own way. Students decided for themselves whether to sign up.

| Column | Meaning |
|:-----------|:-------------------------------------------------------------|
| `student` | number of the student in this district |
| `school` | number of the school in this district |
| `mentored` | whether the student was in the program: `yes` or `no` |
| `prior` | science score at the end of sixth grade, before the program |
| `science` | science score at the end of seventh grade |

| Set | File | Rows |
|:-:|---|--:|
| A | [mentoring-A.csv](mentoring-A.csv) | 1245 |
| B | [mentoring-B.csv](mentoring-B.csv) | 1397 |
| C | [mentoring-C.csv](mentoring-C.csv) | 1446 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/mentoring-program/mentoring-A.csv`

Used in: Multilevel Modeling, chapter 24.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
