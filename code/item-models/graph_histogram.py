# 1 Settings
file = "counts.csv"
y_label = "Number of students"
start = 0
end = 20
label_step = 5
line_step = 1
x_label = "Minutes"
x_start = 0
x_end = 60
x_step = 10

# 2 Read and check
import re
import pandas as pd

data = pd.read_csv(file)
need = ["graph", "from", "to", "count"]
if not set(need) <= set(data.columns):
    raise SystemExit(
        "The file needs the columns "
        + ", ".join(need) + ".")
if data[need].isna().any(axis=None):
    raise SystemExit("A cell is empty.")
for column in ["from", "to", "count"]:
    if not pd.api.types.is_numeric_dtype(data[column]):
        raise SystemExit("A column of numbers holds text.")
if (data["count"].min() < start
        or data["count"].max() > end):
    raise SystemExit("A value lies outside the axis.")
if (data["from"].min() < x_start
        or data["to"].max() > x_end):
    raise SystemExit("A value lies outside the axis.")
if data.duplicated(["graph", "from"]).any():
    raise SystemExit(
        "An interval appears twice in one graph.")
words = [*data["graph"], y_label]
words = words + [x_label]
if re.search("[&<>]", "".join(map(str, words))):
    raise SystemExit("Leave out the signs &, < and >.")
# Rows of one graph stand together.
order = {g: i for i, g in enumerate(data["graph"].unique())}
data = data.sort_values("graph", key=lambda g: g.map(order),
                        kind="stable", ignore_index=True)

# 3 Analyze
top, bottom, left, right = 20, 250, 70, 460
unit = (bottom - top) / (end - start)
x_unit = (right - left) / (x_end - x_start)
found = []
for name, part in data.groupby("graph", sort=False):
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" '
           'viewBox="0 0 480 310" '
           'font-family="sans-serif" font-size="14">',
           '<rect width="480" height="310" fill="white"/>']
    for i in range(round((end - start) / line_step) + 1):
        y = bottom - i * line_step * unit
        dark = i * line_step % label_step == 0
        color = "#777777" if dark else "#cccccc"
        svg.append(f'<line x1="{left}" y1="{y:.2f}" '
                   f'x2="{right}" y2="{y:.2f}" '
                   f'stroke="{color}"/>')
        if dark:
            svg.append(f'<text class="tick" x="{left - 8}" '
                       f'y="{y:.2f}" dy="5" '
                       f'text-anchor="end">'
                       f'{start + i * line_step:g}</text>')
    for i in range(round((x_end - x_start) / x_step) + 1):
        x = left + i * x_step * x_unit
        svg.append(f'<line x1="{x:.2f}" y1="{bottom}" '
                   f'x2="{x:.2f}" y2="{bottom + 5}" '
                   f'stroke="#777777"/>')
        svg.append(f'<text class="x-tick" x="{x:.2f}" '
                   f'y="272" text-anchor="middle">'
                   f'{x_start + i * x_step:g}</text>')
    svg.append(f'<text x="{(left + right) / 2:g}" y="298" '
               f'text-anchor="middle">{x_label}</text>')
    for i in range(len(part)):
        x = left + (part["from"].iloc[i] - x_start) * x_unit
        end_x = (left
                 + (part["to"].iloc[i] - x_start) * x_unit)
        y = bottom - (part["count"].iloc[i] - start) * unit
        svg.append(f'<rect class="bar" x="{x:.2f}" '
                   f'y="{y:.2f}" width="{end_x - x:.2f}" '
                   f'height="{bottom - y:.2f}" '
                   f'fill="#a9c3da" stroke="#222222"/>')
    svg.append(f'<text x="20" y="135" text-anchor="middle" '
               f'transform="rotate(-90 20 135)">'
               f'{y_label}</text>')
    svg.append("</svg>")
    with open(f"{name}.svg", "w", encoding="utf-8") as out:
        out.write("\n".join(svg) + "\n")
    # Read the picture again, as a reader does: from the
    # numbers on the axis and the place of each mark.
    with open(f"{name}.svg", encoding="utf-8") as picture:
        text = picture.read()
    tick = re.findall(
        r'class="tick" x=.* y="(\S+)" dy=.*>(\S+)</text>',
        text)
    y1, v1 = map(float, tick[0])
    y2, v2 = map(float, tick[-1])
    per = (v2 - v1) / (y2 - y1)
    tick = re.findall(
        r'class="x-tick" x="(\S+)".*>(\S+)</text>', text)
    x1, h1 = map(float, tick[0])
    x2, h2 = map(float, tick[-1])
    x_per = (h2 - h1) / (x2 - x1)
    bars = re.findall(r'class="bar" x="(\S+)" y="(\S+)" '
                      r'width="(\S+)"', text)
    for x, y, w in bars:
        found.append([
            name, round(h1 + (float(x) - x1) * x_per, 2),
            round(h1 + (float(x) + float(w) - x1)
                  * x_per, 2),
            round(v1 + (float(y) - y1) * per, 2)])
back = pd.DataFrame(found, columns=need)
if len(back) != len(data):
    raise SystemExit("A bar is missing in the picture.")
for column in ["from", "to", "count"]:
    gap = (back[column] - data[column]).abs().max()
    sideways = column in ["from", "to"]
    allowed = x_step if sideways else line_step
    if gap > allowed / 10:
        raise SystemExit(
            "The picture and the numbers differ.")

# 4 Report
back.to_csv("read_back.csv", index=False)
say = []
for name, part in data.groupby("graph", sort=False):
    say.append([name, (
        f"Histogram. The vertical axis shows {y_label}, "
        f"from {start:g} to {end:g}, with a number every "
        f"{label_step:g} and a light line every "
        f"{line_step:g}. "
        f"The horizontal axis shows {x_label}, "
        f"from {x_start:g} to {x_end:g}. "
        f"Number of bars: "
        f"{len(part)}.")])
say = pd.DataFrame(say, columns=["graph", "description"])
say.to_csv("descriptions.csv", index=False)
print("graphs drawn:", len(say))
print("bars drawn:", len(data))
print("bars read back:", len(back))
for i in range(len(back)):
    row = [f"{x:g}" if isinstance(x, float) else str(x)
           for x in back.iloc[i]]
    print(f"bar {i + 1}: {', '.join(row)}")
