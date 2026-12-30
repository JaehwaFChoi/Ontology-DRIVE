# 1 Settings
items_file = "items.csv"
picture_file = "read_back.csv"

# 2 Read and check
from fractions import Fraction
import pandas as pd

items = pd.read_csv(items_file, dtype=str)
seen = pd.read_csv(picture_file)
need = ["graph", "model", "stem", "A", "B", "C", "D", "key"]
if not set(need) <= set(items.columns):
    raise SystemExit("The items need the columns "
                     + ", ".join(need) + ".")
if not {"graph", "label", "value"} <= set(seen.columns):
    raise SystemExit(
        "First draw the graphs: read_back.csv is needed.")
if not items["key"].isin(list("ABCD")).all():
    raise SystemExit("A key is not A, B, C or D.")
if not set(items["graph"]) <= set(seen["graph"]):
    raise SystemExit("An item has no graph.")

# 3 Analyze
wrong_key, not_one, same_option = [], [], []
for i in range(len(items)):
    item = items.iloc[i]
    pair = seen[seen["graph"] == item["graph"]]
    pair = pair.sort_values("value")
    low = pair["value"].iloc[0]
    high = pair["value"].iloc[-1]
    winner = pair["label"].iloc[-1]
    options = [item[x] for x in "ABCD"]
    # Work out the answer again from what the picture shows.
    if item["model"] == "larger":
        right = [x == winner for x in options]
        texts = options
    else:
        answer = high - low
        if item["model"] == "times":
            answer = high / low
        texts = [float(Fraction(x)) for x in options]
        right = [abs(x - answer) < 0.005 for x in texts]
    if not right["ABCD".index(item["key"])]:
        wrong_key.append(item["graph"])
    if sum(right) != 1:
        not_one.append(item["graph"])
    if len(set(texts)) < 4:
        same_option.append(item["graph"])

# 4 Report
print("items checked:", len(items))
print("keys that are wrong:", len(wrong_key))
print("items without exactly one right option:",
      len(not_one))
print("items with two equal options:", len(same_option))
print("look at (wrong key):",
      ", ".join(wrong_key) or "none")
print("look at (not one right option):",
      ", ".join(not_one) or "none")
print("look at (equal options):",
      ", ".join(same_option) or "none")
