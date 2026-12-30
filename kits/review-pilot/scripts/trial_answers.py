# 1 Settings
file = "trial_export.csv"
test_file = "test.csv"
person = "code"
options = "ABCD"

# 2 Read and check
import pandas as pd

export = pd.read_csv(file, dtype=str).fillna("")
test = pd.read_csv(test_file, dtype=str).fillna("")
letters = list(options)
need = ["item", "stem", *letters, "key"]
if not set(need) <= set(test.columns):
    raise SystemExit("The test needs the columns "
                     + ", ".join(need) + ".")
if person not in export.columns:
    raise SystemExit("The export has no column with the "
                     "code of the person.")
if (export[person] == "").any():
    raise SystemExit("A person has no code.")
# A heading belongs to an item if it is the item's name,
# or starts with the name and a point, such as "t1. How".
column = {}
for item in test["item"]:
    fits = [c for c in export.columns
            if c == item or c.startswith(item + ".")]
    if len(fits) != 1:
        raise SystemExit("Not exactly one column for item "
                         + item + ".")
    column[item] = fits[0]

# 3 Analyze
# From the text that a person chose to the option's letter.
answers = pd.DataFrame({"id": export[person].str.strip()})
unknown = []
offered = {}
for i in range(len(test)):
    one = test.iloc[i]
    name = one["item"]
    # An item with fewer options leaves the last ones empty.
    offered[name] = [x for x in letters if one[x] != ""]
    letter = {x: x for x in offered[name]}
    letter |= {one[x].strip(): x for x in offered[name]}
    chosen = export[column[name]].str.strip()
    answers[name] = chosen.map(letter).fillna("")
    lost = (chosen != "") & (answers[name] == "")
    unknown += [name] * int(lost.sum())
items = list(test["item"])
key = test.set_index("item")["key"]
blanks = int((answers[items] == "").sum().sum())
twice = answers["id"][answers["id"].duplicated()]
one_letter = answers["id"][
    (answers[items].nunique(axis=1) == 1)
    & (answers[items[0]] != "")]
right = {q: (answers[q] == key[q]).sum() for q in items}
unused = [f"{q} {x}" for q in items for x in offered[q]
          if not (answers[q] == x).any()]

# 4 Report
answers.to_csv("answers.csv", index=False)
test[["item", "key"]].to_csv("key.csv", index=False)
print("people:", len(answers))
print("items:", len(items))
print("answers left blank:", blanks - len(unknown))
print("answers that are not an option:", len(unknown))
print("people who stand in the file twice:", len(twice))
print("people with one letter everywhere:",
      len(one_letter))
print("options nobody chose:", len(unused))
for q in items:
    print(f"right answers {q}:", int(right[q]))
print("look at (not an option):",
      ", ".join(dict.fromkeys(unknown)) or "none")
print("look at (twice):", ", ".join(twice) or "none")
print("look at (one letter everywhere):",
      ", ".join(one_letter) or "none")
print("look at (nobody chose):",
      ", ".join(unused) or "none")
