# 1 Settings
report = "report.txt"
outputs = ["output.txt"]
skip = ["95"]

# 2 Read and check
import os
import re

for name in [report] + outputs:
    if not os.path.exists(name):
        raise SystemExit(
            "A file in the settings is not there: " + name)
printed = []
for name in outputs:
    with open(name, encoding="utf-8-sig") as f:
        for line in f:
            label, sign, value = line.rpartition(": ")
            value = value.strip()
            if not re.fullmatch(
                    r"[-+]?[0-9.]+(e[-+]?[0-9]+)?", value):
                continue
            if len(outputs) > 1:
                label = label + " [" + name + "]"
            printed.append((label.strip(), float(value)))
if len(printed) == 0:
    raise SystemExit("The output has no line that ends "
                     "with a label, a colon and a number.")
with open(report, encoding="utf-8-sig") as f:
    lines = f.read().replace("\u2212", "-").splitlines()

# 3 Analyze
number = (r"(<\s*)?(?<![\w.])(-?)"
          r"([0-9]{1,3}(?:,[0-9]{3})+(?:\.[0-9]+)?"
          r"|[0-9]*\.[0-9]+|[0-9]+)(%?)")
rows = []
for n, line in enumerate(lines, 1):
    for m in re.finditer(number, line):
        less, minus, digits, percent = m.groups()
        if digits in skip:
            continue
        decimals = len(digits.partition(".")[2])
        half = 0.5 * 10 ** -decimals + 1e-9
        size = float(digits.replace(",", ""))
        value = -size if minus else size
        same, turned = [], []
        for label, y in printed:
            if less:
                if re.search(r"\bp\b", label) and y < size:
                    same.append(label)
                continue
            for z in [y, 100 * y] if percent else [y]:
                if abs(z - value) <= half:
                    same.append(label)
                elif abs(z + value) <= half:
                    turned.append(label)
        shown = ("< " if less else "") + minus + digits
        rows.append((n, shown + percent, same, turned))
if len(rows) == 0:
    raise SystemExit("The report has no number to check.")

# 4 Report
found = other = 0
for k, (n, shown, same, turned) in enumerate(rows, 1):
    if same:
        found += 1
        result = "; ".join(same)
    elif turned:
        other += 1
        result = "OTHER SIGN; " + "; ".join(turned)
    else:
        result = "NOT FOUND"
    print(f"{k}. {shown} (line {n}): {result}")
print("numbers checked:", len(rows))
print("found:", found)
print("found with the other sign:", other)
print("not found:", len(rows) - found - other)
