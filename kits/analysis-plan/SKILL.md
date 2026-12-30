---
name: analysis-plan
description: A one-page form for deciding on an analysis before the results are known, with a prompt that finds the decisions a plan leaves open. Use before data are collected, or before anybody has looked at the results, and again when the report is written, to separate what was planned from what came later. It does not choose the analysis.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: What should I decide before I see the results?
  tools: prompts
  units: ANG-007
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

Which decisions must be made before the results are known, and where do I write them down?

## When to use, when not

Use it as soon as you know your question and your outcome. If the data are already there and you have seen results, fill it in all the same, say on the first line that you had seen them, and call the analysis exploratory.

A plan does not forbid a second look at the data. It keeps the second look apart from the first.

## Data needed

None. You need the question, the analysis (see `kits/choose-analysis`), and what you know about the people.

## How to run

1. Copy `assets/plan.md` and fill in the eight points. One page is enough.
2. Read `assets/example-plan.md`, the plan of the example study, if a point is not clear.
3. Give your plan to an AI with `prompts/review-plan.md`. It looks for decisions that are still open. You make them.
4. Try the plan on invented rows (`kits/make-fake-data`). A plan that cannot be run is not finished.
5. Save the plan with its date where you cannot change it unnoticed: send it to a colleague or your advisor.
6. When you change something later, do not touch the eight points. Fill in the table below them.

For an AI that uses this entry:

- Point at open decisions. Do not make them for the user, and do not rewrite the plan.
- Do not add analyses that the user did not ask for.
- If the user has already seen results, say that the plan cannot count as written before.

## Output

One page with eight decisions and a table for changes.

## Checks

- Could two people who read the plan come to two different numbers from the same data? Then a decision is missing.
- Is there exactly one main analysis?
- Does the rule for leaving people out use anything that is known only after the results?
- Is there an answer to "and if the condition does not hold"?

## Expected answer

`assets/example-plan.md` is a finished plan. `expected/prompts.md` says which of the eight gaps planted in a first draft five runs of the prompt found.

## Reporting

> The question, the main analysis and the rules for missing values were written down before [the data were collected]. [Changes: …] Analyses that were not planned are called exploratory.

## Record

Keep: the plan with its date, the AI's list of open decisions, what you decided for each, and the table of changes.

## Connections

- Next: `sample-size`, when the data are not there yet
- Next: `analysis-record`
