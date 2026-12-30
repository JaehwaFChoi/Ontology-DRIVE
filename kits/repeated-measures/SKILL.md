---
name: repeated-measures
description: Compares three or more scores of the same people, such as pretest, posttest and follow-up, with a repeated-measures analysis of variance, the Greenhouse-Geisser and Huynh-Feldt corrections, paired comparisons with Bonferroni's correction and a look at who is missing. Use when every person was measured on the same scale at each occasion. Do not use for different people on each occasion, for only two occasions, or to compare the change of several groups.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: Did the scores of the same people change over three or more occasions?
  tools: Python, R, Google Sheets, prompts
  units: ANG-018
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

Do the means of the same people differ between occasions, and between which occasions?

## When to use, when not

Use it when the same people have a score on the same scale at three or more occasions, or under three or more conditions.

Do not use it when

- there are only two occasions: use `paired-means`;
- different people were measured on each occasion: use `one-way-anova`;
- the question is whether several groups changed differently: that needs an analysis with groups and occasions together, such as a multilevel model. The means that this entry prints for each group are for looking only;
- many people miss an occasion. This analysis drops every person with a missing score.

## Data needed

A CSV file with a header line and one row for each person:

- a column that names the person, each name once;
- one numeric column for each occasion (an empty cell is a missing score);
- if you like, a column with a group. It is used only to count who is missing and to print means.

If your file has one row for each score, make a table with one row for each person first.

## How to run

1. Put the data file beside the script `repeated_measures.py` or `repeated_measures.R`.
2. Change only the lines under `# 1 Settings`: file, the column that names the person, the columns of the occasions in their order in time, and the group, or `""`.
3. Run the whole script.

`repeated_measures_sheet.csv` holds formulas for a spreadsheet: the data file starts in cell A1 of a tab named Study, sorted by group.  The ranges and names fit the example; change them to yours.

For an AI that runs this entry:

- Use this code. Do not write your own version, and change nothing below the settings.
- Copy numbers only from what the code printed.
- If the code stops, give the reader its message. Do not work around it.

## Output

| Label | Meaning |
|---|---|
| `occasion 1`, … | which column belongs to which number |
| `people with every score`, `people left out` | who is in the analysis and who is not |
| `rows in the long table`, `people in the long table` | the count after reshaping: rows must be people times occasions |
| `mean 1`, `sd 1`, … | means and standard deviations of the people in the analysis |
| `SS occasions`, `SS people`, `SS error` | the variation split in three: between occasions, between people, and what is left |
| `F`, `p without correction` | the test that assumes sphericity |
| `Greenhouse-Geisser epsilon`, `p (GG)` | the size of the correction, from 1 (none) down, and the corrected test. **Report this one** |
| `Huynh-Feldt epsilon`, `p (HF)` | a milder correction |
| `partial eta squared` | SS occasions divided by itself plus SS error |
| `change (2 - 1)`, `Bonferroni lower`, `upper`, `p` | mean change between two occasions, with interval and p corrected for all pairs |
| `left out, with score 1`, `left out, mean 1` | how many of the people left out have a score at this occasion, and its mean |
| the lines that begin with a group's name | who is in and out, and the means, for each group |

A value such as `2.3e-05` means 0.000023.

## Checks

- `rows in the long table` is `people with every score` times the number of occasions.
- `df error` is the number of people minus 1, times the number of occasions minus 1. If it is close to the number of all scores, a program has treated the scores as different people.
- Neither correction changes F. If two programs give one F and different p, one has corrected and the other not.
- R's `aov` and Python's `AnovaRM` print no correction.
- The mean of an occasion here can differ from the mean of everybody who was there, because people with a missing score are left out.

## Expected answer

`expected/answers.csv` holds the answers for `study.csv` with the settings in the script. `expected/tests.md` lists the difficult files it was tried on.

## Reporting

Say how many people had every score and how many were left out. Give the means and standard deviations of the occasions, F with the corrected degrees of freedom, p, the epsilon with its name, and partial eta squared. Then the changes with their intervals, and the correction used.

> Scores differed between the occasions, *F*(…, …) = …, *p* …, partial η² = … (Greenhouse-Geisser correction, ε = …). They rose by … points from pretest to posttest, 95% CI […, …], ….

A change over time without a comparison group is not an effect of the teaching. Other things happened in the same weeks.

## Record

Keep: your requests, the entry and its version, the settings, the program and its version, the date, everything the code printed, what you chose (the correction, the comparisons) and what you rejected and why.

## Connections

- Assumes: Similar spreads of the changes between occasions (look at: Greenhouse-Geisser epsilon)
- Instead: `paired-means`, when there are only two occasions
- Instead: `one-way-anova`, when different people were measured
- Next: `apa-results`
- Example: `examples/repeated-measures/graph-reading/`
