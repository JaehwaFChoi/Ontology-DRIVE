# Does the writing workshop go with better essays?

**These data are simulated.** No real person, school or class is in them.

Each set holds one essay from each first-year student of one college. The raters in all three colleges used the same four categories.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student in this college |
| `drafts` | number of drafts the student wrote, from 1 to 6 |
| `workshop` | whether the student went to the writing workshop: `yes` or `no` |
| `rating` | rating of the final essay, from lowest to highest: `Poor`, `Fair`, `Good`, `Excellent` |

| Set | File | Rows |
|:-:|---|--:|
| A | [essay-A.csv](essay-A.csv) | 320 |
| B | [essay-B.csv](essay-B.csv) | 400 |
| C | [essay-C.csv](essay-C.csv) | 320 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/writing-workshop-essays/essay-A.csv`

Used in: Regression Analysis, chapter 16.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
