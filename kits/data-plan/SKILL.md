---
name: data-plan
description: Turns the words of a research question into columns of a data file and describes the file in a codebook that a person and an AI can read. Holds a variable table, a codebook form and a prompt that drafts a codebook and asks about everything it was not told. Use before data are collected, or when a file has columns that nobody has described. It does not clean data.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: What should my data file look like?
  tools: prompts
  units: ANG-008
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

Which columns do I need, what does each hold, and how do I tell others?

## When to use, when not

Use it before you make a form or a spreadsheet for data, and before you give an AI any request about a data file. An AI that does not know what a column means guesses from its name.

It does not find or repair errors in a file, and it does not say how many people you need (`kits/sample-size`).

## Data needed

Your question in one sentence. For an existing file: its column names. The prompt needs no row of data.

## How to run

1. Underline the words of your question that need data. Give each a row in `assets/variables.csv`.
2. Decide what one row of the file is: one person, or one person on one occasion.
3. Fill in `assets/codebook.md`. Use short column names in small letters, without spaces.
4. If you have a file but no codebook, use `prompts/draft-codebook.md`. Answer the AI's questions from what you know, not from what sounds likely.
5. Keep the codebook beside the data file and give both to whoever analyzes the data.

For an AI that uses this entry:

- Do not guess the meaning of a column, a code or a unit. Write ASK and a question.
- Do not ask for rows of the data.

## Output

A table of variables and a codebook.

## Checks

- Every word of the question that needs data has a column.
- Every column has possible values. A value outside them is an error or a gap in the codebook.
- One column holds one thing. `12 (late)` is two things.
- A missing value is an empty cell, never 0 or 99.
- Somebody who does not know the study can say what one row is.

## Expected answer

`expected/prompts.md` says how five runs of the prompt answered for the example study, and which columns they guessed.

## Reporting

Name the outcome with its range, the groups, and what one row was. Say which variables were calculated from others.

## Record

Keep: the variable table, the codebook with its version, and the questions the AI asked with your answers.

## Connections

- Next: `clean-data`
- Next: `make-fake-data`, when the real data may not go into an AI
