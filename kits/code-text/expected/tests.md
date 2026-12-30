# Tests of the scripts

Written by `bank.py test`. Each script ran in an empty folder with only the file named.

| File | Expected | Result |
|---|---|---|
| the example, all answers with the codes of one AI run | `answers.csv` | Python passed, R passed |
| five people that can be checked by hand | `answers-tiny.csv` | Python passed, R passed |
| an answer that was left out | stops: "Answers without a code: 3" | Python passed, R passed |
| a code where nothing was written | stops: "Codes without an answer: 2" | Python passed, R passed |
| a code that is not in the codebook, and one in capitals | stops: "Not a code of the codebook: Calculation, crowded" | Python passed, R passed |
| the same code twice for one answer | stops: "An answer has the same code twice." | Python passed, R passed |
| an answer in two rows | stops: "An id appears twice in the codes." | Python passed, R passed |
| the sample to read first | `answers-sample.csv` | Python passed, R passed |
| a start that is larger than the step | stops: "start must be from 1 to step." | Python passed, R passed |
| a step that leaves one answer | stops: "The sample has fewer than 2 answers." | Python passed, R passed |
