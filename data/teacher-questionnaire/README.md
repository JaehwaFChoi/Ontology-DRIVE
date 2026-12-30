# A questionnaire for teachers in three districts

**These data are simulated.** No real person, school or class is in them.

Each set holds the answers of the teachers of one school district. The questions and the order of the questions were the same. The answers to `su1` to `pr4` run from 1 (*strongly disagree*) to 5 (*strongly agree*).

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `teacher` | number of the teacher in this district |
| `su1` | My colleagues share their materials with me. |
| `su2` | I can ask a colleague for help with a lesson. |
| `su3` | Teachers at my school solve problems together. |
| `su4` | My colleagues take over a duty when I run out of time. |
| `pr1` | I take work home on most evenings. |
| `pr2` | I have too little time to prepare my lessons. |
| `pr3` | Deadlines pile up in my working week. |
| `pr4` | I skip breaks to get my work done. |
| `satisfaction` | job satisfaction, from 0 to 100 |

| Set | File | Rows |
|:-:|---|--:|
| A | [teachers-A.csv](teachers-A.csv) | 350 |
| B | [teachers-B.csv](teachers-B.csv) | 350 |
| C | [teachers-C.csv](teachers-C.csv) | 350 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/teacher-questionnaire/teachers-A.csv`

Used in: Regression Analysis, chapter 22.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
