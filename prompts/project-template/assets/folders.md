# The folder of an analysis

```
my-analysis/
  README.md          what this is, and how to repeat it
  record.md          the analysis record
  plan.md            the question and the plan, dated before the results
  data/
    raw/             the files as they came; never changed
    clean/           what the code made from them
    codebook.md      every column, its values, how missing values are written
  instruments/       the questionnaire or test, in the version people answered
  code/              the entries of the bank with your settings, numbered: 1_clean, 2_graphs, 3_compare
  output/            what the code printed, one file for each script, and the figures
  ai/                each request with its full answer and its date
  report/            the report, with its version
```

Rules that keep it honest:

- Nothing in `data/raw/` is ever changed. A correction is a line of code.
- Nothing in `output/` is typed. If you delete the folder, the code makes it again.
- One script, one output file with the same name. The script in the folder is the one, with the settings, that made it.
- Every script runs from the top folder, so its setting `file` names the folder too: `data/clean/study.csv`.
- `codebook.md` says what each group name stands for, also of groups that you left out.
- Data that may not be passed on stay out of the copy that you give away. `README.md` says what is missing and who has it.
