---
name: insight
description: Helps to find out what results allow you to say. It sorts statements into result, interpretation, guess and wrong, asks an AI to argue for other explanations, and ends in three things you can say and one you can't. Use after the results are written and before the discussion, best with several results of one study together. Do not use it to choose an analysis or to find a story for results that are not clear.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: What do my results allow me to say?
  tools: prompts
  units: ANG-025
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

Which of my sentences do the data support, which only might be true, and what else could explain the same numbers?

## When to use, when not

Use it when the results are fixed and you begin to think about what they mean. Write your own interpretation first; without it you can't find out what you had missed.

Do not use it

- to collect many explanations and take the most pleasing one;
- as evidence. An explanation from an AI is an idea to check, whoever finds it convincing.

## Data needed

None. You need the printed output, how the study was done, and your own sentences.

## How to run

1. Write down what you think the results mean, in single sentences, each with a number.
2. Sort them yourself: result, interpretation, guess, wrong. Then send them with `prompts/sort-statements.md` and compare.
3. Choose the sentence that matters most to you and send it with `prompts/other-side.md`. The AI argues against it.
4. Run every check that your data allow. For the others, write down which data would be needed.
5. Fill in `assets/claims-form.md`.

For an AI that uses this entry: name the line of the output or the fact about the study behind each judgment. Do not invent facts about the study, and do not call something shown that is only possible.

## Output

A page with three statements and what they rest on, one that you can't make, the size of the finding for the people concerned, the strongest other explanation, and limits that belong to this study.

## Checks

- Each of the three statements would be false if some line of the output were different. If not, it is not a finding.
- A statement about a cause rests on how the study was done, not on a *p* value.
- Each limit would be untrue of most other studies.
- A check from the AI that uses a variable which came after the start of the teaching, such as time spent, can't settle the question. Such a variable may be part of the effect.

## Expected answer

Judgments differ at the border between result and interpretation. `expected/prompts.md` says where our runs agreed.

## Reporting

In the discussion, keep the three kinds apart in your wording: "was", "suggests", "might". Name the strongest other explanation yourself, before a reader does.

## Record

Keep your sentences as you wrote them before you asked, the answers of the AI, what you checked, and what you took over.

## Connections

- Next: `project-template`
