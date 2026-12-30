# 1 Settings
before = "study_raw.csv"
after = "study_clean.csv"
changes_file = "changes.csv"
id_column = "id"
save_as = "differences.csv"

# 2 Read and check
import pandas as pd

as_text = {"dtype": str, "keep_default_na": False}
old = pd.read_csv(before, **as_text)
new = pd.read_csv(after, **as_text)
logged = set()
if changes_file:
    log = pd.read_csv(changes_file, **as_text)
    logged = set(zip(log["id"], log["column"], log["new"]))
for data in (old, new):
    if id_column not in data.columns:
        raise SystemExit("The id column is not in a file.")
    if data[id_column].nunique() < 2:
        raise SystemExit("The id column holds no ids.")

# 3 Analyze
old_ids = list(old[id_column].drop_duplicates())
new_ids = list(new[id_column].drop_duplicates())
lost = [x for x in old_ids if x not in new_ids]
added = [x for x in new_ids if x not in old_ids]
both = [x for x in old_ids if x in new_ids]
columns = [c for c in old if c in new and c != id_column]
one = old.drop_duplicates(id_column).set_index(id_column)
two = new.drop_duplicates(id_column).set_index(id_column)
found = [[x, "(row)", "in the file", "gone"] for x in lost]
for x in both:
    for c in columns:
        a, b = one.loc[x, c], two.loc[x, c]
        numbers = pd.to_numeric(pd.Series([a, b]),
                                errors="coerce")
        if a != b and numbers[0] != numbers[1]:
            found.append([x, c, a, b])
rows = []
for x, c, a, b in found:
    known = (x, c, b) in logged
    rows.append([x, c, a, b, "yes" if known else "no"])
result = pd.DataFrame(rows, columns=[
    "id", "column", "before", "after", "in_log"])
result.to_csv(save_as, index=False)

# 4 Report
cells = result[result["column"] != "(row)"]
gone = [c for c in old if c not in new]
extra = [c for c in new if c not in old]
print("rows before:", len(old))
print("rows after:", len(new))
print("people before:", len(old_ids))
print("people after:", len(new_ids))
print("people lost:", len(lost))
print("people added:", len(added))
print("ids lost:", ", ".join(lost) or "none")
print("columns lost:", ", ".join(gone) or "none")
print("columns added:", ", ".join(extra) or "none")
print("cells changed:", len(cells))
print("empty cells that were filled:",
      ((cells["before"] == "")).sum())
print("cells that were made empty:",
      ((cells["after"] == "")).sum())
print("differences not in the log:",
      (result["in_log"] == "no").sum())
