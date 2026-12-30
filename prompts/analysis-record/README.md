---
name: analysis-record
description: Keeps a short record of an analysis done with an AI, so that another person can repeat it and follow the decisions, and checks such a record for gaps. Use when you start an analysis, before you write the report, or when somebody asks how a result came about. It holds no data and does no calculation.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: What do I have to write down so that others can follow my analysis?
  tools: prompts
  units: ANG-011
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

Could someone else, with my data and this record alone, get my results and understand my decisions?

## When to use, when not

Use it for every analysis that ends in a report, a thesis or a decision. Start it before the first request to an AI, because what you planned can't be written down afterwards.

Do not use it as a store for data, or for names or other details about people. It should be possible to give the record away.

## Data needed

None. You need your requests to the AI with its full answers, the code with its settings, and the printed output.

## How to run

1. Copy `prompts/analysis-record/assets/record-form.md` into your project folder.
2. Fill in *Question and plan* before you look at any result.
3. Add to the other parts while you work. One line for each decision is enough.
4. Send the finished record with `prompts/analysis-record/check-record.md` to an AI, and fill the gaps that it finds yourself.

For an AI that uses this entry: ask for what is missing. Never fill a part with a guess, and never write down a reason that the reader has not given.

## Output

A page with eight parts: question and plan, data, code, AI, chosen, not chosen, checked, written by the AI.

## Checks

- Every number in the report can be found in the printed output that the record names.
- *Not chosen* is not empty. If it is, ask yourself what else was possible.
- The requests stand there word for word, not as a summary.
- The model has its exact name and a date. The same product gives other answers a few months later.

## Expected answer

`prompts/analysis-record/tests/example.md` is a poor record and `prompts/analysis-record/tests.md` says which gaps an AI found in it, in five runs. A finished record stands at the end of the chapter *Comparing Two Means*.

## Reporting

One or two sentences in the methods section say which AI was used, in which version, when and for what, and where the record can be read. Rules differ between journals and universities; look up yours.

## Record

This entry is the record. Keep it beside the data and the code, and give it a date when you change it.
