# 1 Settings
answers_file = "written_answers.csv"
codes_file = "ai_codes.csv"
codebook = "codebook.csv"
text = "why_hard"
main = "first"
extra = "second"

# 2 Read and check
import pandas as pd

how = {"keep_default_na": False,
       "na_values": ["", "NA"], "dtype": str}
answers = pd.read_csv(answers_file, **how)
coded = pd.read_csv(codes_file, **how)
codes = list(pd.read_csv(codebook, **how)["code"])
if not {"id", text} <= set(answers.columns):
    raise SystemExit(
        "A column in the settings is not in the answers.")
if not {"id", main} <= set(coded.columns):
    raise SystemExit(
        "A column in the settings is not in the codes.")
if extra not in coded.columns:
    coded[extra] = None
if answers["id"].duplicated().any():
    raise SystemExit("An id appears twice in the answers.")
if coded["id"].duplicated().any():
    raise SystemExit("An id appears twice in the codes.")
written = answers.dropna(subset=[text])
given = coded.dropna(subset=[main])
no_code = sorted(set(written["id"]) - set(given["id"]))
if no_code:
    raise SystemExit("Answers without a code: "
                     + ", ".join(no_code[:10]))
no_text = sorted(set(given["id"]) - set(written["id"]))
if no_text:
    raise SystemExit("Codes without an answer: "
                     + ", ".join(no_text[:10]))
used = pd.concat([given[main], given[extra]]).dropna()
unknown = sorted(set(used) - set(codes))
if unknown:
    raise SystemExit("Not a code of the codebook: "
                     + ", ".join(unknown))
if (given[main] == given[extra]).any():
    raise SystemExit("An answer has the same code twice.")

# 3 Analyze
n = len(given)
as_main = given[main].value_counts()
as_extra = given[extra].value_counts()

# 4 Report
result = {
    "people in the file": len(answers),
    "nothing written": len(answers) - len(written),
    "answers with a code": n,
    "answers with two codes": given[extra].notna().sum(),
}
for label, value in result.items():
    print(f"{label}: {value}")
for code in codes:
    m = as_main.get(code, 0)
    e = as_extra.get(code, 0)
    print(f"code {code}: main {m}, extra {e}, "
          f"in {100 * (m + e) / n:.1f}% of the answers")
