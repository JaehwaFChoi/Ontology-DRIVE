# 1 Settings
file = "study_raw.csv"
changes_file = "changes.csv"
id_column = "id"
group = "method"
save_as = "study_clean.csv"

# 2 Read and check
import pandas as pd

as_text = {"dtype": str, "keep_default_na": False}
data = pd.read_csv(file, **as_text)
changes = pd.read_csv(changes_file, **as_text)
needed = {"line", "id", "column", "old", "new", "reason"}
if not needed <= set(changes.columns):
    raise SystemExit("The list of changes lacks a column.")
if not {id_column, group} <= set(data.columns):
    raise SystemExit(
        "A column in the settings is not in the file.")
if save_as == file:
    raise SystemExit("Never write over the original file.")
if (changes["reason"].str.strip() == "").any():
    raise SystemExit("A change has no reason.")

# 3 Analyze
clean = data.copy()
remove = []
changed = emptied = kept = 0
for c in changes.to_dict("records"):
    i = int(c["line"]) - 2
    where = "line " + c["line"]
    if i not in data.index or data.loc[
            i, id_column] != c["id"]:
        raise SystemExit("Another id stands in " + where)
    if c["column"] == "(row)":
        if c["new"] != "remove":
            raise SystemExit("Write remove in " + where)
        remove.append(i)
        continue
    if c["column"] not in data.columns:
        raise SystemExit("No such column: " + c["column"])
    now = clean.loc[i, c["column"]]
    if now.strip() != c["old"].strip():
        raise SystemExit("Another old value in " + where)
    clean.loc[i, c["column"]] = c["new"]
    kept += c["new"] == now
    changed += c["new"] != now
    emptied += c["new"] == "" and now != ""
clean = clean.drop(index=remove)
if clean[id_column].duplicated().any():
    raise SystemExit("An id still appears twice.")
clean.to_csv(save_as, index=False)

# 4 Report
people = clean[group].value_counts().sort_index()
print("rows before:", len(data))
print("rows removed:", len(remove))
print("rows after:", len(clean))
print("people before:", data[id_column].nunique())
print("people after:", clean[id_column].nunique())
print("cells changed:", changed)
print("of these, made empty:", emptied)
print("values looked at and kept:", kept)
print("empty cells after:", (clean == "").sum().sum())
print("groups:", ", ".join(people.index))
print("people in each group:",
      ", ".join(people.astype(str)))
