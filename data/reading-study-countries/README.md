# A reading study in three countries

**These data are simulated.** No real person, school or class is in them.

Eighth-grade students in three countries took part in a reading study. Each set holds the sample of one country. The three files have different columns, because the countries collected and released their data in different ways.

**Set A, `interest-A.csv`.** All students of the sampled classes took the reading test, and a questionnaire asked about their interest in reading. Many students left the questions about interest out; an empty cell is a missing value. Every student counts the same.

| Column | Meaning |
|:-----------|:-------------------------------------------------------------|
| `student` | number of the student in this set |
| `school` | number of the school in this set |
| `interest` | index of interest in reading (mean about 0, standard deviation about 1); empty if missing |
| `reading` | reading score |

**Set B, `sample-B.csv`.** Schools were drawn with unequal probabilities, and so were students within schools. The weights are the inverse of these probabilities.

| Column | Meaning |
|:-----------|:-------------------------------------------------------------|
| `student` | number of the student in this set |
| `school` | number of the school in this set |
| `language` | whether the student speaks the language of the test at home: `test` or `other` |
| `w_school` | school weight: one divided by the probability that the school was drawn |
| `w_student` | student weight: one divided by the probability that the student was drawn, given the school |
| `reading` | reading score |

**Set C, `proficiency-C.csv`.** Each student answered only a part of the test. The file therefore has five plausible values of reading proficiency for each student instead of one score. Schools were drawn in pairs; each pair is a jackknife zone.

| Column | Meaning |
|:-----------|:-------------------------------------------------------------|
| `student` | number of the student in this set |
| `school` | number of the school in this set |
| `zone` | number of the jackknife zone |
| `rep_unit` | which school of the pair this is: 0 or 1 |
| `weight` | total weight of the student |
| `gender` | `girl` or `boy` |
| `pv1` to `pv5` | plausible values of reading proficiency |

| Set | File | Rows |
|:-:|---|--:|
| A | [interest-A.csv](interest-A.csv) | 1405 |
| C | [proficiency-C.csv](proficiency-C.csv) | 2400 |
| B | [sample-B.csv](sample-B.csv) | 1200 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/reading-study-countries/interest-A.csv`

Used in: Multilevel Modeling, chapter 23.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
