# Who visits the public library in three districts

**These data are simulated.** No real person, school or class is in them.

Each set holds students in the schools of one district. Some schools have a reading club. The districts asked about the visits in their own way, so look at the column `visits` before you choose a model.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student in this district |
| `school` | number of the school in this district |
| `club` | whether the school has a reading club: `yes` or `no` |
| `interest` | interest in reading, in standard deviations from the mean of the district |
| `weeks` | number of weeks the student was followed |
| `visits` | visits to the public library: how many in these weeks (Sets A and B), or how often (Set C: `never`, `sometimes`, `often` or `weekly`) |

| Set | File | Rows |
|:-:|---|--:|
| A | [library-A.csv](library-A.csv) | 959 |
| B | [library-B.csv](library-B.csv) | 969 |
| C | [library-C.csv](library-C.csv) | 973 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/library-visits-districts/library-A.csv`

Used in: Multilevel Modeling, chapter 18.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
