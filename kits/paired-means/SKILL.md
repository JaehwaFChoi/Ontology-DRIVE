---
name: paired-means
description: Compares two scores of the same people, such as pretest and posttest, or of matched pairs, with the mean change, its 95% interval, the paired t test and two versions of Cohen's d. Use when every person has both scores on the same scale. Do not use for two groups of different people, for three or more occasions, or to compare the change of two groups.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: How much did the same people change between two scores?
  tools: Python, R, Google Sheets, prompts
  units: ANG-011 ANG-018
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

How large is the mean change between two scores of the same people, and how precisely do we know it?

## When to use, when not

Use it when every person, or every matched pair, has two scores on the same scale.

Do not use it when

- the two scores come from different people: use `two-means`;
- there are three or more occasions: use `repeated-measures`;
- the question is whether one group gained more than another. Compare the groups directly; one significant change and one that is not do not show a difference between the groups;
- the two scores are on different scales.

## Data needed

A CSV file with a header line and one row for each person, with two numeric columns. An empty cell is a missing score. If there is a column `id`, the code stops when an id appears twice.

## How to run

1. Put the data file beside the script `paired_means.py` or `paired_means.R`.
2. Change only the lines under `# 1 Settings`: file, the columns of the first and the second score, and, if you want the people of one group only, the group column and the group to keep. For everybody, write `""` twice.
3. Run the whole script.

`paired_means_sheet.csv` holds formulas for a spreadsheet: the data file starts in cell A1 of a tab named Study, sorted by group.  The ranges and names fit the example; change them to yours.

For an AI that runs this entry:

- Use this code. Do not write your own version, and change nothing below the settings.
- Copy numbers only from what the code printed.
- If the code stops, give the reader its message. Do not work around it.

## Output

| Label | Meaning |
|---|---|
| `first score`, `second score`, `people` | which columns and which people were used |
| `pairs`, `left out` | people with both scores, and without |
| `mean`, `sd`, `correlation` | of the two scores, for the people with both |
| `mean change (2 - 1)`, `sd of the changes` | second minus first |
| `95% lower`, `95% upper` | interval of the mean change |
| `paired t`, `df`, `p` | the test of no change on average |
| `d (sd of the changes)` | the mean change divided by the spread of the changes |
| `d (sd of the scores)` | the mean change divided by the average spread of the two scores; closer to the d of two groups |
| `went up`, `stayed the same`, `went down` | number of people |

A value such as `2.3e-05` means 0.000023.

## Checks

- `df` is the number of pairs minus 1. If it is close to twice the number of people, a program has compared two groups.
- `mean change` is `mean 2` minus `mean 1`, and the interval has it in its middle.
- The two versions of d can differ much. Say which one you report.
- A p-value that is almost nothing can show as 0 in a spreadsheet. Report it as p < .001, never as 0.

## Expected answer

`expected/answers.csv` holds the answers for `study.csv` with the settings in the script. `expected/tests.md` lists the difficult files it was tried on.

## Reporting

Give both means and standard deviations, the number of pairs, the mean change with its interval, t with its degrees of freedom and p, and d with the name of its version.

> The [n] students with both scores went from *M* = … (*SD* = …) to *M* = … (*SD* = …), a mean change of … points, 95% CI […, …], *t*(…) = …, *p* ….

A change without a comparison group is not an effect of the teaching.

## Record

Keep: your requests, the entry and its version, the settings, the program and its version, the date, everything the code printed, what you chose (this comparison, the version of d) and what you rejected and why.

## Connections

- Assumes: Both scores are on the same scale (look at: design)
- Instead: `two-means`, when the two scores come from different people
- Instead: `repeated-measures`, when there are three or more occasions
- Next: `apa-results`
- Example: `examples/paired-means/graph-reading/`
