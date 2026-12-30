# Ratings of visits in three health networks

**These data are simulated.** No real person, school or class is in them.

Each set holds patients of the doctors in the clinics of one network. Every patient saw one doctor. The networks used the same form for the ratings.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `patient` | number of the patient in this network |
| `clinic` | number of the clinic in this network |
| `doctor` | the clinic's number and the doctor's number in the clinic, such as 3-2 |
| `years` | years of experience of the doctor |
| `rating` | rating of the visit by the patient, in points |

| Set | File | Rows |
|:-:|---|--:|
| A | [patients-A.csv](patients-A.csv) | 3000 |
| B | [patients-B.csv](patients-B.csv) | 3000 |
| C | [patients-C.csv](patients-C.csv) | 3000 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/patient-visit-ratings/patients-A.csv`

Used in: Multilevel Modeling, chapter 12.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
