"""Make the simulated study-groups survey from settings.yml and answers.txt.

    python bank/data/study-groups/make_data.py           writes the files
    python bank/data/study-groups/make_data.py --check   compares them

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
GROUPS = list(S["group"])
ITEMS = [f"b{i}" for i in range(1, 7)]
CODES = {"T": "time", "P": "people", "E": "teaching", "M": "materials", "H": "health", "S": "space_money", "N": "nothing", "O": "other"}
ERRORS: list[dict] = []


def belonging(row):
    got = [6 - row[b] if b in S["belonging"]["reversed"] else row[b] for b in ITEMS if row[b] != ""]
    return f"{sum(got) / len(got):.2f}" if len(got) >= S["belonging"]["needed_for_score"] else ""


def make():
    rng = np.random.default_rng(S["seed"])
    n = S["students"]
    z = rng.normal(0, 1, n)
    entry = np.clip(S["entry_score"]["mean"] + S["entry_score"]["sd"] * z, 0, 100).round()
    housing = rng.choice(list(S["housing"]), n, p=list(S["housing"].values()))
    group = []
    for i in range(n):
        w = np.array([np.log(S["group"][g]) + S["choice_by_entry"][g] * z[i]
                      + (S["in_person_by_housing"][housing[i]] if g == "in_person" else 0) for g in GROUPS])
        p = np.exp(w) / np.exp(w).sum()
        group.append(str(rng.choice(GROUPS, p=p)))
    h, e, s, b = S["study_hours"], S["exam"], S["sleep"], S["belonging"]
    hours = np.clip(rng.normal(h["mean"], h["sd"], n) + [h["by_group"][g] for g in group], 0, None).round()
    exam = (e["mean"] + e["per_entry_point"] * (entry - S["entry_score"]["mean"]) + e["per_study_hour"] * (hours - h["mean"])
            + [e["by_group"][g] for g in group] + rng.normal(0, e["noise_sd"], n))
    exam = np.clip(exam, 0, 100).round()
    first = rng.normal(s["mean"], s["sd"], n)
    later = first + rng.normal(s["change"], s["change_sd"], n)
    feel = rng.normal(0, 1, n) + [b["by_group"][g] for g in group]
    load = rng.uniform(b["loading"]["low"], b["loading"]["high"], 6)
    raw = load * feel[:, None] + np.sqrt(1 - load**2) * rng.normal(0, 1, (n, 6))
    level = 1 + (raw[:, :, None] > np.array([-1.6, -0.7, 0.2, 1.2])).sum(axis=2)
    m = S["missing"]
    gone = {k: rng.random(n) < m[k] for k in ("final_exam", "study_hours", "sleep_week10")}
    skip = rng.random((n, 6)) < m["statement"]
    rows = []
    for i in range(n):
        r = {"id": f"P{i + 1:03d}", "group": group[i], "housing": str(housing[i]), "entry_score": int(entry[i]),
             "study_hours": "" if gone["study_hours"][i] else int(hours[i]),
             "sleep_week1": f"{first[i]:.1f}", "sleep_week10": "" if gone["sleep_week10"][i] else f"{later[i]:.1f}",
             "final_exam": "" if gone["final_exam"][i] else int(exam[i])}
        r["passed"] = "" if gone["final_exam"][i] else "yes" if exam[i] >= S["pass_mark"] else "no"
        for j, name in enumerate(ITEMS):
            v = int(level[i, j])
            r[name] = "" if skip[i, j] else 6 - v if name in b["reversed"] else v
        r["belonging"] = belonging(r)
        rows.append(r)
    rows.sort(key=lambda r: (GROUPS.index(r["group"]), r["id"]))
    pool = [x.split("|", 1) for x in (HERE / "answers.txt").read_text(encoding="utf-8").splitlines() if x and not x.startswith("#")]
    who = sorted(rows[i]["id"] for i in rng.choice(n, len(pool), replace=False))
    mixed = [pool[i] for i in rng.permutation(len(pool))]
    texts = [{"id": i, "what_would_help": t} for i, (_, t) in zip(who, mixed)]
    codes = [{"id": i, "first": CODES[c[0]], "second": CODES[c[1]] if len(c) > 1 else ""} for i, (c, _) in zip(who, mixed)]
    return {"survey.csv": rows, "survey_raw.csv": spoil(rng, rows), "written_answers.csv": texts, "written_codes.csv": codes}


def spoil(rng, rows):
    """The file as first typed in, with planted errors; errors.csv lists them."""
    ERRORS.clear()
    raw = [{k: v for k, v in r.items() if k not in ("passed", "belonging")} for r in rows]
    raw = [raw[i] for i in rng.permutation(len(raw))]

    def change(test, count, column, wrong, how):
        used = {e["id"] for e in ERRORS}
        ok = [r for r in raw if test(r) and r["id"] not in used]
        for i in rng.choice(len(ok), count, replace=False):
            r = ok[i]
            new = wrong(r[column])
            ERRORS.append({"id": r["id"], "column": column, "clean": r[column], "raw": new, "how_to_find": how})
            r[column] = new

    change(lambda r: r["group"] == "in_person", 3, "group", lambda v: "in person", "list the names of the groups")
    change(lambda r: r["group"] == "online", 2, "group", lambda v: "Online", "list the names of the groups")
    change(lambda r: r["housing"] == "campus", 2, "housing", lambda v: "campus ", "list the names; a space at the end")
    change(lambda r: r["sleep_week1"].startswith("7"), 1, "sleep_week1", lambda v: v.replace(".", ""), "more than 24 hours; the decimal point is lost")
    change(lambda r: r["study_hours"] != "", 2, "study_hours", lambda v: f"{v} h", "text in a column of numbers")
    change(lambda r: r["final_exam"] == "", 3, "final_exam", lambda v: 999, "above 100; a code for a missing value")
    for i in rng.choice(len(raw), 1):
        r = raw[i]
        ERRORS.append({"id": r["id"], "column": "(row)", "clean": "once", "raw": "twice", "how_to_find": "count the ids"})
        raw.insert(int(rng.integers(0, len(raw))), dict(r))
    return raw


def as_csv(rows):
    f = io.StringIO()
    w = csv.DictWriter(f, list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return f.getvalue()


def main():
    files = {name: as_csv(rows) for name, rows in make().items()}
    files["errors.csv"] = as_csv(ERRORS)
    check = "--check" in sys.argv
    bad = [n for n, t in files.items() if check and (not (HERE / n).exists() or (HERE / n).read_text(encoding="utf-8") != t)]
    if bad:
        sys.exit("not what make_data.py gives: " + ", ".join(bad))
    if not check:
        for n, t in files.items():
            (HERE / n).write_text(t, encoding="utf-8")
    print(f"study-groups: {len(files)} files " + ("match" if check else "written"))


if __name__ == "__main__":
    main()
