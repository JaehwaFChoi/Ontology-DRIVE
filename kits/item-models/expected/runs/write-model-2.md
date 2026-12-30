---
date: '2026-12-30'
model: claude-sonnet-5-6
where: Claude Code, a fresh agent that saw only the request and the files named here and could run Python
request: |
  Here is a multiple-choice item that works:

  The item is about a bar graph with two bars. Tuesday is 24, Friday is 8. The vertical axis shows the number of visitors from 0 to 50, with a number every 10 and a light line every 2.

  The graph shows the number of visitors at a zoo on two days. How many more visitors were there on Tuesday than on Friday?

  A) 16 (right)
  B) 8
  C) 32
  D) 24

  I want to make many items like it with code. Do not write any items. Write the item model:

  1. The stem, with a name in curly brackets for each part that changes.
  2. A table of these parts: what may be put in, and what must stay as it is.
  3. A rule that gives the right answer from the changing parts.
  4. For each wrong option, the mistake a person makes, and a rule that gives the option from the same parts.
  5. The combinations that must be left out, each with the reason. Think of options that become equal, values that can't be read from the material, and answers that look odd beside the others.

  Then work through one example by hand: choose values, and show the right answer and each wrong option from your rules.
files: none
---

One thing first: in your item, **B = 8 has two possible explanations**. It is Friday's value, and it is also what a student gets by counting the 8 light-line gaps between the bars as 1 each instead of 2. The model below leaves such cases out, so your pair (24, 8) would not be generated.

## 1. Stem

> The graph shows the number of visitors {place} on two days. How many more visitors were there on {day_more} than on {day_less}?

The graph has two bars, labelled {day_more} and {day_less}, with heights {a} and {b}.

## 2. Parts

| Part | What may be put in | What must stay as it is |
|---|---|---|
| {place} | "at a zoo", "at a museum", "at a library", "at an aquarium", "at a swimming pool" | Includes its preposition and article. The thing counted is always visitors. |
| {day_more} | Any day of the week | Names the taller bar and comes first in the question. |
| {day_less} | Any other day of the week | Names the shorter bar. |
| {a} | Even whole number, limited by section 5 | Height of the {day_more} bar. |
| {b} | Even whole number, limited by section 5 | Height of the {day_less} bar. |
| Graph | Bars appear in week order, so the taller one may be left or right | Two bars; vertical axis 0 to 50, a number every 10, a light line every 2; no values printed on the bars. |

## 3. Right answer

**Key = a − b**

## 4. Wrong options

| Option | Mistake | Rule |
|---|---|---|
| Shorter bar | Reads the {day_less} bar and stops, without comparing | b |
| Sum | Adds the two values instead of finding the difference | a + b |
| Taller bar | Reads the {day_more} bar and takes "how many" to mean that day's total | a |

Shuffle the four options, so the right answer is not always A as in your example.

## 5. Combinations to leave out

| Leave out | Reason |
|---|---|
| {day_more} = {day_less} | The question makes no sense. |
| a or b odd | The bar would end between light lines and have to be estimated. |
| a or b above 50 | The bar goes off the axis. |
| a ≤ b | "How many more" would be false or zero. |
| a = 2b | The key equals b. |
| a = 3b | b equals half the difference, so it matches two mistakes (the problem in your item). |
| b < 4 | A very short bar makes the sum only 2 more than the taller bar, and b looks out of place. |
| a − b < 4 | The bars are nearly equal, and a key of 2 sits far from b and a. |
| a and 2b differ by only 2 | The key and b would differ by only 2, a suspiciously close pair. |
| a + b above 50 | The sum would be larger than anything on the axis and easy to reject. |

The last four rows are judgement calls about how the options look; loosen them if you need more items. With all the rules applied, there are **85 valid (a, b) pairs**, before varying places and days.

**A weakness that filtering cannot fix:** with these distractors, the sum is always the largest option and the taller bar always second largest. A student can learn that the answer is one of the two smallest. The key is smallest when a < 2b (27 pairs) and second smallest when a > 2b (58 pairs), so draw equally from the two groups. To make the key sometimes one of the two largest, you would need a different distractor.

## Worked example

Values: {place} = "at a museum", {day_more} = Thursday, {day_less} = Monday, a = 34, b = 12. The graph shows Monday (12) on the left and Thursday (34) on the right.

| Option | Rule | Value |
|---|---|---|
| Right answer | a − b = 34 − 12 | **22** |
| Shorter bar | b | 12 |
| Sum | a + b = 34 + 12 | 46 |
| Taller bar | a | 34 |

Checks: both values are even and within the axis; a − b = 22 and b = 12 are at least 4; a is neither 2b (24) nor 3b (36), and differs from 2b by 10; a + b = 46 is within 50. All four options are different. Counting each light line as 1 would give 11, which matches none of them.
