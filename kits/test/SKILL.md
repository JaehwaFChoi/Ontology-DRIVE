---
name: test
description: Builds a multiple-choice test that can be analyzed later - a plan of contents and levels, wrong options that each come from a named mistake, a key checked by a second solution, and a check for giveaways. Use when someone wants to write, draft or check test items with right answers. Do not use for questionnaires, for essays, or to analyze answers that people have already given.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: How do I build a test whose score says something?
  tools: Python, R, prompts
  units: ANG-010
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

Which items does the test need, does every wrong option have a reason, is the key right, and does an item give its answer away?

## When to use, when not

Use it before anyone takes the test: to plan it, to draft items with an AI, and to check the draft.

Do not use it when

- the questions have no right answer: use `kits/questionnaire`;
- people have already taken the test: use `kits/item-analysis`;
- you need many items of the same kind, or items with graphs: `kits/item-models` lets code make them;
- a decision with serious consequences for people hangs on the score. Such a test needs more than this entry: trained reviewers, a large trial and evidence for the use.

## Data needed

Two CSV files with a header line. A spreadsheet can hold both; save each tab as CSV.

**The plan**, `test_plan.csv`: one row for each cell, with the columns `content`, `level` and `items` (how many items the cell needs).

**The draft**, `test_draft.csv`: one row for each item.

| Column | Content |
|---|---|
| `item` | a short name, such as `t1` |
| `content`, `level` | the cell of the plan, in the same words |
| `stem` | the question |
| `A` … `D` | the options; an item with three options leaves `D` empty |
| `key` | the letter of the right option |
| `A_why` … `D_why` | for each wrong option the mistake that leads to it; empty for the right one |
| `solved` | what someone answered who did **not** see the key: one letter; two letters if two options are right; empty if nobody has solved the item yet |

Other columns, such as the name of a picture, are left alone.

## How to run

1. Say what the score will be used for, and fill in the plan yourself. `prompts/plan-test.md` asks an AI for objections.
2. Draft items cell by cell with `prompts/draft-items.md`. It asks for a mistake behind every wrong option.
3. Let someone solve the items who has not seen the key: a colleague, and an AI in a **new** conversation with `prompts/solve-items.md`. Delete the columns `key`, `A_why` … `D_why` and `solved` from what you give them. Write the answers into `solved`.
4. Put both files beside `check_test.py` or `check_test.R`, change only the lines under `# 1 Settings`, and run the script.
5. Have the wording read with `prompts/review-items.md`, and go through `assets/item-checklist.md` yourself, item by item.
6. Try the test with a few people: `kits/review-pilot`.

For an AI that runs this entry:

- Use this code. Do not write your own version, and change nothing below the settings.
- Copy numbers only from what the code printed.
- If the code stops, give the reader its message. Do not work around it.
- Never fill in the column `solved` from the key.

## Output

| Label | Meaning |
|---|---|
| `items`, `cells of the plan` | what was read |
| `items missing …`, `items too many …`, `items outside the plan` | how the draft differs from the plan |
| `key at A` … | how often the key is at each letter |
| `items solved a second time` | how many items have an answer in `solved` |
| `the second solution contradicts the key` | the key's letter is not among the letters in `solved` |
| `more than one right option` | `solved` holds two letters or more |
| `two equal options` | the same text twice, without regard to capitals and spaces |
| `a wrong option without a reason` | an empty `_why` for a wrong option |
| `the key is by far the longest option` | at least 1.5 times as long as every other option; change `longer` in the settings |
| `a word of the stem stands only in the key` | a word of five letters or more that is in the stem and the key and in no wrong option |
| `look at (…)` | the names of these items |
| `cell …` | a cell of the plan with too few or too many items |

## Checks

- The code compares; it does not know the answer. If the second solver makes the same mistake as the author of the key, nothing shows.
- A contradiction does not say who is wrong. Solve the item yourself.
- The last three signs are hints. A longer key is fine if the other options can't be longer without being silly.
- Not checked by code: a grammar clue, options that overlap, an answer that depends on opinion, a stem that can't be understood. The review prompt and your own eyes are for that.

## Expected answer

`expected/answers.csv` is the result for a draft of eight graph-reading items with planted faults, `answers-repaired.csv` for the repaired nine. The three graphs stand beside them as `g1.svg` to `g3.svg`. `expected/tests.md` lists all files the code was tried on. `assets/decisions.md` says what was changed in each item and why. `expected/prompts.md` says how the requests did in five runs each, and `expected/runs/` keeps every run.

## Reporting

> The test has … items on …, planned in … cells of content and level. Every wrong option represents a mistake that students make. … checked the key by solving all items without seeing it; … items were changed. In a trial with … people, ….

Say who drafted the items (you, an AI, or both), who checked them, and what was changed.

## Record

Keep: the use of the score, the plan, every version of the draft, the requests and the answers of the AI with date and model, who solved the items without the key and what they answered, what the code printed, every change and its reason.

## Connections

- Instead: `questionnaire`, when the questions have no right answer
- Instead: `item-models`, when you need many items of one kind
- Next: `review-pilot`
