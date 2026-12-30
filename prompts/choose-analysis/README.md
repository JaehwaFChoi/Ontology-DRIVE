---
name: choose-analysis
description: Finds the analysis that answers a research question, from four facts about the data (kind of outcome, number of groups, same people or different people, number of predictors), and the entry of the bank that runs it. Use when somebody has a question and data, or a plan for data, and does not know which analysis fits. It does not check whether the data meet the conditions of the analysis.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: Which analysis answers my question?
  tools: prompts
  units: ANG-007
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

Which analysis fits a question, and which entry runs it?

## When to use, when not

Use it before you look at the results of any analysis, best before the data are collected.

It is not a way to find an analysis that gives a significant result. It does not cover factor analysis, models for classes within schools, or analyses of survival times. If no row of the table fits, say so and ask somebody who knows.

## Data needed

No data. One question, and four facts:

1. **The outcome.** Is it a number, a yes or no, a category, or written text?
2. **The groups.** How many groups or occasions are compared? None, if the question is about a relationship.
3. **The people.** Does each person appear once, or were the same people measured again?
4. **The predictors.** How many variables are used to predict the outcome?

## How to run

1. Write the question in one sentence that names the people, the outcome and what is compared.
2. Answer the four questions yourself.
3. Find the row in `prompts/choose-analysis/assets/table.csv`.
4. Give the question to an AI with `prompts/choose-analysis/recommend.md`, without telling it which row you found.
5. Compare. If the two differ, find out which of the four facts was read differently.

For an AI that uses this entry:

- Ask for a missing fact. Do not assume it.
- Name the analysis that fits and at least one other that could be defended, with the reason for each.
- Recommend an entry of the bank when there is one. Do not calculate anything.

## Output

One analysis with its reason, one alternative with the case in which it is better, and a list of what must be true of the data.

## Checks

- Does the analysis use the outcome that the question names, in the form in which it was measured? Turning a score into passed or failed throws information away.
- Were the same people measured again? Then an analysis for separate groups is wrong.
- Does the question name one comparison? Then a test of all groups at once does not answer it.
- Fitting the question is not the same as fitting the data. Look at the conditions in the entry that you chose.

## Expected answer

`prompts/choose-analysis/tests.md` says how five runs of the prompt answered for the example study.

## Reporting

> [Analysis] was used to answer whether [question], because [outcome] is [kind] and [each person has one value / the same people were measured … times].

## Record

Keep: the question, the four facts, the row you found, the AI's recommendation, the analysis you chose, the one you rejected, and why.
