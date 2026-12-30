---
name: correlation
description: Describes how closely two numeric measurements of the same people go together, such as practice time and a test score, with a scatter plot, Pearson's r, its 95% interval and p value, and Spearman's rho beside it. Use when each person has one value of both and neither has to be predicted from the other. Do not use for groups, for repeated scores of one person, or to show that one thing causes the other.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: How closely do two measurements go together?
  tools: Python, R, Google Sheets, prompts
  units: ANG-020
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

How closely do two measurements go together, in which direction, and how precisely do we know it?

## When to use, when not

Use it when every person has **one** value of each of **two** numeric columns, and the points of the scatter plot lie around a straight line.

Do not use it when

- the plot shows a curve: *r* describes a straight line only. If the curve keeps rising or keeps falling, Spearman's rho is the better number;
- you want to say how much one value changes with the other, or to predict it: use `regression`;
- one column holds groups: compare the groups;
- one person has several rows: the rows are not separate people.

A correlation does not say which one leads to the other, or whether a third thing leads to both.

## Data needed

A CSV file with a header line and one row for each person, with two numeric columns. An empty cell is a missing value; a row with a missing value in either column is left out. If there is a column `id`, the code stops when an id appears twice.

## How to run

1. Put the data file beside the script `correlation.py` or `correlation.R`.
2. Change only the lines under `# 1 Settings`: file, and the names of the first and the second column. The first one goes on the horizontal axis of the plot.
3. Run the whole script. Look at `scatter.png` before you read the numbers.

For an AI that runs this entry:

- Use this code. Do not write your own version, and change nothing below the settings.
- Copy numbers only from what the code printed.
- If the code stops, give the reader its message. Do not work around it.

Python draws the plot with matplotlib, because a correlation without its plot can mislead. `correlation_sheet.csv` holds the calculation for a spreadsheet: the data file starts in cell A1 of a tab named Study. It has no Spearman's rho.

## Output

| Label | Meaning |
|---|---|
| `first`, `second` | the two columns |
| `rows in the file`, `rows left out`, `n` | all rows, rows without both values, rows used |
| `first smallest` … `second largest` | the ends of each column |
| `r` | Pearson's correlation, from -1 to 1 |
| `95% lower`, `95% upper` | 95% confidence interval of `r` (Fisher's method) |
| `t`, `df`, `p` | test of whether `r` is zero in the population |
| `Spearman rho` | the correlation of the ranks |

A value such as `2.3e-05` means 0.000023.

## Checks

- `n` plus `rows left out` is `rows in the file`.
- The smallest and largest values are possible. A code such as 999 for a missing value shows up here.
- The sign of `r` agrees with the plot.
- `r` and `Spearman rho` are close. If not, look for a curve or a point far from the rest.
- If the people belong to groups, look at the plot of each group too: groups that differ in both columns can make or hide a correlation.

## Expected answer

`expected/answers.csv` holds the answers for `study.csv` with the settings in the script. `expected/tests.md` lists the difficult files it was tried on.

## Reporting

Name the two measurements, the number of people, *r* with its degrees of freedom and interval, and p. Say how many rows were left out. Write *p* < .001 for a smaller p.

> [First] and [second] were [weakly, moderately, strongly] and [positively, negatively] related, *r*(…) = …, 95% CI […, …], *p* …. Students with more [first] tended to have [higher, lower] [second].

"Tended to have" describes; "raised", "led to" and "improved" claim a cause.

## Record

Keep: your requests, the entry and its version, the settings, the program and its version, the date, everything the code printed, the plot, what you chose (Pearson or Spearman) and what you rejected and why.

## Connections

- Assumes: The points lie around a straight line (look at: Spearman rho)
- Instead: `regression`, when you want to predict
- Instead: `two-means`, when one column holds groups
- Next: `apa-results`
- Example: `examples/correlation/graph-reading/`
