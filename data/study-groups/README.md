# study-groups: what you can do with these data

**These data are simulated.** Columns: [codebook](codebook.md). Written by code from the tables in `relations/`. License: [CC BY-NC 4.0](../../LICENSES/CC-BY-NC-4.0.txt).

| Question you can ask | Columns that fit | Code | Tested example |
|---|---|---|---|
| How much do the means of two groups differ? | outcome: `entry_score`, `study_hours`, `sleep_week1`, `sleep_week10`, `final_exam`, `belonging`; group: `group`, `housing` (`survey.csv`) | [two-means](../../code/two-means/README.md) | not yet |
| How much did the same people change between two scores? | scores: `sleep_week1`, `sleep_week10` (`survey.csv`) | [paired-means](../../code/paired-means/README.md) | not yet |
| Which of three or more groups differ in their means? | outcome: `entry_score`, `study_hours`, `sleep_week1`, `sleep_week10`, `final_exam`, `belonging`; group: `group`, `housing` (`survey.csv`) | [one-way-anova](../../code/one-way-anova/README.md) | not yet |
| Does the difference between groups depend on a second variable? | outcome: `entry_score`, `study_hours`, `sleep_week1`, `sleep_week10`, `final_exam`, `belonging`; groups: `group`, `housing` (`survey.csv`) | [two-way-anova](../../code/two-way-anova/README.md) | not yet |
| How do I compare ratings, or scores with extreme values? | outcome: `entry_score`, `study_hours`, `sleep_week1`, `sleep_week10`, `final_exam`, `b1 to b6`, `belonging`; group: `group`, `housing` (`survey.csv`) | [rank-tests](../../code/rank-tests/README.md) | not yet |
| How closely do two measurements go together? | columns: `entry_score`, `study_hours`, `sleep_week1`, `sleep_week10`, `final_exam`, `belonging` (`survey.csv`) | [correlation](../../code/correlation/README.md) | not yet |
| How much higher is one measurement when another is higher, and how well can I predict it? | columns: `entry_score`, `study_hours`, `sleep_week1`, `sleep_week10`, `final_exam`, `belonging` (`survey.csv`) | [regression](../../code/regression/README.md) | not yet |
| Do groups still differ when I compare people who are alike in other ways? | outcome and predictor: `entry_score`, `study_hours`, `sleep_week1`, `sleep_week10`, `final_exam`, `belonging`; group: `group`, `housing` (`survey.csv`) | [multiple-regression](../../code/multiple-regression/README.md) | not yet |
| Which people are more likely to have a yes-or-no outcome, such as passing? | outcome: `passed`; group: `group`, `housing` (`survey.csv`) | [logistic-regression](../../code/logistic-regression/README.md) | not yet |
| How much do two groups differ in the share who passed? | answer: `passed`; group: `group`, `housing` (`survey.csv`) | [two-proportions](../../code/two-proportions/README.md) | not yet |
| Are two categorical variables related? | two columns: `group`, `housing`, `passed` (`survey.csv`) | [chi-square](../../code/chi-square/README.md) | not yet |
| Who is missing, and does it change my result? | outcome with gaps: `study_hours`, `sleep_week10`, `final_exam`, `belonging`; group: `group`, `housing`; known for all: `entry_score`, `study_hours`, `sleep_week1`, `sleep_week10`, `final_exam`, `belonging` (`survey.csv`) | [missing-values](../../code/missing-values/README.md) | not yet |
| What do my data look like, and does the graph show it fairly? | outcome: `entry_score`, `study_hours`, `sleep_week1`, `sleep_week10`, `final_exam`, `belonging`; group: `group`, `housing` (`survey.csv`) | [graphs](../../code/graphs/README.md) | not yet |
| Can I run code I did not write, and read what it prints? | column: `entry_score`, `study_hours`, `sleep_week1`, `sleep_week10`, `final_exam`, `belonging` (`survey.csv`) | [first-run](../../code/first-run/README.md) | not yet |
| What is wrong in my data file, and what exactly was changed? | id: `id` (`survey.csv`) | [clean-data](../../code/clean-data/README.md) | not yet |
| How do I make a short questionnaire, and do its statements belong together? | statements: `b1 to b6` (`survey.csv`) | [questionnaire](../../instruments/questionnaire/README.md) | not yet |
| Is my check any good? | outcome: `study_hours`, `sleep_week10`, `final_exam`, `belonging`; group: `group`, `housing` (`survey.csv`) | [planted-errors](../../code/planted-errors/README.md) | not yet |
| How do I get help without giving my data away? | columns others could know: `group`, `housing` (`survey.csv`) | [make-fake-data](../../code/make-fake-data/README.md) | not yet |
| How do I turn written answers into codes that I can count? | answers: `what_would_help` (`written_answers.csv`) | [code-text](../../code/code-text/README.md) | not yet |
