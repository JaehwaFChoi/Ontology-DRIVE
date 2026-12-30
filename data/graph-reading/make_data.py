"""Make the simulated graph-reading study from settings.yml and answers.txt.

    python bank/data/graph-reading/make_data.py           writes the files
    python bank/data/graph-reading/make_data.py --check   compares them

No student took part. codebook.md describes every file and column.
"""

from __future__ import annotations

import csv
import io
import sys
from pathlib import Path

import numpy as np
import yaml

HERE = Path(__file__).resolve().parent
S = yaml.safe_load((HERE / "settings.yml").read_text(encoding="utf-8"))
METHODS = ["usual", "practice", "feedback"]
ITEMS = [f"q{i}" for i in range(1, 21)]
CONF = [f"c{i}" for i in range(1, 9)]
LETTERS = "ABCD"

# The plan of the test: item, graph, level, item model, and the mistakes behind
# the three wrong options. Forms A and B hold one item from each model.
PLAN = [
    ("bar", "read", "bar-value", "scale-step", "wrong-bar", "nearest-line"),
    ("bar", "compare", "bar-larger", "looks-only", "wrong-bar", "same"),
    ("bar", "compare", "bar-difference", "adds", "scale-step", "reads-one-bar"),
    ("bar", "compare", "bar-times", "subtracts", "upside-down", "scale-step"),
    ("bar", "conclude", "bar-cut-axis", "looks-only", "beyond-data", "same"),
    ("line", "read", "line-value", "scale-step", "other-axis", "wrong-line"),
    ("line", "compare", "line-change", "reads-end-only", "adds", "wrong-line"),
    ("line", "compare", "line-steepest", "highest-point", "wrong-line", "other-axis"),
    ("line", "conclude", "line-forecast", "beyond-data", "cause", "looks-only"),
    ("histogram", "read", "histogram-count", "scale-step", "other-axis", "wrong-bar"),
    ("histogram", "compare", "histogram-share", "forgets-total", "wrong-bar", "adds"),
    ("histogram", "conclude", "histogram-shape", "looks-only", "other-axis", "beyond-data"),
    ("box", "read", "box-median", "takes-for-mean", "box-edge", "whisker-end"),
    ("box", "compare", "box-spread", "whisker-as-count", "median-instead", "looks-only"),
    ("box", "conclude", "box-groups", "beyond-data", "whisker-as-count", "same"),
    ("scatter", "read", "scatter-point", "other-axis", "scale-step", "wrong-point"),
    ("scatter", "read", "scatter-count", "scale-step", "other-axis", "forgets-total"),
    ("scatter", "compare", "scatter-stronger", "steeper-is-stronger", "same", "looks-only"),
    ("scatter", "conclude", "scatter-cause", "cause", "beyond-data", "same"),
    ("scatter", "conclude", "scatter-outlier", "ignores-point", "cause", "looks-only"),
]
WRONG_KEY_ITEM = "q7"  # the practice key has this item wrong on purpose


def logistic(x):
    return 1 / (1 + np.exp(-x))


def plan_items(rng):
    """One row per item: plan, keys of both forms, mistake behind each option."""
    keys = {f: list(rng.permutation(list(LETTERS) * 5)) for f in "AB"}
    rows = []
    for i, (graph, level, model, *errors) in enumerate(PLAN):
        row = {"item": ITEMS[i], "graph": graph, "level": level, "model": model}
        for form in "AB":
            key = str(keys[form][i])
            wrong = [str(e) for e in rng.permutation(errors)]
            row[f"key_{form}"] = key
            for letter in LETTERS:
                row[f"{form}_{letter}"] = "key" if letter == key else wrong.pop(0)
        rows.append(row)
    return rows


def answer_test(rng, skill, form, items, a, b):
    """The option each student chose on each item ('' for a blank)."""
    g = S["items"]["guess"]
    out = []
    for theta in skill:
        row = []
        for j, item in enumerate(items):
            right = rng.random() < g + (1 - g) * logistic(a[j] * (theta - b[j]))
            weights = rng.dirichlet([6, 4, 2])
            wrong = [x for e in PLAN[j][3:] for x in LETTERS if item[f"{form}_{x}"] == e]
            pick = str(rng.choice(wrong, p=weights))
            blank = rng.random() < S["items"]["omitted"]
            row.append("" if blank else item[f"key_{form}"] if right else pick)
        out.append(row)
    return out


def total(answers, items, form):
    return sum(x == i[f"key_{form}"] for x, i in zip(answers, items))


def confidence_score(row):
    """Mean of the answers after the reversed statements are turned around."""
    got = [(6 - int(row[c])) if c in S["confidence"]["reversed"] else int(row[c]) for c in CONF if row[c] != ""]
    return f"{sum(got) / len(got):.2f}" if len(got) >= S["confidence"]["needed_for_score"] else ""


