# The study-groups survey: codebook

**These data are simulated.** No student took part. `make_data.py` makes every file from `settings.yml` with a fixed seed, and the written answers in `answers.txt` were composed for this survey. The settings were written before any analysis was run and were not changed afterwards.

Use it when a chapter asks for your own data and you have none. The examples in the books don't use it, so no text tells you what comes out.

## The story

210 students took the same first-year course. The college offered study groups, online or in person, and **each student chose** whether to join and which kind. Nobody was assigned. Hours of study and sleep are what the students said themselves.

That the students chose is the main difference from the graph-reading study. Think about what it means before you write that a study group helped.

An empty cell is a missing value.

## `survey.csv`: one row for each student

Sorted by group and then by id.

| Column | Values | Meaning |
|---|---|---|
| `id` | P001 to P210 | student |
| `group` | `none`, `online`, `in_person` | no study group; online; in person |
| `housing` | `campus`, `family`, `own` | lives on campus, with family, in an own place |
| `entry_score` | 0 to 100 | score on a test before the course |
| `study_hours` | whole hours | study for this course per week |
| `sleep_week1`, `sleep_week10` | hours | usual sleep per night in week 1 and in week 10 |
| `final_exam` | 0 to 100 | score on the final exam; empty if the student did not take it |
| `passed` | `yes`, `no` | `yes` if `final_exam` is 60 or more |
| `b1` to `b6` | 1 to 5 | statements about belonging, from 1 *strongly disagree* to 5 *strongly agree*, as answered |
| `belonging` | 1.00 to 5.00 | mean of the statements after `b2` and `b5` are reversed (6 minus the answer); empty with fewer than five answers |

The statements, written for this survey: `b1` I know people in this course whom I can ask for help. `b2` I feel like a stranger in this course. `b3` Others in this course notice when I am absent. `b4` I feel welcome in this course. `b5` I keep to myself in this course. `b6` I can say what I think in this course.

## `written_answers.csv` and `written_codes.csv`

Some of the students answered "What would have helped you to learn more this term?" `written_codes.csv` holds the **known codes**: the reasons each answer was written to express, not the judgment of a person who read it.

Codes: `time` time and workload · `people` contact with others · `teaching` explanations and teaching · `materials` · `health` health and sleep · `space_money` place, equipment, money · `nothing` · `other`

## `survey_raw.csv` and `errors.csv`

`survey_raw.csv` is the survey as first typed in: rows in no order, without the computed columns, with planted errors. `errors.csv` lists them. Look at it last.

## Questions you can ask

- Do students in a group have higher exam scores, and what else differs between them?
- Did sleep change during the term?
- Is the kind of group related to where a student lives?
- Does the exam score go with hours of study, also among students with the same entry score?
- What goes with passing? Do the statements about belonging fit together?

To make the files again: `python make_data.py`. To compare them: `python make_data.py --check`.
