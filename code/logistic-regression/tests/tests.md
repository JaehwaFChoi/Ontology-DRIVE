# Tests of the scripts

Written by `bank.py test`. Each script ran in an empty folder with only the file named.

| File | Expected | Result |
|---|---|---|
| the example, passing by method and pretest | `answers.csv` | Python passed, R passed |
| the other value as the event | `answers-other-event.csv` | Python passed, R passed |
| method alone | `answers-method-alone.csv` | Python passed, R passed |
| practice minutes added | `answers-minutes-added.csv` | Python passed, R passed |
| ten people, 0 and 1 as outcomes, and one missing | `answers-tiny.csv` | Python passed, R passed |
| a predictor that tells the outcomes apart without error | stops: "The predictors tell the two outcomes apart without error." | Python passed, R passed |
| a predictor that tells all but a few people apart | stops: "For some people the probability is 0 or 1." | Python passed, R passed |
| a group in which everybody had the event | stops: "In one group everybody has the same outcome." | Python passed, R passed |
| three outcomes | stops: "The outcome must have two values." | Python passed, R passed |
| an event that is not in the file | stops: "The event is not in the outcome column." | Python passed, R passed |
| two predictors and one value to predict at | stops: "Give predict_at one value for each column in numbers." | Python passed, R passed |
| the same people twice | stops: "An id appears twice." | Python passed, R passed |
| text in a column of numbers | stops: "This column holds text. Clean it first: before" | Python passed, R passed |
