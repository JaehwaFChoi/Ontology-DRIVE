---
name: review-pilot
description: Tries a multiple-choice test with a few people and turns the export of an online form into a clean answer file with the option each person chose. Use for a small trial before the real test, or to convert form answers for an item analysis. Do not use the trial's numbers to judge how good an item is, and never take answers invented by an AI for answers of people.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: Does my test work with real people, and is its answer file ready?
  tools: Python, R, prompts
  units: ANG-010
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

Do people understand the items, and does the form give me a file that I can analyze?

## When to use, when not

Use it after the draft has been checked (`instruments/test`) and before the real group takes the test. Five to fifteen people like those who will take it are enough.

Use only the script, without the trial, when you have the export of a form and need the answer file for `code/item-analysis`.

Do not use it

- to decide from ten answers how hard an item is. Talk with the people instead;
- with people who will take the real test later;
- for a questionnaire without right answers.

## Data needed

- **The export** of the form as CSV: one row for each person, one column for each item, and one column with a **code** for the person, such as `P07`. No names. The heading of an item is its name (`t1`), or starts with its name and a point (`t1. How many …`). The cells hold the text of the chosen option, or its letter.
- **The test**, as in `instruments/test`: a CSV file with the columns `item`, `stem`, `A` … `D` and `key`.

A form that stores only "right" or "wrong" is of no use here. You could never find out which mistake was made.

## How to run

1. Start every question in the form with the item's name: `t1. How many …`. Then two items with the same stem can't be mixed up.
2. Answer the form yourself twice: once with every key, once with A everywhere. Look at the export.
3. Let the people of the trial work alone. Afterwards go through the items with them, using `prompts/review-pilot/questions-for-trial.md` to prepare your questions.
4. Put the export and the test beside `trial_answers.py` or `trial_answers.R`, change only the lines under `# 1 Settings`, and run the script.
5. Decide what to do with each line under `look at`, change the file or the form, and run it again.

To try the form and the code before you have people, you may use invented answers (`prompts/review-pilot/invent-answers.md`). **They test the form and the code, nothing else.** Delete them before the first person answers.

For an AI that runs this entry:

- Use this code. Do not write your own version, and change nothing below the settings.
- Copy numbers only from what the code printed.
- If the code stops, give the reader its message. Do not work around it.
- Do not delete a person or change an answer. Say what you see and let the reader decide.

## Output

| Label | Meaning |
|---|---|
| `people`, `items` | rows and items read |
| `answers left blank` | empty cells |
| `answers that are not an option` | a text that equals none of the options, often because the test was changed after the form was made. It becomes a blank |
| `people who stand in the file twice` | rows with a code that came before |
| `people with one letter everywhere` | A on every item, for example |
| `options nobody chose` | how many options have no answer at all |
| `right answers t1` … | how many had item t1 right |
| `look at (…)` | the items, people or options meant |

The code writes `answers.csv` (`id` and one column of letters for each item) and `key.csv` (`item`, `key`). `code/item-analysis` reads both.

## Checks

- `people` is the number of people you asked.
- Take one person and compare three letters with the export by hand.
- An item that almost everyone had right or wrong is a reason to look at its key and its wording. It is not yet a finding.
- An option nobody chose among ten people may still be chosen by some of two hundred.

## Expected answer

`code/review-pilot/tests/answers.csv` is the result for the export in `code/review-pilot/tests/files/trial_export.csv`. **Nobody gave these answers.** A program invented them, with faults on purpose: one person sent the form twice, one chose A everywhere, one cell is blank, and one text fits no option. `prompts/review-pilot/tests.md` says how the request for invented answers did, and `code/review-pilot/tests/runs/` keeps every run.

## Reporting

> Before the study, … people who did not take part in it tried the test and then talked through it with us. We changed … items, because ….

Never report invented answers as a trial.

## Record

Keep: the date, how many people tried the test and how you chose them, the version of the test, what they said about each item, what the code printed, every row you removed and why, every change to an item and its reason. If you used invented answers, say which file they were in and that it was deleted.
