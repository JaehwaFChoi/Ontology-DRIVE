---
name: apa-results
description: Helps to write a results section in APA style from printed output, one paragraph for each question, and to find sentences that say too much or leave something out. Also holds a form for saying what an AI did. Use when the analyses are done and their output is stored. Do not use it to choose an analysis, to calculate, or to write the discussion.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: How do I write my results so that readers can believe and repeat them?
  tools: prompts
  units: ANG-024
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

How do I turn output into paragraphs that say what was found, how large it is, and no more?

## When to use, when not

Use it when the output of every analysis is stored in a file and you have written down your own interpretation.

Do not use it

- before the analysis is finished. A text that is already written makes it hard to see a result that doesn't fit;
- to let the AI join your paragraphs or shorten the section without a check afterwards. After every change, run `check-numbers` again;
- for the discussion. What the results mean belongs to the entry `insight`.

## Data needed

None. You need the printed output, a few facts about the study, and, for the check, your section.

## How to run

1. Read `prompts/apa-results/assets/section-order.md`: the order of a results section and of a paragraph.
2. Write each paragraph yourself, or let an AI draft it with `prompts/apa-results/write-paragraph.md` and change it until it is yours.
3. Put the paragraphs in the order of your questions, the planned one first. Do this by hand.
4. Send the section and the output with `prompts/apa-results/check-section.md` and decide for each remark.
5. Run the entry `check-numbers`.
6. Say what the AI did. `prompts/apa-results/assets/ai-statement.md` has a form for it.

For an AI that uses this entry: use only numbers that stand in the output or in the reader's description. If one is missing, say which. Give no reason for a result.

## Output

Paragraphs that each hold the finding in words, the numbers of the groups, the size with its interval, the test, and the people who are missing.

## Checks

- Every number stands in the output (`check-numbers`).
- Every finding has a size and an interval, not only *p*.
- No sentence has "because", unless the study was made to show the reason.
- The analyses you did not plan are called so.
- The word "significant" never stands for "large" or "important".

## Expected answer

There is no single right paragraph. `prompts/apa-results/tests.md` says how the two requests did in our runs, and what we changed in one of them.

## Reporting

Say in the method section which AI was used, in which version, when and for what. The rules of universities and journals differ; look up yours.

## Record

Keep the output that each paragraph rests on, the requests with their full answers, and a note of the sentences that came from the AI.
