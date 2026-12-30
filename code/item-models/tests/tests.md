# Tests of the scripts

Written by `bank.py test`. Each script ran in an empty folder with only the file named.

| File | Expected | Result |
|---|---|---|
| two bar graphs | `answers-bar.csv` | Python passed, R passed |
| a bar higher than the axis | stops: "A value lies outside the axis." | Python passed, R passed |
| a file with other columns | stops: "The file needs the columns graph, label, value." | Python passed, R passed |
| a sign that SVG does not allow | stops: "Leave out the signs" | Python passed, R passed |
| two lines | `answers-line.csv` | Python passed, R passed |
| a histogram | `answers-histogram.csv` | Python passed, R passed |
| two box plots | `answers-box.csv` | Python passed, R passed |
| a first quartile above the median | stops: "The five numbers are out of order." | Python passed, R passed |
| a scatterplot | `answers-scatter.csv` | Python passed, R passed |
| which bar is larger | `answers-larger.csv` | Python passed, R passed |
| how much larger | `answers.csv` | Python passed, R passed |
| how many times as large | `answers-times.csv` | Python passed, R passed |
| a model that does not exist | stops: "model must be larger, difference or times." | Python passed, R passed |
| bars that must differ by more than the axis allows | stops: "No combination can be used." | Python passed, R passed |
| a longer axis, so that some mistakes give numbers nobody believes | `answers-axis-160.csv` | Python passed, R passed |
| a height above the axis | stops: "A height is above the axis." | Python passed, R passed |
| six items with right keys | `answers-check.csv` | Python passed, R passed |
| the same items, one wrong key and one repeated option planted | `answers-check-planted.csv` | Python passed, R passed |
