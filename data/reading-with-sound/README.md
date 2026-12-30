# Reading with sound in the room

**These data are simulated.** No real person, school or class is in them.

Three schools each assigned students at random to four rooms, where they read the same text and took the same test. Each set is one school.

| Column | Meaning |
|---|---|
| `sound` | the sound in the room: `silence`, `music` (instrumental), `songs` or `talk` (a talk show) |
| `score` | points on the test about the text |

| Set | File | Rows |
|:-:|---|--:|
| A | [sound-A.csv](sound-A.csv) | 60 |
| B | [sound-B.csv](sound-B.csv) | 48 |
| C | [sound-C.csv](sound-C.csv) | 64 |

Each set tells the same story with another result. The book prints the answer for Set A.

Read a file straight from the web, in R with `read.csv()` or in Python with `pandas.read_csv()`:

`https://raw.githubusercontent.com/JaehwaFChoi/Ontology-DRIVE/main/data/reading-with-sound/sound-A.csv`

Used in: Introduction to Statistics, chapter 17.

License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).
