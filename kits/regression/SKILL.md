---
name: regression
description: Fits a straight line that predicts one numeric measurement from another, such as a test score from practice time, with the slope, its 95% interval and p value, a prediction for a group and for one person, a residual plot, and the row that pulls the line most. Use when there is one numeric outcome and one numeric predictor. Do not use for a yes-or-no outcome, for several predictors, for repeated scores of one person, or to show a cause.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: How much higher is one measurement when another is higher, and how well can I predict it?
  tools: Python, R, Google Sheets, prompts
  units: ANG-020
  version: "1.1"
  tested: "2026-12-30"
---

## Question answered

How much higher or lower is the outcome, on average, for each unit of the predictor, and how far can a prediction be from the truth?

## When to use, when not

Use it when every person has **one** value of a numeric outcome and of **one** numeric predictor, and the points lie around a straight line.

Do not use it when

- the plot of the residuals shows a curve or a fan: a straight line, or its interval, is wrong there;
- the outcome has two values, such as passed or failed: use `logistic-regression`;
- there is a second predictor, or groups that differ: use `multiple-regression`;
- one person has several rows;
- you only want to say how closely two things go together: use `correlation`.

The slope compares people who differ in the predictor. It does not say what would happen to one person whose predictor is changed, unless the values were assigned at random.

## Data needed

A CSV file with a header line and one row for each person, with two numeric columns. An empty cell is a missing value; a row with a missing value in either column is left out. If there is a column `id`, the code stops when an id appears twice.

## How to run

1. Put the data file beside the script `regression.py` or `regression.R`.
2. Change only the lines under `# 1 Settings`: file, outcome, predictor, and `predict_at`, a value of the predictor for which you want a prediction. The code stops when it lies outside the data.
3. Run the whole script and look at `residuals.png`.

For an AI that runs this entry:

- Use this code. Do not write your own version, and change nothing below the settings.
- Copy numbers only from what the code printed.
- If the code stops, give the reader its message. Do not work around it.

Python draws the plot with matplotlib, because the conditions of the analysis are checked on it. `regression_sheet.csv` holds the calculation for a spreadsheet: the data file starts in cell A1 of a tab named Study. It has no plot of the residuals and no Cook's distance.

## Output

| Label | Meaning |
|---|---|
| `outcome`, `predictor` | which column is predicted and which one predicts |
| `rows in the file`, `rows left out`, `n` | all rows, rows without both values, rows used |
| `predictor smallest` … `outcome largest` | the ends of each column |
| `intercept` | the prediction for a predictor of zero; often of no interest |
| `slope` | the difference in the outcome for one unit more of the predictor |
| `standard error of the slope`, `95% lower`, `95% upper` | how precisely the slope is known |
| `t`, `df`, `p` | test of whether the slope is zero in the population |
| `r squared` | share of the variance of the outcome that the line accounts for |
| `typical residual` | typical distance of a person from the line (residual standard error) |
| `prediction` | predicted outcome at `predict at` |
| `mean of such people, lower`, `upper` | 95% interval for the *mean* of all people with this predictor value |
| `one such person, lower`, `upper` | 95% interval for *one* new person with this value; always wider |
| `strongest pull, … value`, `its Cook's distance` | the predictor and the outcome of the one person whose removal changes the line most; these are values, not row numbers |
| `slope without it`, `p without it` | the result when this row is left out |

## Checks

- `outcome` and `predictor` are the right way round. Exchanging them gives another slope, with the same `r squared` and `p`.
- The smallest and largest values are possible.
- `prediction` is `intercept` plus `slope` times `predict at`.
- The points of `residuals.png` lie around zero, without a curve and without a fan.
- `slope without it` tells the same story as `slope`. If not, report both. Never leave out a person only because the result looks better.

## Expected answer

`expected/answers.csv` holds the answers for `study.csv` with the settings in the script. `expected/tests.md` lists the difficult files it was tried on.

## Reporting

Name outcome and predictor, the number of people, the slope in the units of the data with its interval, t with its degrees of freedom, p and *R*². For a prediction say whether it is about a mean or one person.

> [Predictor] predicted [outcome], *b* = …, 95% CI […, …], *t*(…) = …, *p* …, *R*² = …. Each additional [unit] went with a [outcome] … points [higher, lower] on average.

## Record

Keep: your requests, the entry and its version, the settings, the program and its version, the date, everything the code printed, the plot, and any person you left out, with the reason and the result with that person.

## Connections

- Assumes: The points lie around a straight line (look at: residuals.png)
- Assumes: No single person decides the slope (look at: slope without it)
- Instead: `logistic-regression`, when the outcome has two values
- Instead: `multiple-regression`, when there is a second predictor
- Instead: `correlation`, when you only ask how closely two things go together
- Next: `apa-results`
- Example: `examples/regression/graph-reading/`
