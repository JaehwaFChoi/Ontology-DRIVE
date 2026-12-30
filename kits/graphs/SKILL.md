---
name: graphs
description: Draws four honest graphs of a numeric outcome in groups - histograms on one scale, box plots with every person as a dot, means with a 95% interval over the dots, and a scatter plot - and prints the numbers that each graph shows, so that a reading of the graph can be checked. Use before every analysis of means or relations, for the figure in a report, and when somebody or an AI has read a graph for you. Do not use for counts of categories or for change over time.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: What do my data look like, and does the graph show it fairly?
  tools: Python, R, Google Sheets, prompts
  units: ANG-013
  version: "1.1"
  tested: "2026-12-30"
---

## Question answered

What do the values look like in each group or together with another variable, and which numbers does the picture show?

## When to use, when not

| You ask | Script |
|---|---|
| What shape do the values have? Are there two peaks? | `histogram` |
| How do groups differ in the middle, in spread, and in unusual values? | `box_plot` |
| How far apart are the means, and how precise are they? | `means` |
| Do two numbers go together? Is one person far away? | `scatter` |

Do not use it for categories (draw bars that begin at zero), for the same people at several times (draw lines), or for a few people in each group (show the dots alone).

## Data needed

A clean CSV file with a header line and one row for each person: a numeric outcome, a column with the name of the group, and for `scatter` a second numeric column. An empty cell is a missing value; it is left out.

## How to run

1. Put the data file beside the script.
2. Change only the lines under `# 1 Settings`: file, outcome, group, the names of the groups in the order you want, the name for the axis, and the file for the picture. For `histogram` also the width of a bar; for `means` the two ends of the axis, which should be the ends of the scale. `means` stops if a value lies outside them, because its dot would not be drawn.
3. Run the whole script. It saves the picture and prints the numbers behind it.

The Python scripts need `matplotlib`, because `pandas`, `numpy`, `scipy` and `statsmodels` cannot draw. It is there in Google Colab and in most installations. The R scripts use only R.

For an AI that runs this entry:

- Use this code. Do not write your own version, and change nothing below the settings.
- Read numbers from what the code printed, not from the picture.
- Do not call a difference real, clear or significant because of a graph.
- If the code stops, give the reader its message. Do not work around it.

`graphs_sheet.csv` holds the numbers behind the graphs as formulas for a spreadsheet: the data file starts in cell A1 of a tab named Study, sorted by group. Make a column chart from the counts in T2:W11. Google Sheets (since October 2026) and Excel (since 2016) also draw a box plot. Both let you choose how the quartiles are found: choose inclusive to get the quartiles of this entry.

## Output

Every script prints `group 1`, `group 2` … with their names, then for each group:

| Script | Labels |
|---|---|
| `histogram` | `each bar begins at` (once); `n`, `people in each bar`, `mean`, `median`. A value on the border of two bars belongs to the right one |
| `box_plot` | `n`, `lowest`, `lower whisker ends at`, `first quartile`, `median`, `third quartile`, `upper whisker ends at`, `highest`, `values beyond the whiskers` |
| `means` | `n`, `mean`, `sd`, `standard error`, `95% lower`, `95% upper` (interval of this group's mean) |
| `scatter` | `people in the graph`, `people left out`, `correlation, everyone`, `farthest right` (once); `n`, `correlation`, `mean across`, `mean up` |

## Checks

- `n` is the number of people with a value in this group.
- The people in all bars of a histogram add up to `n`.
- All groups are drawn on the same scale.
- The text says what a line around a mean is. A standard deviation, a standard error and a 95% interval look the same and mean different things.
- Two intervals that overlap a little do not show that two means are the same.
- Programs have different defaults. R, `matplotlib` and a spreadsheet choose different bars for a histogram, and R puts a value on the border into the left bar. R's `boxplot` and `quantile` can give different quartiles. This entry sets both: bars that hold their left border, and quartiles as in `QUARTILE.INC`.

## Expected answer

`expected/answers.csv` holds the answers of `box_plot` for `study.csv` with the settings in the script; `answers-histogram.csv`, `answers-means.csv` and `answers-scatter.csv` those of the others. `expected/tests.md` lists the difficult files.

## Reporting

A figure needs a number, a title that says what is shown, names with units on both axes, and a note that explains every mark: what the box, the line and the dots are, and how many people each group has.

> *Note.* Dots are students. The black dot is the mean, and the line its 95% confidence interval. *n* = …, … and ….

## Record

Keep: the settings, the entry and its version, the program and its version, the date, the picture, everything the code printed, and any graph you drew and did not use, with the reason.

## Connections

- Next: `choose-analysis`
- Example: `examples/graphs/graph-reading/`
