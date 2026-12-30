# The graph-reading study: codebook

**These data are simulated.** No student took part. `make_data.py` makes every file from `settings.yml` with a fixed seed, and the written answers in `answers.txt` were composed for this study. The settings were written before any analysis was run and were not changed afterwards.

## The story

240 students in grades 9 to 11 learned to read graphs. Each was assigned at random to one of three ways of teaching: **usual teaching**, **practice items**, or **practice items with feedback**. All took a 20-item test before (pretest), right after (posttest) and some weeks later (follow-up). With the posttest they answered eight statements about their confidence and one open question.

**The comparison planned in advance:** the posttest of usual teaching against that of practice items with feedback.

An empty cell is a missing value everywhere.

## `study.csv`: one row for each student

Sorted by method and then by id, so that each group is one block of rows.

| Column | Values | Meaning |
|---|---|---|
| `id` | S001 to S240 | student |
| `method` | `usual`, `practice`, `feedback` | usual teaching; practice items; practice items with feedback |
| `grade` | 9, 10, 11 | school grade |
| `practice_minutes` | whole minutes | time spent practicing with graphs during the unit |
| `pretest`, `posttest`, `followup` | 0 to 20 | number of right answers; empty if the student was absent |
| `passed` | `yes`, `no` | `yes` if `posttest` is 12 or more |
| `c1` to `c8` | 1 to 5 | confidence statements, from 1 *strongly disagree* to 5 *strongly agree*, as answered |
| `confidence` | 1.00 to 5.00 | mean of the statements after `c3`, `c6` and `c8` are reversed (6 minus the answer); empty with fewer than six answers |

`c3`, `c6` and `c8` are worded in the opposite direction: agreeing means *less* confidence.

## `test_answers.csv`: one row for each student and test

`id`, `time` (`pretest`, `posttest`, `followup`), `form` (`A` or `B`), and `q1` to `q20`: the option chosen, `A` to `D`. An empty cell is an item left blank; it scores 0. A student who was absent has no row. The pretest and the follow-up use form A, the posttest form B.

## `test_items.csv`: one row for each item

| Column | Meaning |
|---|---|
| `item` | `q1` to `q20`; the same number in both forms comes from the same item model |
| `graph`, `level` | the cell of the test plan: kind of graph; `read` a value, `compare`, or `conclude` |
| `model` | short name of the item model |
| `key_A`, `key_B` | the right option in each form |
| `A_A` … `B_D` | form and option: `key`, or the mistake that leads to this wrong option |

## `written_answers.csv` and `written_codes.csv`

The open question was "What makes graphs hard to read?" `written_answers.csv` has one row for each student who took the posttest; an empty cell means that nothing was written.

`written_codes.csv` holds the **known codes**: the reason or reasons (`first`, `second`) each answer was written to express. They were set when the answers were composed. They are not the judgment of a person who read the answers.

Codes: `scale` scale and axes · `clutter` too much at once · `type` the kind of graph or its symbols · `calculation` working out a number · `meaning` saying what it means · `attention` attention or time · `nothing` nothing was hard · `other`

## `study_raw.csv` and `errors.csv`

`study_raw.csv` is `study.csv` as if it had just been typed in: rows in no order, no computed columns (`passed`, `confidence`), and planted errors. Each error can be found and put right; an impossible test score can be counted again from `test_answers.csv`. `errors.csv` lists them. Look at it last.

## `test_key_practice.csv`

The key of form B with **one key wrong on purpose**, for practice in checking a test. The scores in `study.csv` use the right key.

## How the data were made

Each student has a skill in reading graphs. It rises during the unit by an amount that depends on the method, on practice minutes and on the student. The chance of a right answer depends on the skill and on how hard and how telling the item is. Some things were planted: one item (`q17`) that hardly separates strong from weak students, and four students who gave the same answer to all eight statements. Absence is somewhat more common under usual teaching. All numbers are in `settings.yml`.

To make the files again: `python make_data.py`. To compare them: `python make_data.py --check`.
