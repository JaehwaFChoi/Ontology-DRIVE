---
name: item-models
description: Makes many test items, with keys, wrong options and graphs, from one item model and a table of values, and checks them. Includes scripts that draw bar, line, histogram, box plot and scatterplot items as SVG and read each picture back. Use when someone needs several similar multiple-choice items, two forms of a test, or graphs whose values must match the key. Do not use to write a single item, or to say how hard the items will be.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: How do I get many items and graphs that I can trust from one good item?
  tools: Python, R, prompts
  units: ANG-016
  version: "1.1"
  tested: "2026-12-30"
---

## Question answered

How does one good item become many, with the right key, wrong options that mean something, and graphs that show exactly the numbers in the item?

## When to use, when not

Use it when an item can be split into parts that stay and parts that change, and when a rule leads from the changing parts to the right answer and to each wrong one.

Do not use it when

- you need one or two items: write them with `instruments/test`;
- the right answer is a matter of judgment and no rule gives it;
- you want to know how hard the items are. No code and no AI can tell you before people have answered: `code/item-analysis`.

## Data needed

**For the items** (`make_items`): `heights.csv` with the column `height` (whole numbers above 0), and `places.csv` with the columns `place` and `thing`, such as `zoo,visitors`.

**For a graph**, one CSV file for each kind. The column `graph` names the picture; rows with the same name go into one picture.

| Script | File | Columns after `graph` |
|---|---|---|
| `graph_bar` | `bars.csv` | `label`, `value` |
| `graph_line` | `lines.csv` | `line`, `x`, `value` |
| `graph_histogram` | `counts.csv` | `from`, `to`, `count` |
| `graph_box` | `boxes.csv` | `group`, `min`, `q1`, `median`, `q3`, `max` |
| `graph_scatter` | `points.csv` | `x`, `y`, `label` (may be empty) |

## How to run

Items about two bars, from model to picture:

1. Put `make_items`, `graph_bar`, `check_items`, `heights.csv` and `places.csv` into one folder.
2. Choose the model under `# 1 Settings` of `make_items`: `larger` (on which day were there more?), `difference` (how many more?) or `times` (how many times as many?). `line_step` is the distance between two light lines of the graph, `label_step` between two numbers on the axis, `min_gap` the smallest difference between two bars that you allow, `axis_top` the highest number on the axis. Run it. It writes `items.csv`, `bars.csv` and `left_out.csv`.
3. Set the same axis in `graph_bar`, and as `y_label` a word that fits every story, such as `People`. Run it. It draws one SVG for each item, reads every picture back, and writes `read_back.csv` and `descriptions.csv`.
4. Run `check_items`. It works out every answer again from what the pictures show.
5. Look at a few items yourself, and read `left_out.csv`.

Any other graph: write its numbers into the file named above, set the words and the ends of the axes, and run its script.

For a form that takes no SVG, open `instruments/item-models/assets/svg-to-png.html` in a browser and choose the pictures. It saves each as PNG, three times as large. Nothing is sent anywhere.

`prompts/item-models/write-model.md` lets an AI split an item of yours into a model. `prompts/item-models/explain-code.md` is for understanding the scripts.

For an AI that runs this entry:

- Use this code. Do not write your own version, and change nothing below the settings.
- Do not write items or keys yourself; the code makes them from the table of values.
- Copy numbers only from what the code printed.
- If the code stops, give the reader its message. Do not work around it.

## Output

`make_items` prints the number of pairs of heights, how many were left out for each reason, how often the key is at each letter, how often it is the smallest, second smallest, second largest or largest option, and every item in short. `items.csv` has the stem, the options, the key, and in `A_from` … `D_from` the rule that each option comes from:

| Rule | The mistake |
|---|---|
| `scale-step` | counts the light lines between the two bars, as if each were 1 |
| `line-as-one` | reads both bars as if each light line above a number were 1 more |
| `adds`, `subtracts` | uses the wrong operation |
| `reads-one-bar`, `reads-lower-bar` | takes the height of one bar for the answer: the higher one, or the lower one |
| `upside-down` | divides the smaller by the larger |
| `wrong-bar`, `same`, `looks-only` | takes the other bar, sees no difference, does not read the axis |

The graph scripts print how many pictures and marks were drawn and what was read back from each mark. If a picture and the numbers differ, they stop.

`check_items` prints how many keys are wrong, how many items do not have exactly one right option, how many have two equal options, and which they are.

`descriptions.csv` holds a text for people who cannot see the picture. It names the axes, the steps and the bars, but **not the values, because these are the answer**. A person who relies on the description needs the values in another form, for instance as a table. Then the item measures reading a table, and you have to decide whether that is fair for your use.

## Checks

- Plant a wrong key in a copy of `items.csv` and run `check_items`. If it does not find it, do not trust it.
- Read `left_out.csv`. A long list means that the values do not suit the model.
- Print one picture on paper or open it on a phone. Can you still read the light lines?
- The check knows the three models of `make_items`. If you add a model, add its rule there, too, and write it without copying it from `make_items`.

## Expected answer

`code/item-models/tests/answers.csv` holds the output for the model `difference`; the other answer files belong to the other models and scripts. `files/item03.svg` is one of its pictures. `items_planted.csv` has one wrong key and one item with two right options, planted on purpose, and `answers-check-planted.csv` shows that both are found. `code/item-models/tests/tests.md` lists all files the code was tried on. `instruments/item-models/assets/decisions.md` says what version 1.1 repaired. `prompts/item-models/tests.md` says how the requests did in five runs each, and `code/item-models/tests/runs/` keeps every run.

`answers-axis-160.csv` belongs to a longer axis, on which some mistakes give numbers nobody believes. The script does not offer these.

`code/item-models/tests/graph-reading-test/` is a finished example: two forms of 20 items, made from 20 item models with the graph scripts of this entry. The answers in `data/graph-reading/` belong to this test. It was made before version 1.1, so a few of its wrong options lie above the axis.

## Reporting

> The items were made from … item models by code. Every key and every wrong option was computed from the numbers of the graph, and each graph was read back and compared with these numbers. … combinations were left out, because ….

Say that items of one model are *meant* to be equally hard, unless you have answers that show it.

## Record

Keep: the item you started from, the model with its rules, the table of values, the settings, the entry and its version, `left_out.csv`, what `check_items` printed, which items you removed by hand and why, and the requests to the AI with date and model.
