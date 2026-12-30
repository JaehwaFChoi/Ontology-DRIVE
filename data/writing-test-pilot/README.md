# Pilot studies of a writing test in three districts

**These data are simulated.** No real person, school or class is in them.

Three districts plan a trial of a new writing program for sixth-grade students. Whole schools will be drawn by lot for the program. To plan the trial, each district first gave its writing test twice, at the beginning and at the end of a school year, in forty schools that did not have the program. Each set holds the pilot study of one district.

| Column | Meaning |
|:----------|:-------------------------------------------------------------|
| `student` | number of the student in this pilot study |
| `school` | number of the school in this pilot study |
| `before` | writing score at the beginning of the school year |
| `after` | writing score at the end of the school year |

| Set | File | Rows |
|:-:|---|--:|
| A | [pilot-A.csv](pilot-A.csv) | 813 |
| B | [pilot-B.csv](pilot-B.csv) | 826 |
| C | [pilot-C.csv](pilot-C.csv) | 798 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/writing-test-pilot/pilot-A.csv`

Used in: Multilevel Modeling, chapter 22.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
