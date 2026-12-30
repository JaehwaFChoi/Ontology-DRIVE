# Ontology-DRIVE

**D**ata, **R**esources, **I**nstruments, and **V**erified **E**xamples for research, connected with one another.

**State: first version, still growing.** Every R and Python script passes its tests. Names of tasks and data sets do not change.

## Start with data

| Data | What it is | Questions you can ask |
|---|---|---|
| [graph-reading](data/graph-reading/README.md) | 240 students learned to read graphs in one of three ways; three tests, a questionnaire, written answers (simulated) | 21 |
| [study-groups](data/study-groups/README.md) | 210 students of one course, with or without a study group; scores, hours, sleep, a questionnaire, written answers (simulated) | 19 |

**68 smaller practice data sets** from the books, each in several versions: [data/README.md](data/README.md).

Open a data set, choose a question, and follow its link to the code and the tested example.

**You have your own data?** Compare your columns with [relations/needs.csv](relations/needs.csv): it says which columns each task needs. Not sure which task? Begin with [choose-analysis](kits/choose-analysis/SKILL.md).

## Work with an AI

Give it one folder from `kits/` and your question. A kit holds everything for one task. Before you give an AI any data, ask whether you may.

## Folders

| Folder | Content |
|---|---|
| `data/` | data sets with codebooks |
| `code/` | R, Python and spreadsheet formulas, with their tests |
| `prompts/` | what to write to an AI |
| `instruments/` | how to make questionnaires and tests |
| `examples/` | the right answers of one task on one data set |
| `relations/` | tables that connect everything |
| `kits/`, `graph/` | written by code; do not edit |

A task has the same name in every folder. Codes such as ANG-011 name the chapter of a book that uses a task.

## License

Code is free to use, also in products you sell. Everything else is free to use and adapt with credit, but not commercially.

| What | License |
|---|---|
| R and Python files, spreadsheet formulas, and code inside a text file | [MIT](LICENSES/MIT.txt) |
| Data, prompts, instruments, examples, descriptions, relations, graph | [CC BY-NC 4.0](LICENSES/CC-BY-NC-4.0.txt) |

Credit: Jaehwa Choi, Ontology-DRIVE, https://github.com/JaehwaFChoi/Ontology-DRIVE. Details: [LICENSE.md](LICENSE.md).

## All tasks

| Your question | Kit |
|---|---|
| Do two people, or a person and an AI, give the same codes? | [agreement](kits/agreement/SKILL.md) |
| What should I decide before I see the results? | [analysis-plan](kits/analysis-plan/SKILL.md) |
| What do I have to write down so that others can follow my analysis? | [analysis-record](kits/analysis-record/SKILL.md) |
| How do I write my results so that readers can believe and repeat them? | [apa-results](kits/apa-results/SKILL.md) |
| Does every number in my report stand in the output? | [check-numbers](kits/check-numbers/SKILL.md) |
| Are two categorical variables related? | [chi-square](kits/chi-square/SKILL.md) |
| Which analysis answers my question? | [choose-analysis](kits/choose-analysis/SKILL.md) |
| What is wrong in my data file, and what exactly was changed? | [clean-data](kits/clean-data/SKILL.md) |
| How do I turn written answers into codes that I can count? | [code-text](kits/code-text/SKILL.md) |
| Two answers differ. Where do they part? | [compare-answers](kits/compare-answers/SKILL.md) |
| How closely do two measurements go together? | [correlation](kits/correlation/SKILL.md) |
| What should my data file look like? | [data-plan](kits/data-plan/SKILL.md) |
| Can I run code I did not write, and read what it prints? | [first-run](kits/first-run/SKILL.md) |
| What do my data look like, and does the graph show it fairly? | [graphs](kits/graphs/SKILL.md) |
| What do my results allow me to say? | [insight](kits/insight/SKILL.md) |
| Which items of my test work, and which don't? | [item-analysis](kits/item-analysis/SKILL.md) |
| How do I get many items and graphs that I can trust from one good item? | [item-models](kits/item-models/SKILL.md) |
| Which people are more likely to have a yes-or-no outcome, such as passing? | [logistic-regression](kits/logistic-regression/SKILL.md) |
| How do I get help without giving my data away? | [make-fake-data](kits/make-fake-data/SKILL.md) |
| Who is missing, and does it change my result? | [missing-values](kits/missing-values/SKILL.md) |
| Do groups still differ when I compare people who are alike in other ways? | [multiple-regression](kits/multiple-regression/SKILL.md) |
| Which of three or more groups differ in their means? | [one-way-anova](kits/one-way-anova/SKILL.md) |
| How much did the same people change between two scores? | [paired-means](kits/paired-means/SKILL.md) |
| Is my check any good? | [planted-errors](kits/planted-errors/SKILL.md) |
| Can someone else repeat my whole analysis? | [project-template](kits/project-template/SKILL.md) |
| How do I make a short questionnaire, and do its statements belong together? | [questionnaire](kits/questionnaire/SKILL.md) |
| How do I compare ratings, or scores with extreme values? | [rank-tests](kits/rank-tests/SKILL.md) |
| How much higher is one measurement when another is higher, and how well can I predict it? | [regression](kits/regression/SKILL.md) |
| Did the scores of the same people change over three or more occasions? | [repeated-measures](kits/repeated-measures/SKILL.md) |
| How do I ask an AI so that I can check the answer? | [request-frame](kits/request-frame/SKILL.md) |
| Does my test work with real people, and is its answer file ready? | [review-pilot](kits/review-pilot/SKILL.md) |
| How many people do I need to compare two means? | [sample-size](kits/sample-size/SKILL.md) |
| How do I build a test whose score says something? | [test](kits/test/SKILL.md) |
| How much do the means of two groups differ? | [two-means](kits/two-means/SKILL.md) |
| How much do two groups differ in the share who passed? | [two-proportions](kits/two-proportions/SKILL.md) |
| Does the difference between groups depend on a second variable? | [two-way-anova](kits/two-way-anova/SKILL.md) |
