# 1 Settings
model = "difference"
heights = "heights.csv"
places = "places.csv"
label_step = 10
line_step = 2
min_gap = 4
axis_top = 50

# 2 Read and check
import pandas as pd

values = pd.read_csv(heights)
words = pd.read_csv(places)
if model not in ["larger", "difference", "times"]:
    raise SystemExit(
        "model must be larger, difference or times.")
if "height" not in values.columns:
    raise SystemExit("The heights need the column height.")
if not pd.api.types.is_integer_dtype(values["height"]):
    raise SystemExit("The heights must be whole numbers.")
if values["height"].min() <= 0:
    raise SystemExit("A height must be above 0.")
if values["height"].max() > axis_top:
    raise SystemExit("A height is above the axis.")
if values["height"].duplicated().any():
    raise SystemExit("A height is in the list twice.")
if not {"place", "thing"} <= set(words.columns):
    raise SystemExit(
        "The places need the columns place and thing.")

# 3 Analyze
days = ["Tuesday", "Friday"]
# Each order puts the right option (0) and the three
# mistakes (1, 2, 3) at A to D. Over all twelve, each
# stands equally often at each letter.
orders = ["0123", "1032", "2301", "3210", "2013", "0231",
          "1320", "3102", "0312", "3021", "1203", "2130"]
reasons = ["the bars are equal",
           "a bar ends between two lines",
           "the bars look almost alike",
           "not a whole number of times",
           "an option is a long decimal",
           "two ways lead to one number",
           "fewer than three believable mistakes"]
low_high = [(a, b) for a in sorted(values["height"])
            for b in sorted(values["height"]) if a <= b]
items, bars, left_out, ranks = [], [], [], []
for low, high in low_high:
    k = len(items)
    # After every twelve items the days change places.
    first = (k + k // 12) % 2
    top, other = days[first], days[1 - first]
    # The right answer first, then a rule for each mistake.
    if model == "larger":
        mistakes = ["wrong-bar", "same", "looks-only"]
        numbers = ways = [0, 1, 2, 3]
        options = [top, other, "The same on both days",
                   "The graph does not show it"]
        ask = "On which day were there more THING?"
    if model == "difference":
        rules = ["key", "scale-step", "adds",
                 "reads-one-bar", "reads-lower-bar"]
        gap = high - low
        numbers = [gap, gap / line_step, high + low, high,
                   low]
        ways = numbers
        # Nobody believes an option that is above the axis
        # or smaller than a tenth of the right answer.
        use = [i for i in [1, 2, 3, 4]
               if gap / 10 <= numbers[i] <= axis_top]
        # With all four left, one must go: in every second
        # group of four items another one. Then the right
        # answer is not always the second smallest option.
        if len(use) == 4 and k // 4 % 2 == 0:
            use.remove(4)
        if len(use) == 4:
            use.remove(1 if low > gap else 2)
        mistakes = [rules[i] for i in use]
        numbers = [gap] + [ways[i] for i in use]
        options = [f"{x:g}" for x in numbers]
        ask = ("How many more THING were there on "
               f"{top} than on {other}?")
    if model == "times":
        mistakes = ["subtracts", "upside-down",
                    "line-as-one"]
        # what someone reads who counts each light line as 1
        a = high - high % label_step
        a = a + high % label_step / line_step
        b = low - low % label_step
        b = b + low % label_step / line_step
        numbers = [high / low, high - low,
                   low / high, a / b]
        ways = numbers
        options = [f"{x:g}" for x in numbers]
        options[2] = f"1/{high / low:g}"
        ask = ("How many times as many THING were there on "
               f"{top} as on {other}?")
    long = [x for i, x in enumerate(numbers)
            if abs(x * 10 - round(x * 10)) > 1e-9
            and options[i][:2] != "1/"]
    # Combinations that must not become an item.
    bad = [low == high,
           low % line_step > 0 or high % line_step > 0,
           high - low < min_gap,
           model == "times" and high % low > 0,
           len(long) > 0,
           len(set(ways)) < len(ways),
           len(numbers) < 4]
    if any(bad):
        reason = reasons[bad.index(True)]
        left_out.append([low, high, reason])
        continue
    place = words.iloc[k % len(words)]
    name = f"item{k + 1:02d}"
    ask = ask.replace("THING", place["thing"])
    stem = ("The graph shows the number of "
            f"{place['thing']} at a {place['place']} "
            f"on two days. {ask}")
    order = [int(x) for x in orders[k % 12]]
    source = ["key"] + mistakes
    items.append([name, model, stem,
                  *[options[i] for i in order],
                  "ABCD"[order.index(0)],
                  *[source[i] for i in order]])
    ranks.append(sorted(numbers).index(numbers[0]))
    pair = [high, low] if first == 0 else [low, high]
    bars.append([name, days[0], pair[0]])
    bars.append([name, days[1], pair[1]])
if len(items) == 0:
    raise SystemExit("No combination can be used.")

# 4 Report
items = pd.DataFrame(items, columns=[
    "graph", "model", "stem", "A", "B", "C", "D", "key",
    "A_from", "B_from", "C_from", "D_from"])
items.to_csv("items.csv", index=False)
bars = pd.DataFrame(bars,
                    columns=["graph", "label", "value"])
bars.to_csv("bars.csv", index=False)
left_out = pd.DataFrame(left_out,
                        columns=["low", "high", "reason"])
left_out.to_csv("left_out.csv", index=False)
print("pairs of heights:", len(low_high))
for reason in reasons:
    count = (left_out["reason"] == reason).sum()
    print(f"left out, {reason}: {count}")
print("items written:", len(items))
for letter in "ABCD":
    count = (items["key"] == letter).sum()
    print(f"key at {letter}: {count}")
sizes = ["smallest", "second smallest",
         "second largest", "largest"]
if model != "larger":
    for i, size in enumerate(sizes):
        print(f"key is the {size} option:", ranks.count(i))
for i in range(len(items)):
    one = items.iloc[i]
    print(f"{one['graph']}, key {one['key']}: {one['A']} | "
          f"{one['B']} | {one['C']} | {one['D']}")
