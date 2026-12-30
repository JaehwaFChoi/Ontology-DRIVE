# Growth of oral reading in three districts

**These data are simulated.** No real person, school or class is in them.

Each set holds the students of one district. They read aloud for one minute at up to five tests. The file has one row for each student. An empty cell is a test that the student missed.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student in this district |
| `words0` to `words4` | words read correctly in one minute at the first to the fifth test |
| `years0` to `years4` | years from the student's first test to this test |

| Set | File | Rows |
|:-:|---|--:|
| A | [fluency-A.csv](fluency-A.csv) | 160 |
| B | [fluency-B.csv](fluency-B.csv) | 160 |
| C | [fluency-C.csv](fluency-C.csv) | 160 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/oral-reading-growth/fluency-A.csv`

Used in: Multilevel Modeling, chapter 14.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
