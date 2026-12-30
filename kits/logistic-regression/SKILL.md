---
name: logistic-regression
description: Predicts an outcome with two values, such as passed or not, from a group and numeric predictors, with coefficients, odds ratios, 95% intervals, p values and predicted probabilities for a person you describe. Use when each person has one yes-or-no outcome. Do not use for a numeric outcome, for more than two outcomes, for repeated outcomes of one person, or when one group has no yes or no no.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: Which people are more likely to have a yes-or-no outcome, such as passing?
  tools: Python, R, Google Sheets, prompts
  units: ANG-022
  version: "1.1"
  tested: "2026-12-30"
---

## Question answered

How do the chances of the event differ between groups and between people with other values of a predictor, and what is the probability for a given person?

## When to use, when not

Use it when every person has **one** outcome with **two** values, belongs to **one** group, and has values of numeric predictors that you chose before looking at the result.

Do not use it when

- the outcome is a number that was cut into two, such as a score with a pass mark, and the number is there: analyzing the number says more. Use this entry only when the question is about passing itself;
- there are three or more outcomes, or one person has several rows;
- the event, or its opposite, is rare: with fewer than about ten of the rarer outcome for each predictor the results are shaky;
- in one group everybody, or nobody, had the event: the code stops, because no odds ratio exists.

## Data needed

A CSV file with a header line and one row for each person: a column with two values (words or 0 and 1), a column with the name of the group, and any number of numeric predictors. An empty cell is a missing value; such a row is left out. If there is a column `id`, the code stops when an id appears twice.

## How to run

1. Put the data file beside the script `logistic_regression.py` or `logistic_regression.R`.
2. Change only the lines under `# 1 Settings`:
   - `file`, `outcome`, `group`;
   - `event`: the value of the outcome whose probability you want, such as `yes`;
   - `reference`: the group with which the others are compared;
   - `numbers`: the numeric predictors, separated by commas; `""` for none;
   - `predict_at`: one value for each of them, in the same order, for the person whose probability you want.
3. Run the whole script.

For an AI that runs this entry:

- Use this code. Do not write your own version, and change nothing below the settings.
- Copy numbers only from what the code printed.
- If the code stops, give the reader its message. Do not work around it.

A spreadsheet has no function for this method. `logistic_regression_sheet.csv` only checks: from the coefficients that the code printed it calculates the probability of one person again.

## Output

| Label | Meaning |
|---|---|
| `outcome`, `event` | the column, and the value that counts as the event |
| `predictor 1`, `predictor 2` … | what the numbers 1, 2 … below stand for |
| `rows in the file`, `rows left out`, `n`, `n with the event` | all rows, rows with a missing value, rows used, people with the event |
| `rarer outcome for each predictor` | the smaller of the two outcome counts, divided by the number of predictors |
| `b …`, `standard error …`, `z …`, `p …` | coefficients in log-odds, and their (Wald) tests |
| `odds ratio …`, `95% lower …`, `95% upper …` | by how much the **odds** are multiplied for one unit more, or for this group instead of the reference group, with a 95% (Wald) interval |
| `chi-square of the model`, `df of the model`, `p of the model` | test of all predictors together |
| `McFadden R squared` | a measure for comparing models; not a share of variance |
| `predict at, …` | the values used for the probabilities below |
| `observed share of …` | share of each group that had the event |
| `predicted probability of …` | probability for a person of each group with the values in `predict at` |

## Checks

- `event` is the value you meant. The other value turns every sign round and makes every odds ratio its inverse.
- An odds ratio is not a ratio of probabilities. Read differences in chance from the predicted probabilities.
- The probability can be calculated again from the coefficients, by hand or in the spreadsheet.
- `rarer outcome for each predictor` is about ten or more.
- Programs made for prediction, such as `LogisticRegression` in scikit-learn, make the coefficients smaller unless told not to. R's `confint` gives another kind of interval (profile likelihood) than the Wald interval here.
- The code stops when the search for the coefficients did not come to rest, and when a predicted probability is 0 or 1. Python and R only warn, or say nothing.
- If the code stops because the outcomes can be told apart, with or without error, do not look for a program that gives a number.

## Expected answer

`expected/answers.csv` holds the answers for `study.csv` with the settings in the script. `expected/tests.md` lists the difficult files it was tried on.

## Reporting

Say what the event is, how many people had it, which predictors were in the model and who chose them. Give each odds ratio with its interval and p, and translate the result into probabilities for people you describe.

> The odds of [event] were … times as high for [group] as for [reference], 95% CI […, …], *p* …, with [pretest] held constant. For a student with a pretest of …, the predicted probability was … with [group] and … with [reference].

Never write "… times as likely" for an odds ratio.

## Record

Keep: your requests, the entry and its version, the settings (above all the event and the reference group) of every model you ran, the program and its version, the date, everything the code printed, and what you rejected and why.

## Connections

- Assumes: About ten of the rarer outcome for each predictor (look at: rarer outcome for each predictor)
- Instead: `multiple-regression`, when the outcome is a score that was cut in two
- Next: `apa-results`
- Example: `examples/logistic-regression/graph-reading/`
