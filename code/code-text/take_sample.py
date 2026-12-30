# 1 Settings
answers_file = "written_answers.csv"
text = "why_hard"
start = 3
step = 5
sample_file = "sample.csv"

# 2 Read and check
import pandas as pd

answers = pd.read_csv(answers_file, dtype=str,
                      keep_default_na=False,
                      na_values=["", "NA"])
if not {"id", text} <= set(answers.columns):
    raise SystemExit(
        "A column in the settings is not in the file.")
if answers["id"].duplicated().any():
    raise SystemExit("An id appears twice.")
if not 1 <= start <= step:
    raise SystemExit("start must be from 1 to step.")

# 3 Analyze
written = answers.dropna(subset=[text]).sort_values("id")
sample = written.iloc[start - 1::step]
if len(sample) < 2:
    raise SystemExit("The sample has fewer than 2 answers.")

# 4 Report
sample[["id", text]].to_csv(sample_file, index=False)
print("answers written:", len(written))
print("answers in the sample:", len(sample))
print("first in the sample:", sample["id"].iloc[0])
print("last in the sample:", sample["id"].iloc[-1])
