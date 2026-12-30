# What goes with writing scores in three school networks

**These data are simulated.** No real person, school or class is in them.

Each set holds students in the schools of one network. Some schools in each network took part in a writing workshop for teachers. The networks used the same writing test. In Sets A and B, family income is in units of 10,000 dollars; in Set C it is in dollars.

| Column | Meaning |
|:-----------|:-------------------------------------------------------------|
| `student` | number of the student in this network |
| `school` | number of the school in this network |
| `workshop` | whether the school took part in the workshop: `yes` or `no` |
| `income` | yearly income of the student's family (see above for the unit) |
| `writing` | writing score at the end of the year |

| Set | File | Rows |
|:-:|---|--:|
| A | [writing-A.csv](writing-A.csv) | 1523 |
| B | [writing-B.csv](writing-B.csv) | 184 |
| C | [writing-C.csv](writing-C.csv) | 709 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/writing-school-networks/writing-A.csv`

Used in: Multilevel Modeling, chapter 6.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
