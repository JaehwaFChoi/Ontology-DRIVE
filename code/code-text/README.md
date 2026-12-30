---
name: code-text
description: Sorts written answers into codes with an AI, checks the file of codes that comes back and counts the codes. It gives prompts for a first list of codes and for the coding, a form for a codebook, a script that draws a sample to read, and a script that finds left-out answers and unknown codes. Use when many short written answers must become categories for an analysis. Do not use when the answers may not be given to an AI, or in place of reading them.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: How do I turn written answers into codes that I can count?
  tools: Python, R, prompts
  units: ANG-023
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

Which reasons, topics or opinions do the written answers hold, and in how many answers does each appear?

## When to use, when not

Use it for many short answers to one question, when a list of codes can be written down and each answer fits one or two of them.

Do not use it when

- the people who answered were promised that nobody else, or no outside service, would see their words;
- the answers are few: read and code them yourself;
- the answers are long texts whose meaning depends on the whole;
- a code is worth points: scoring needs a rubric and trained raters.

## Data needed

- **The answers**, a CSV file with a column `id` and a column with the text. An empty cell means that nothing was written. Remove names, places and anything else that shows who wrote an answer.
- **The codebook**, a CSV file such as `code/code-text/assets/codebook.csv`: `code`, `meaning`, `use_it_when`, `do_not_use_it_when`, `example`. The scripts read only the column `code`. Write the examples yourself; do not take them from the answers to be coded.
- **The codes** that the AI returns, a CSV file with `id`, `first` and `second`.

## How to run

1. Run `take_sample` and read the sample. Note your own list of codes.
2. Give the sample to the AI with `prompts/code-text/suggest-codes.md`. Compare its list with yours and write the codebook.
3. Two people code the same answers, each alone. Compare them with the entry `agreement`, and repair the codebook where they differ.
4. Run `take_sample` once more with `start` and `step` set to 1 and another `sample_file`. It writes the file of all answers without the empty ones. Give this file and the codebook to the AI with `prompts/code-text/code-answers.md`.
5. Run `code_text` on what comes back. Then compare the AI with a person, again with `agreement`.

For an AI that runs the scripts:

- Use this code. Do not write your own version, and change nothing below the settings.
- Copy numbers only from what the code printed.
- If the code stops, give the reader its message. Do not work around it, and do not invent a code for an answer that has none.

There is no spreadsheet version: the file check compares three files.

## Output

`take_sample` prints how many answers were written and how many are in the sample, and writes the sample to a file. It sorts the answers by id and takes every fifth, beginning with the third, or whatever `step` and `start` say.

`code_text` prints:

| Label | Meaning |
|---|---|
| `people in the file` | rows of the file of answers |
| `nothing written` | people without an answer |
| `answers with a code` | answers that were coded: all that were written |
| `answers with two codes` | answers with a second code |
| `code …` | how often the code came first, how often second, and in what share of the coded answers it appears at all |

## Checks

- `nothing written` plus `answers with a code` is `people in the file`.
- The script stops when an answer has no code, when a code belongs to no answer, and when a code is not in the codebook. Ask the AI for the answers that are missing; do not fill them in.
- With second codes, the shares add up to more than 100%.
- Look at `answers with two codes`. An AI may keep to one code although you allowed two.
- A complete file is not a right one. Whether the codes are right is a question for `agreement` and for your own reading.

## Expected answer

`examples/code-text/graph-reading/answers.csv` holds the answers for the written answers of the shared study with the codes of one AI run, `code/code-text/tests/files/ai_codes.csv`. `code/code-text/tests/tests.md` lists the difficult files the scripts were tried on, and `prompts/code-text/tests.md` what the prompts gave in five runs each.

## Reporting

Say how many people answered, how the codes were made, who or what coded, how well a person and the AI agreed and on how many answers, and in what share of the answers each code appears. Quote an answer for each code only if it can't show who wrote it.

## Record

Keep: the question, the codebook and its version, the full request, the AI with its version and date, the file of codes from every run, the answers a person coded, and every code you changed afterwards, with the reason.
