# Tests of the scripts

Written by `bank.py test`. Each script ran in an empty folder with only the file named.

| File | Expected | Result |
|---|---|---|
| box_plot: the example, three ways of teaching | `answers.csv` | Python passed, R passed |
| box_plot: a small file with one far value | `answers-box_plot-tiny.csv` | Python passed, R passed |
| box_plot: a group with too few people | stops: "Each group needs at least t" | Python passed, R passed |
| box_plot: text in a column of numbers | stops: "column holds text. Clean it first." | Python passed, R passed |
| box_plot: a group name written another way | stops: "A group in the settings is not in the data." | Python passed, R passed |
| histogram: the example, three ways of teaching | `answers-histogram.csv` | Python passed, R passed |
| histogram: a small file with one far value | `answers-histogram-tiny.csv` | Python passed, R passed |
| histogram: a group with too few people | stops: "Each group needs at least t" | Python passed, R passed |
| histogram: text in a column of numbers | stops: "column holds text. Clean it first." | Python passed, R passed |
| histogram: a group name written another way | stops: "A group in the settings is not in the data." | Python passed, R passed |
| means: the example, three ways of teaching | `answers-means.csv` | Python passed, R passed |
| means: a small file with one far value | `answers-means-tiny.csv` | Python passed, R passed |
| means: a group with too few people | stops: "Each group needs at least t" | Python passed, R passed |
| means: text in a column of numbers | stops: "column holds text. Clean it first." | Python passed, R passed |
| means: a group name written another way | stops: "A group in the settings is not in the data." | Python passed, R passed |
| means: an axis that is too short | stops: "A value lies outside the axis." | Python passed, R passed |
| scatter: the example, three ways of teaching | `answers-scatter.csv` | Python passed, R passed |
| scatter: a small file with one far value | `answers-scatter-tiny.csv` | Python passed, R passed |
| scatter: a group with too few people | stops: "Each group needs at least t" | Python passed, R passed |
| scatter: text in a column of numbers | stops: "column holds text. Clean it first." | Python passed, R passed |
| scatter: a group name written another way | stops: "A group in the settings is not in the data." | Python passed, R passed |
