# How much does an after-school reading club add to the reading score?

**These data are simulated.** No real person, school or class is in them.

Each set holds students of one school district. The columns are the same, but the districts worked in different ways, and the analysis depends on it.

- **District A.** Students chose how many hours to attend. They filled in the interest questionnaire in the first week, before the club began.
- **District B.** A lottery decided how many hours each student could attend. At the end of the year teachers rated each student's interest; they knew who had attended and had seen the test scores.
- **District C.** A lottery decided how many hours each student could attend. The students filled in the interest questionnaire in the middle of the year, after several months in the club, which aims to make reading more interesting.

| Column | Meaning |
|:------------|:------------------------------------------------------------|
| `student` | number of the student in this district |
| `club` | hours a week in the reading club |
| `interest` | rating of the student's interest in reading; higher is more |
| `reading` | score on the reading test at the end of the year |

| Set | File | Rows |
|:-:|---|--:|
| A | [club-A.csv](club-A.csv) | 300 |
| B | [club-B.csv](club-B.csv) | 300 |
| C | [club-C.csv](club-C.csv) | 300 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/reading-club-scores/club-A.csv`

Used in: Regression Analysis, chapter 14.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
