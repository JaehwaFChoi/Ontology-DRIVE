---
name: questionnaire
description: Makes a short questionnaire whose answers can be added up to one score, from a definition through drafted and criticized statements to a data file, and checks the collected answers with reverse scoring, item statistics and Cronbach's alpha. Use when you want to measure an opinion, feeling or habit with several agree/disagree statements, or when you have the answers to such statements. Do not use for a test with right and wrong answers, or for single questions that stand on their own.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: How do I make a short questionnaire, and do its statements belong together?
  tools: Python, R, Google Sheets, prompts
  units: ANG-009 ANG-014
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

First part: which statements would let people tell you about one thing, so that their answers can be added? Second part, after people have answered: do the statements belong together, and which one doesn't fit?

## When to use, when not

Use it for something that people can judge about themselves, asked with several statements and one set of answers, such as 1 (strongly disagree) to 5 (strongly agree).

Do not use it when

- the answers are right or wrong: that is a test;
- each question stands on its own, such as age or hours of sleep;
- a good questionnaire for your purpose exists and you may use it. Look first, and check that it is real: an AI can name one that does not exist;
- the score would decide about a single person. A few statements are not precise enough for that.

## Data needed

To make a questionnaire: a definition in one or two sentences, who will answer, what the score is for, and the number of statements for each part.

To check the answers: a CSV file with a header line and one row for each person.

- one column for each statement, holding the **number** of the answer as it was given, before any turning;
- an empty cell for a missing answer;
- if there is one, a column `id`.

## How to run

**Make it**

1. Fill in the request `prompts/draft-items.md` and send it. Ask for three times as many statements as you need.
2. Choose. Take statements from the draft, change them, or write your own. Keep the number planned for each part.
3. Send your choice with `prompts/critique-items.md`, and go through `assets/item-checklist.md` yourself.
4. Write down for each statement where it came from, what you changed and why. `assets/decisions.md` shows this for our example.
5. Ask a few people of the group to say in their own words what each statement means. No AI can do this for you.
6. Fix the wording, give it a version number, and store the version with the answers.

**Check the answers**

1. Put the data file beside `questionnaire.py` or `questionnaire.R`.
2. Change only the lines under `# 1 Settings`: file, items, the turned items (those worded in the opposite direction), the lowest and highest answer, and how many answers a person needs for a score.
3. Run the whole script.

For an AI that runs this entry:

- Use this code. Do not write your own version, and change nothing below the settings.
- Copy numbers only from what the code printed.
- If the code stops, give the reader its message. Do not work around it.
- Do not make up answers of people to test whether a statement works. Invented answers can test the form and the code, nothing else.

`questionnaire_sheet.csv` holds the same check as formulas. The data file starts in cell A1 of a tab named Study. The columns, the turned items and the numbers 7 and 8 in the formulas for alpha fit the example; change them to yours.

## Output

`c1` stands for the first item in the settings, and so on. Item statistics use the people who answered every item, after turning.

| Label | Meaning |
|---|---|
| `turned items` | the items whose answers the code turned around. Don't turn them yourself as well |
| `people with answers` | people who answered at least one item |
| `all items answered` | people who answered every item |
| `missing answers` | empty cells among the people with answers |
| `same answer to every item` | people who gave one answer all the way down, before turning |
| `c1 mean`, `c1 sd` | mean and standard deviation of the item |
| `c1 with the rest` | correlation of the item with the sum of the other items |
| `alpha without c1` | alpha if this item were left out |
| `alpha` | Cronbach's alpha of all items |
| `people with a score` | people with enough answers for a score |
| `score mean`, `score sd` | the score is the mean of a person's answers after turning |

## Checks

- `turned items` are exactly those worded in the opposite direction.
- An item with a **negative** correlation with the rest was probably turned by mistake, or not turned. Read its wording before anything else.
- `all items answered` is much smaller than `people with answers`? Then the item statistics describe only some of your people.
- Look at the rows of people who gave the same answer to every item. With statements in both directions, that answer contradicts itself, unless it is the middle one.
- A high alpha says that the items go together. It does not say that they measure one thing, or the thing you meant.
- Programs treat missing answers differently. This entry uses complete rows for alpha; a program that uses every pair of answers gives a slightly different number.

## Expected answer

`expected/answers.csv` holds the answers for `study.csv` with the settings in the script; the statements are in `assets/confidence-in-graphs.md`. `expected/tests.md` lists the difficult files. `expected/prompts.md` says how the two requests did in five runs each, and `expected/runs/` keeps every run.

## Reporting

Say what the score is meant to show, the number of statements and of turned ones, the answer scale, where the statements came from, alpha with the number of people it rests on, what you changed after the answers came in, and how you treated missing answers. Say which evidence you have that the score means what you say, and which you don't have.

> Confidence was measured with [number] statements written for this study ([number] worded in the opposite direction and reversed), answered from 1 (*strongly disagree*) to 5 (*strongly agree*). The score is the mean of the answers of people who answered at least [number] statements. Cronbach's alpha was … (*n* = … with all answers).

## Record

Keep: the definition and the plan, both requests with their answers, the decision for each statement, the version of the wording, the settings, the program and its version, and everything the code printed.

## Connections

- Instead: `test`, when the answers are right or wrong
- Next: `correlation`, when the statements belong together
- Example: `examples/questionnaire/graph-reading/`