def make():
    rng = np.random.default_rng(S["seed"])
    n = 3 * S["students_per_method"]
    items = plan_items(rng)
    lo, hi = S["items"]["a"]["low"], S["items"]["a"]["high"]
    a = rng.uniform(lo, hi, 20)
    for q, value in S["items"]["weak_item"].items():
        a[ITEMS.index(q)] = value
    b = np.array([S["items"]["difficulty"][i["level"]] + S["items"]["graph"][i["graph"]] for i in items])
    b = b + rng.normal(0, 0.25, 20)

    ids = [f"S{i:03d}" for i in range(1, n + 1)]
    method = rng.permutation(np.repeat(METHODS, S["students_per_method"]))
    grade = rng.choice(list(S["grades"]), n, p=list(S["grades"].values()))
    m, sd = S["practice_minutes"]["mean"], S["practice_minutes"]["sd"]
    minutes = np.array([rng.gamma((m[x] / sd) ** 2, sd**2 / m[x]) for x in method]).round().astype(int)
    k = S["skill"]
    before = rng.normal(0, k["sd_before"], n) + k["per_grade"] * (grade - 10)
    after = (before + np.array([k["gain"][x] for x in method]) + rng.normal(0, k["gain_sd"], n)
             + k["per_minute"] * (minutes - 75))
    later = after - np.array([k["loss_until_followup"][x] for x in method]) - rng.normal(0, k["loss_sd"], n)

    tests = {"pretest": ("A", answer_test(rng, before, "A", items, a, b)),
             "posttest": ("B", answer_test(rng, after, "B", items, a, b)),
             "followup": ("A", answer_test(rng, later, "A", items, a, b))}
    absent_post = rng.random(n) < np.array([S["absent"]["posttest"][x] for x in method])
    absent_later = rng.random(n) < S["absent"]["followup"]
    no_minutes = rng.random(n) < S["practice_minutes"]["missing"]

    c = S["confidence"]
    feel = c["from_skill"] * after + c["per_minute"] * (minutes - 75) + rng.normal(0, c["noise_sd"], n)
    feel = (feel - feel.mean()) / feel.std()
    load = rng.uniform(c["loading"]["low"], c["loading"]["high"], 8)
    raw = load * feel[:, None] + np.sqrt(1 - load**2) * rng.normal(0, 1, (n, 8)) + rng.normal(0, 0.25, 8)
    level = 1 + (raw[:, :, None] > np.array([-1.5, -0.6, 0.35, 1.25])).sum(axis=2)
    for j, name in enumerate(CONF):
        if name in c["reversed"]:
            level[:, j] = 6 - level[:, j]
    present = np.flatnonzero(~absent_post)
    for i in rng.choice(present, c["same_answer_to_all"], replace=False):
        level[i, :] = rng.integers(3, 6)
    skipped = rng.random((n, 8)) < c["missing"]

    study, answers = [], []
    for i in range(n):
        row = {"id": ids[i], "method": str(method[i]), "grade": int(grade[i]),
               "practice_minutes": "" if no_minutes[i] else int(minutes[i])}
        for t, (form, got) in tests.items():
            away = {"pretest": False, "posttest": absent_post[i], "followup": absent_later[i]}[t]
            row[t] = "" if away else total(got[i], items, form)
            if not away:
                answers.append({"id": ids[i], "time": t, "form": form, **dict(zip(ITEMS, got[i]))})
        row["passed"] = "" if absent_post[i] else "yes" if row["posttest"] >= S["pass_mark"] else "no"
        for j, name in enumerate(CONF):
            row[name] = "" if absent_post[i] or skipped[i, j] else int(level[i, j])
        row["confidence"] = confidence_score(row)
        study.append(row)
    study.sort(key=lambda r: (METHODS.index(r["method"]), r["id"]))
    order = {t: k for k, t in enumerate(tests)}
    answers.sort(key=lambda r: (order[r["time"]], r["id"]))
    texts, codes = written(rng, study)
    return {"study.csv": study, "test_items.csv": items, "test_answers.csv": answers,
            "written_answers.csv": texts, "written_codes.csv": codes,
            "study_raw.csv": spoil(rng, study), "test_key_practice.csv": practice_key(items)}


CODES = {"S": "scale", "C": "clutter", "T": "type", "M": "calculation",
         "I": "meaning", "A": "attention", "N": "nothing", "O": "other"}


