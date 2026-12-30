---
name: request-frame
description: A frame for asking an AI to carry out an analysis so that the answer can be checked, with a request that finds what was left open and three follow-up questions. Use before asking any AI to analyze data, whatever the method. Do not use it in place of an analysis entry; it holds no code.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: How do I ask an AI so that I can check the answer?
  tools: prompts
  units: ANG-006
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

What has to stand in a request so that the AI answers my question, uses tested code, and gives me something I can check?

## When to use, when not

Use it every time you ask an AI to analyze data. It works with any entry of the code bank and with any AI that can read text.

Do not use it

- to find out which analysis fits: ask for a recommendation first, without data;
- in place of an analysis entry. The frame holds no code. If no entry fits your question, say so in the part ANALYSIS and treat the numbers as unchecked until you have checked them another way.

## Data needed

What you know about your study, in words: the question, how the groups were formed, what one row of the file is, the columns, how a missing value looks, and how many rows there should be. You need no data to fill in the frame. Whether you may give an AI the data itself is a separate decision, to be made first.

## How to run

1. Fill in the six parts of `prompts/request-frame/request.md`. Leave no bracket empty. If you can't fill one, you have found something to decide.
2. Paste your request into `prompts/request-frame/find-gaps.md` and send that first. It asks an AI what your request leaves open. Answer the questions that matter in the request itself.
3. Send the finished request with the analysis entry and the data file.
4. Ask the three questions of `prompts/request-frame/follow-up.md`, one at a time.

For an AI that receives the finished request:

- Run the code of the entry named under ANALYSIS. Do not write your own.
- Copy numbers only from what the code printed.
- If something is unclear or the data do not fit, stop and ask.

## Output

- From `find-gaps.md`: a list of open decisions, what the AI would assume for each, and questions to you.
- From `request.md`: the settings, everything the code printed, and a short answer.
- From `follow-up.md`: reasons and two alternatives; an explanation of one line with a prediction that you can test; two sentences that the result supports and two that go too far.

## Checks

- The settings name the columns and groups you meant.
- The numbers of rows and of missing values are the ones you wrote under DATA.
- Every number in the answer also stands in what the code printed.
- The prediction about the changed line comes true when you run the change in a copy of the script.
- You wrote your own interpretation before you read the AI's.

## Expected answer

There is no single right wording. `prompts/request-frame/tests/tests.md` says how the requests did in our runs, what passed and what did not.

## Reporting

Keep the finished request word for word. A methods section or an appendix can print it. Say which AI you used, when, and that the numbers come from the code of the entry, with its version.

## Record

Keep: every request and the full answer to it, the AI and the date, the entry and its version, what the AI recommended, what you chose, and what you rejected and why.
