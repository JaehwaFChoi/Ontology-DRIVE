# 1 Settings
file = "boxes.csv"
y_label = "Minutes"
start = 0
end = 50
label_step = 10
line_step = 2

# 2 Read and check
import re
import pandas as pd

data = pd.read_csv(file)
need = ["graph", "group", "min", "q1",
        "median", "q3", "max"]
if not set(need) <= set(data.columns):
    raise SystemExit(
        "The file needs the columns "
        + ", ".join(need) + ".")
if data[need].isna().any(axis=None):
    raise SystemExit("A cell is empty.")
for column in ["min", "q1", "median", "q3", "max"]:
    if not pd.api.types.is_numeric_dtype(data[column]):
        raise SystemExit("A column of numbers holds text.")
if data["min"].min() < start or data["max"].max() > end:
    raise SystemExit("A value lies outside the axis.")
five = data[need[2:]].to_numpy()
if (five[:, 1:] < five[:, :-1]).any():
    raise SystemExit("The five numbers are out of order.")
if data.duplicated(["graph", "group"]).any():
    raise SystemExit(
        "A group appears twice in one graph.")
words = [*data["graph"], *data["group"], y_label]
if re.search("[&<>]", "".join(map(str, words))):
    raise SystemExit("Leave out the signs &, < and >.")
# Rows of one graph stand together.
order = {g: i for i, g in enumerate(data["graph"].unique())}
data = data.sort_values("graph", key=lambda g: g.map(order),
                        kind="stable", ignore_index=True)

# 3 Analyze
top, bottom, left, right = 20, 250, 70, 460
unit = (bottom - top) / (end - start)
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
    ink = 'stroke="#222222" stroke-width="2"'
    wide = (right - left) / len(part)
    for i in range(len(part)):
        x = left + (i + 0.5) * wide
        five = part.iloc[i][["min", "q1", "median", "q3",
                             "max"]].astype(float)
        y = (bottom - (five - start) * unit).to_list()
        for a, b in [(y[0], y[1]), (y[3], y[4])]:
            svg.append(f'<line x1="{x:.2f}" y1="{a:.2f}" '
                       f'x2="{x:.2f}" y2="{b:.2f}" {ink}/>')
        svg.append(f'<rect x="{x - 40:.2f}" y="{y[3]:.2f}" '
                   f'width="80" height="{y[1] - y[3]:.2f}" '
                   f'fill="#a9c3da"/>')
        for a in y:
            svg.append(f'<line class="mark" '
                       f'x1="{x - 40:.2f}" y1="{a:.2f}" '
                       f'x2="{x + 40:.2f}" y2="{a:.2f}" '
                       f'{ink}/>')
        for a in [x - 40, x + 40]:
            svg.append(f'<line '
                       f'x1="{a:.2f}" y1="{y[1]:.2f}" '
                       f'x2="{a:.2f}" y2="{y[3]:.2f}" '
                       f'{ink}/>')
        svg.append(f'<text class="name" '
                   f'x="{x:.2f}" y="272" '
                   f'text-anchor="middle">'
                   f'{part["group"].iloc[i]}</text>')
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
    names = re.findall(r'class="name".*>(.*)</text>', text)
    marks = re.findall(
        r'class="mark" x1="\S+" y1="(\S+)"', text)
    five = [round(v1 + (float(y) - y1) * per, 2)
            for y in marks]
    for i in range(len(names)):
        found.append(
            [name, names[i], *five[5 * i:5 * i + 5]])
back = pd.DataFrame(found, columns=need)
if len(back) != len(data):
    raise SystemExit("A box is missing in the picture.")
for column in ["min", "q1", "median", "q3", "max"]:
    gap = (back[column] - data[column]).abs().max()
    if gap > line_step / 10:
        raise SystemExit(
            "The picture and the numbers differ.")

# 4 Report
back.to_csv("read_back.csv", index=False)
say = []
for name, part in data.groupby("graph", sort=False):
    say.append([name, (
        f"Box plot. The vertical axis shows {y_label}, "
        f"from {start:g} to {end:g}, with a number every "
        f"{label_step:g} and a light line every "
        f"{line_step:g}. "
        f"Boxes from left to right: "
        f"{', '.join(map(str, part['group']))}.")])
say = pd.DataFrame(say, columns=["graph", "description"])
say.to_csv("descriptions.csv", index=False)
print("graphs drawn:", len(say))
print("boxes drawn:", len(data))
print("boxes read back:", len(back))
for i in range(len(back)):
    row = [f"{x:g}" if isinstance(x, float) else str(x)
           for x in back.iloc[i]]
    print(f"box {i + 1}: {', '.join(row)}")
