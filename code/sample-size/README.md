---
name: sample-size
description: Finds how many people a comparison of two separate groups needs, from the smallest difference that would matter, the spread of the scores, the significance level, the power and the expected loss. Use when planning a study with two groups and a numeric outcome, before the data are collected. Do not use it after the study to explain a result, or for paired scores, three or more groups, or whole classes.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: How many people do I need to compare two means?
  tools: Python, R, Google Sheets, prompts
  units: ANG-008
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

How many people per group are needed to have a good chance of noticing a difference of a given size between two means, and how precise will the answer be?

## When to use, when not

Use it before the data are collected, when

- two separate groups of the same size will be compared;
- the outcome is a number;
- you can name the smallest difference that would matter.

Do not use it when

- the data are already there. The size of the study is then a fact; report the interval of the difference instead;
- the same people are measured twice, or there are three or more groups to compare with one another: other formulas hold;
- whole classes or teams are assigned. People in one class are alike, so many more are needed than this entry says.

## Data needed

No file. Five decisions:

| Setting | Meaning | Where it comes from |
|---|---|---|
| `difference` | the smallest difference that would matter, in points | your judgment, with a reason |
| `sd` | the standard deviation of the scores within a group | an earlier study, a pilot, last year's class |
| `alpha` | the significance level, two-sided | usually 0.05 |
| `power` | the chance of a significant result if the difference is real and that large | often 0.80 or more |
| `loss` | the share of people who will have no score | your experience: absence, dropout |

## How to run

1. Write down the five decisions and the reason for each before you run anything.
2. Change only the lines under `# 1 Settings`.
3. Run the whole script.

For an AI that runs this entry:

- Use this code. Do not write your own version, and change nothing below the settings.
- Never choose `difference` for the user. If they have not named one, ask what difference would change what somebody does.
- Copy numbers only from what the code printed.
- If the code stops, give the reader its message. Do not work around it.

`sample_size_sheet.csv` holds the quick formula for a spreadsheet: type the five settings into B1 to B5 of a tab named Size, in the order of the table above. A spreadsheet has no function for the exact count.

## Output

| Label | Meaning |
|---|---|
| `difference in standard deviations` | the difference divided by the standard deviation (Cohen's d) |
| `n per group, quick formula` | from the normal curve, as in the spreadsheet |
| `n per group`, `n in all` | people **with a score**, exact |
| `chance of a significant result` | the power reached with that whole number of people |
| `half-width of the interval` | how far the interval of the difference will reach to each side, if the spread is as assumed. Its level is 1 minus `alpha` |
| `to invite per group`, `to invite in all` | more people, so that enough remain after the loss |

## Checks

- Half the difference needs about four times the people.
- A larger `sd`, a smaller `alpha` or a higher `power` needs more people.
- The quick formula gives the exact number or one less.
- Try `sd` a little larger. If the number grows beyond what you can reach, say so in the plan.

## Expected answer

`code/sample-size/tests/answers.csv` holds the answers for the settings in the script: a difference of 2 points, a standard deviation of 4. `code/sample-size/tests/tests.md` lists the other settings it was tried on, `prompts/sample-size/tests.md` the runs of the prompts.

## Reporting

> We wanted to notice a difference of [difference] points, because [reason]. With a standard deviation of [sd] ([source]), a two-sided significance level of [alpha] and a power of [power], [n] people per group are needed. We invited [invite] per group, because we expected [loss] of them to have no score.

## Record

Keep: the five decisions with their reasons, the entry and its version, the program and its version, the date, everything the code printed, and the other settings you tried.
