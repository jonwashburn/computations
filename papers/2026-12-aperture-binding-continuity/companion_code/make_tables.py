"""Writes the tables and the data behind every figure as CSV files.

    python3 make_tables.py <folder with fixtures.json> <folder for the CSV files>

Every numeric column says in its heading where its numbers come from:
[Calculated], [Model input / derived bound], [Postulate], [Estimated], or [Assumed].
Mixed tables carry per-column provenance tags so input coordinates are not mislabelled
as calculated outputs. Exact rational rows are written as exact fractions where available.
Standard library only.
"""
from __future__ import annotations

import csv
import json
import os
import sys


def text(x):
    if x is None:
        return ""
    return f"{x:.15g}" if isinstance(x, float) else str(x)


def leaf_value(leaf):
    if "text" in leaf:
        return leaf["text"]
    return text(leaf.get("exact", leaf["value"]))


def is_leaf(x):
    return isinstance(x, dict) and "tag" in x and ("value" in x or "text" in x)


class Tables:
    def __init__(self, folder):
        self.folder, self.names = folder, []
        os.makedirs(folder, exist_ok=True)

    def write(self, name, head, rows):
        with open(os.path.join(self.folder, name + ".csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(head)
            w.writerows(rows)
        self.names.append(name)

    def array(self, name, table):
        """a table of fixtures.json, using per-column provenance tags and exact rational rows when supplied"""
        col_tags = table.get("column_tags")
        if col_tags is not None and len(col_tags) == len(table["columns"]):
            head = [f"{c} {t}" if t else c for c, t in zip(table["columns"], col_tags)]
        else:
            head = [f"{c} {table['tag']}" for c in table["columns"]]
        src_rows = table.get("exact_rows", table["rows"])
        rows = [[text(x) for x in r] for r in src_rows]
        self.write(name, head, rows)

    def cases(self, name, group, first="case"):
        """one row for each member of a group, one column for each leaf in it"""
        members = [(k, d) for k, d in group.items() if isinstance(d, dict) and any(is_leaf(x) for x in d.values())]
        fields = list(dict.fromkeys(k for _, d in members for k, x in d.items() if is_leaf(x)))
        head, columns = [first], [[k for k, _ in members]]
        for field in fields:
            leaves = [d.get(field) for _, d in members]
            tags = {x["tag"] for x in leaves if x}
            if len(tags) == 1:
                head.append(f"{field} {next(iter(tags))}")
                columns.append([leaf_value(x) if x else "" for x in leaves])
            else:
                head.append(field)
                columns.append([leaf_value(x) if x else "" for x in leaves])
                head.append(f"{field}: provenance")
                columns.append([x["tag"] if x else "" for x in leaves])
        self.write(name, head, list(zip(*columns)))


def tables(F, folder):
    T = Tables(folder)

    # Part 1: Aperture law
    ap = F["aperture"]
    T.cases("aperture_even_points", ap["even"]["points"], "point")
    T.array("aperture_even_grid", ap["even"]["grid"])
    T.array("aperture_without_an_end", ap["even"]["without_an_end"]["grid"])
    T.cases("aperture_uneven_points", ap["uneven"]["points"], "pair")
    T.array("aperture_uneven_grid", ap["uneven"]["grid"])
    T.array("aperture_history_steps", ap["history"]["steps"])
    T.array("aperture_history_exchanges", ap["history"]["list"])
    T.cases("aperture_dial_points", ap["dial"]["points"], "setting")
    T.array("aperture_dial_grid", ap["dial"]["grid"])
    T.array("aperture_silence_by_moment", ap["silence"]["by_moment"])
    T.array("aperture_silence_by_width", ap["silence"]["by_width"])
    T.cases("aperture_carrier_cases", ap["carrier"]["cases"], "case")
    T.cases("aperture_rivals", ap["rivals"], "wrong_rule")

    # Part 2: Binding score
    bd = F["binding"]
    matched = {k: bd[k] for k in ("k3", "k257", "k2049")}
    T.cases("binding_matched_six", matched, "scale")
    T.array("binding_by_rounds", bd["by_rounds"])
    T.array("binding_routes", bd["routes"])
    T.array("binding_ladder_k257", bd["ladder"]["k257"]["above"])
    T.array("binding_ladder_k2049", bd["ladder"]["k2049"]["above"])
    T.cases("binding_obstructions", bd["obstructions"], "obstruction")

    # Part 3: Whole and continuity
    wk = dict(F["whole"]["kinds"])
    wk["columns"] = ["phi_above_theta" if c == "one_perspective" else c for c in wk["columns"]]
    T.array("whole_kinds", wk)
    ct = F["continuity"]
    T.cases("continuity_cases", ct["table"], "case")
    T.cases("continuity_c1_false_controls", ct["c1_false_controls"], "case")
    T.cases("continuity_k257", ct["k257"], "case")
    T.array("continuity_implications", ct["implications"]["rows"])
    T.cases("continuity_too_little", ct["too_little"], "case")

    # Curves for drawings
    cv = F["curves"]
    T.array("curve_even", cv["even"])
    T.array("curve_uneven", cv["uneven"])
    T.array("curve_dial", cv["dial"])
    T.array("curve_binding", cv["binding"])

    # Open questions and scope notes
    open_rows = []
    if is_leaf(F["open"].get("threshold")):
        open_rows.append(["threshold", F["open"]["threshold"]["text"], F["open"]["threshold"]["tag"]])
    for k, note in F["open"].get("scope_notes", {}).items():
        open_rows.append([k, note, "Open / scope boundary"])
    T.write("open_questions", ["topic", "statement", "status"], open_rows)
    return T.names


if __name__ == "__main__":
    if not __debug__:
        sys.exit("run without -O")
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    with open(os.path.join(sys.argv[1], "fixtures.json"), encoding="utf-8") as f:
        names = tables(json.load(f), sys.argv[2])
    print(f"{len(names)} CSV files")