def written(rng, study):
    """Give the written answers to the students who took the posttest. 'Nothing
    was hard' goes to students with high scores; the rest is random."""
    pool = [x.split("|", 1) for x in (HERE / "answers.txt").read_text(encoding="utf-8").splitlines()
            if x and not x.startswith("#")]
    here = [r for r in study if r["posttest"] != ""]
    # the blanks: the planned share, or more when there are fewer answers than students
    blanks = max(round(S["written_answers"]["blank"] * len(here)), len(here) - len(pool))
    writers = [here[i] for i in rng.permutation(len(here))[blanks:]]
    pool = [pool[i] for i in rng.permutation(len(pool))[:len(writers)]]
    easy = [p for p in pool if p[0] == "N"]
    high = sorted(writers, key=lambda r: -r["posttest"])[:4 * len(easy)]
    happy = {high[i]["id"] for i in rng.choice(len(high), len(easy), replace=False)}
    rest = iter([p for p in pool if p[0] != "N"])
    given = {r["id"]: easy.pop() if r["id"] in happy else next(rest) for r in writers}
    ids = sorted(r["id"] for r in here)
    texts = [{"id": i, "why_hard": given[i][1] if i in given else ""} for i in ids]
    codes = [{"id": i, "first": CODES[given[i][0][0]],
              "second": CODES[given[i][0][1]] if len(given[i][0]) > 1 else ""} for i in ids if i in given]
    return texts, codes


ERRORS: list[dict] = []


def spoil(rng, study):
    """The file as it was first typed in: study.csv with planted errors, all of
    which can be found and put right (errors.csv lists them)."""
    ERRORS.clear()
    raw = [{k: v for k, v in r.items() if k not in ("passed", "confidence")} for r in study]
    raw = [raw[i] for i in rng.permutation(len(raw))]

    def note(row, column, wrong, how):
        ERRORS.append({"id": row["id"], "column": column, "clean": row.get(column, ""), "raw": wrong, "how_to_find": how})
        if column in row:
            row[column] = wrong

    def pick(test, count):
        used = {e["id"] for e in ERRORS}
        ok = [r for r in raw if test(r) and r["id"] not in used]
        return [ok[i] for i in rng.choice(len(ok), count, replace=False)]

    for wrong, name in [("feedbak", "feedback"), ("Practice", "practice"), ("usual ", "usual"), ("Feedback", "feedback")]:
        for r in pick(lambda r: r["method"] == name, 2):
            note(r, "method", wrong, "list the names of the groups")
    for r in pick(lambda r: 11 <= (r["posttest"] or 0) <= 19, 1):
        note(r, "posttest", int(str(r["posttest"])[::-1]), "above 20; count the test again")
    for r in pick(lambda r: r["pretest"] >= 2, 1):
        note(r, "pretest", -r["pretest"], "below 0; count the test again")
    for r in pick(lambda r: r["grade"] == 10, 1):
        note(r, "grade", 100, "not 9, 10 or 11; one 0 too many")
    for r in pick(lambda r: r["practice_minutes"] != "", 3):
        note(r, "practice_minutes", f"{r['practice_minutes']} min", "text in a column of numbers")
    for r in pick(lambda r: r["practice_minutes"] == "", 2):
        note(r, "practice_minutes", 999, "a code for a missing value")
    for r in pick(lambda r: r["followup"] == "", 3):
        note(r, "followup", "N/A", "a word for a missing value")
    for r in pick(lambda r: r["posttest"] != "" and any(r[c] == "" for c in CONF), 1):
        column = next(c for c in CONF if r[c] == "")
        note(r, column, 7, "above 5; the paper form has no answer here")
    for r in pick(lambda r: True, 2):
        ERRORS.append({"id": r["id"], "column": "(row)", "clean": "once", "raw": "twice", "how_to_find": "count the ids"})
        raw.insert(int(rng.integers(0, len(raw))), dict(r))
    return raw


def practice_key(items):
    """The key of form B with one item wrong on purpose."""
    out = []
    for i in items:
        key = i["key_B"]
        if i["item"] == WRONG_KEY_ITEM:
            key = next(x for x in LETTERS if i[f"B_{x}"] == PLAN[ITEMS.index(WRONG_KEY_ITEM)][3])
        out.append({"item": i["item"], "key": key})
    return out


def as_csv(rows):
    f = io.StringIO()
    w = csv.DictWriter(f, list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return f.getvalue()


def main():
    files = {name: as_csv(rows) for name, rows in make().items()}
    files["errors.csv"] = as_csv(ERRORS)
    bad = []
    for name, text in files.items():
        path = HERE / name
        if "--check" in sys.argv:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                bad.append(name)
        else:
            path.write_text(text, encoding="utf-8")
    if bad:
        sys.exit("not what make_data.py gives: " + ", ".join(bad))
    print(f"graph-reading: {len(files)} files " + ("match" if "--check" in sys.argv else "written"))


if __name__ == "__main__":
    main()
