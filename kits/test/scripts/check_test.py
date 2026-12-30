# 1 Settings
file = "test_draft.csv"
plan_file = "test_plan.csv"
options = "ABCD"
longer = 1.5

# 2 Read and check
import re
import pandas as pd

draft = pd.read_csv(file, dtype=str).fillna("")
plan = pd.read_csv(plan_file)
letters = list(options)
whys = [x + "_why" for x in letters]
need = ["item", "content", "level", "stem", *letters,
        "key", *whys, "solved"]
if not set(need) <= set(draft.columns):
    raise SystemExit("The draft needs the columns "
                     + ", ".join(need) + ".")
if not {"content", "level", "items"} <= set(plan.columns):
    raise SystemExit("The plan needs the columns "
                     "content, level and items.")
if draft["item"].duplicated().any():
    raise SystemExit("An item name appears twice.")
if not draft["key"].isin(letters).all():
    raise SystemExit("A key is not one of the options.")
# An item with fewer options leaves the last ones empty.
if (draft[["stem", *letters[:2]]] == "").any(axis=None):
    raise SystemExit(
        "A stem, option A or option B is empty.")
if any(draft.at[i, x] == ""
       for i, x in enumerate(draft["key"])):
    raise SystemExit("A key names an empty option.")
if not set("".join(draft["solved"])) <= set(letters):
    raise SystemExit(
        "The column solved may hold only option letters.")

# 3 Analyze
# How many items does each cell of the plan have?
have = draft.groupby(["content", "level"]).size()
cells = [(a, b) for a, b in zip(plan["content"],
                                plan["level"])]
gap = [int(have.get(cell, 0)) - n
       for cell, n in zip(cells, plan["items"])]
outside = [cell for cell in have.index
           if cell not in cells]
names = ["the second solution contradicts the key",
         "more than one right option",
         "two equal options",
         "a wrong option without a reason",
         "the key is by far the longest option",
         "a word of the stem stands only in the key"]
found = {name: [] for name in names}
for i in range(len(draft)):
    one = draft.iloc[i]
    key, solved = one["key"], one["solved"]
    there = [x for x in letters if one[x] != ""]
    wrong = [x for x in there if x != key]
    texts = [" ".join(one[x].lower().split())
             for x in there]
    longest = max(len(one[x]) for x in wrong)
    # Words of five letters or more, in small letters.
    words = {x: set(re.findall("[a-z]{5,}", one[x].lower()))
             for x in ["stem", *there]}
    others = set.union(*[words[x] for x in wrong])
    clue = (words["stem"] & words[key]) - others
    signs = [solved != "" and key not in solved,
             len(solved) > 1,
             len(set(texts)) < len(texts),
             any(one[x + "_why"] == "" for x in wrong),
             len(one[key]) >= longer * longest,
             len(clue) > 0]
    for name, sign in zip(names, signs):
        if sign:
            found[name].append(one["item"])

# 4 Report
print("items:", len(draft))
print("cells of the plan:", len(plan))
print("items missing from the plan's cells:",
      -sum(x for x in gap if x < 0))
print("items too many in the plan's cells:",
      sum(x for x in gap if x > 0))
print("items outside the plan:",
      sum(int(have[cell]) for cell in outside))
for letter in letters:
    print(f"key at {letter}:",
          int((draft["key"] == letter).sum()))
print("items solved a second time:",
      int((draft["solved"] != "").sum()))
for name in names:
    print(f"{name}:", len(found[name]))
for name in names:
    print(f"look at ({name}):",
          ", ".join(found[name]) or "none")
for cell, x in zip(cells, gap):
    if x != 0:
        print(f"cell {cell[0]}, {cell[1]}: {x:+d}")
