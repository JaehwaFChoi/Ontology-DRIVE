---
name: project-template
description: A folder for a whole analysis, with a form for its README, a final checklist and a table to judge the work, and a request that lets an AI try to repeat the analysis from the folder alone. Use when you start an analysis that others will read, or when you hand one over. Do not use it for data that must not leave their place, or in place of the analysis record.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: Can someone else repeat my whole analysis?
  tools: prompts
  units: ANG-027
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

Where does everything go, and would a stranger get my results from this folder alone?

## When to use, when not

Use it from the first day. Sorting files at the end is much more work, and by then nobody knows which output belongs to which version of the code.

Do not use it

- to pass on data that you may not pass on. Leave them out of the copy, and say in the README what is missing and who has it;
- in place of the record. The record (`analysis-record`) says what you decided and why; the folder holds the things themselves.

## Data needed

Your own analysis. For a first try, use one of the practice data sets.

## How to run

1. Make the folders of `prompts/project-template/assets/folders.md`. Leave out those you don't need.
2. Fill in the first two lines of `prompts/project-template/assets/readme-form.md` as `README.md`, and put the date on your plan.
3. Work. Store the output of every script under the script's name.
4. At the end, finish the README and go through `prompts/project-template/assets/final-checklist.md`.
5. Copy the folder to another place, open a new conversation and send it with `prompts/project-template/repeat-project.md`. Better still, ask a person.
6. Repair the folder, not the answer, and try again.
7. Judge the work with `prompts/project-template/assets/rubric.md`.

For an AI that uses this entry: run the code as it stands before you change anything, and say plainly which steps you had to guess.

## Output

A folder that a stranger can open, run and compare with the report.

## Checks

- The code in the folder is the code that made the stored output, with the same settings.
- The commands in the README work from the folder's top level on another computer.
- Every group name in the data is explained, also that of a group you left out.
- Each number in the report has a stored output behind it.

## Expected answer

`prompts/project-template/tests/example/` is a small project with planted gaps; its data file is `study.csv`. `prompts/project-template/tests.md` says what an AI found when it tried to repeat it.

## Reporting

One sentence says where the folder is and what it holds: "The data, code, output and record are in …". If the data can't be shared, say why.

## Record

Put the record into the folder, with the date of the last successful repeat and who made it.
