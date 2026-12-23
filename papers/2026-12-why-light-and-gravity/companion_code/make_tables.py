"""Writes every table and figure dataset from fixtures.json as CSV files.

    python3 make_tables.py <folder with fixtures.json> <folder for the CSV files>

Every column header states the exact epistemic provenance tag of its entries:
  [Calculated], [Model input / derived bound], [Estimated], or [Assumed].
Input columns (such as chosen angles, viewing directions, or switch settings) carry
[Model input / derived bound] even inside tables whose other columns are [Calculated].
Where provenance differs across rows, an explicit provenance column is added.
Complex numbers occupy two columns (.re and .im). Exact fractions stay fractions.
Standard library only.
"""
from __future__ import annotations

import csv
import json
import os
import sys


def text(x):
    return f"{x:.15g}" if isinstance(x, float) else str(x)


def parts(leaf):
    """[(suffix, cell_text)] for one value or text leaf"""
    if "text" in leaf:
        return [("", leaf["text"])]
    v = leaf.get("exact", leaf["value"])
    return [(".re", text(v[0])), (".im", text(v[1]))] if isinstance(v, list) else [("", text(v))]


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
        first = table["rows"][0]
        ctags = table.get("column_tags", [table["tag"]] * len(table["columns"]))
        head = []
        for col, x, tag in zip(table["columns"], first, ctags):
            if isinstance(x, list):
                head.extend([f"{col}.re {tag}", f"{col}.im {tag}"])
            else:
                head.append(f"{col} {tag}")
        self.write(name, head,
                   [[text(y) for x in r for y in (x if isinstance(x, list) else [x])] for r in table["rows"]])

    def cases(self, name, group, first="name", keys=None):
        order = keys if keys is not None else [k for k, d in group.items() if isinstance(d, dict) and any(is_leaf(x) for x in d.values())]
        members = [(k, group[k]) for k in order if isinstance(group.get(k), dict)]
        fields = list(dict.fromkeys(k for _, d in members for k, x in d.items() if is_leaf(x)))
        head, columns = [first], [[k for k, _ in members]]
        for field in fields:
            leaves = [d.get(field) for _, d in members]
            tags = {x["tag"] for x in leaves if x}
            endings = max((parts(x) for x in leaves if x), key=len)
            for i, (ending, _) in enumerate(endings):
                head.append(f"{field}{ending}" + (f" {next(iter(tags))}" if len(tags) == 1 else ""))
                columns.append([(parts(x)[i][1] if i < len(parts(x)) else "0") if x else "" for x in leaves])
            if len(tags) > 1:
                head.append(f"{field}: provenance")
                columns.append([x["tag"] if x else "" for x in leaves])
        self.write(name, head, list(zip(*columns)))


def tables(F, folder):
    T = Tables(folder)

    # 1. The ladder of counts and reading acts
    T.cases("counts_ladder", F["counts"], first="count_key [Model input / derived bound]", keys=[str(n) for n in range(9)])
    T.array("reading_acts", F["counts"]["acts"]["list"])

    # 2. Deflection at an angle
    T.cases("deflection_angles", F["deflection"]["angles"], first="angle_deg [Model input / derived bound]", keys=["30", "45", "60", "90", "120", "180"])
    T.array("deflection_curve", F["deflection"]["curve"])

    # 3. Free strengths for 4..10 ends
    T.cases("conserved_one_process", F["conserved"]["one_process"], first="ends [Model input / derived bound]", keys=["4", "5", "6", "7", "8", "9", "10"])
    T.cases("conserved_every_process", F["conserved"]["every_process"], first="ends [Model input / derived bound]", keys=["4", "5", "6", "7", "8", "10"])

    # 4. Soft sums (+n and -n helicity) and little-group / soft scaling
    T.cases("faint_sums", F["faint"], first="case",
            keys=["count_2_charges", "count_2_lost", "count_4_equal", "count_4_tipped", "count_6_equal", "count_8_equal"])
    T.cases("faint_negative_helicity", F["faint"]["negative_helicity"], first="case",
            keys=["count_2_charges", "count_2_lost", "count_4_equal", "count_4_tipped"])
    T.write("faint_scaling", ["check", "ratio [Calculated]"],
            [[k, parts(v)[0][1]] for k, v in F["faint"]["scaling"].items() if is_leaf(v)])

    # 5. Mirror signs
    T.cases("mirror_signs", F["mirror"], first="count", keys=["count_2", "count_4", "count_6", "count_8"])

    # 6. Equal strength, massive bodies (including backscatter endpoint), and tipping
    eq = F["equal_strength"]
    eq_rows = [
        ["hammer_mass", text(eq["kinds"]["hammer_mass"]["exact"]), eq["kinds"]["hammer_mass"]["tag"]],
        ["feather_mass", text(eq["kinds"]["feather_mass"]["exact"]), eq["kinds"]["feather_mass"]["tag"]],
        ["free_strengths.all_linked", text(eq["free_strengths"]["all_linked"]["exact"]), eq["free_strengths"]["all_linked"]["tag"]],
        ["free_strengths.feather_not_linked", text(eq["free_strengths"]["feather_not_linked"]["exact"]), eq["free_strengths"]["feather_not_linked"]["tag"]],
        ["bodies.count_2", text(eq["bodies"]["count_2"]["exact"]), eq["bodies"]["count_2"]["tag"]],
        ["bodies.count_4", text(eq["bodies"]["count_4"]["exact"]), eq["bodies"]["count_4"]["tag"]],
        ["bodies.count_6", text(eq["bodies"]["count_6"]["exact"]), eq["bodies"]["count_6"]["tag"]],
        ["bodies.backscatter_equal_mass.count_2", text(eq["bodies"]["backscatter_equal_mass"]["count_2"]["exact"]), eq["bodies"]["backscatter_equal_mass"]["count_2"]["tag"]],
        ["bodies.backscatter_equal_mass.count_4", text(eq["bodies"]["backscatter_equal_mass"]["count_4"]["exact"]), eq["bodies"]["backscatter_equal_mass"]["count_4"]["tag"]],
        ["bodies.backscatter_equal_mass.count_6", text(eq["bodies"]["backscatter_equal_mass"]["count_6"]["exact"]), eq["bodies"]["backscatter_equal_mass"]["count_6"]["tag"]],
        ["bodies.backscatter_unequal_mass.count_2", text(eq["bodies"]["backscatter_unequal_mass"]["count_2"]["exact"]), eq["bodies"]["backscatter_unequal_mass"]["count_2"]["tag"]],
        ["bodies.backscatter_unequal_mass.count_4", text(eq["bodies"]["backscatter_unequal_mass"]["count_4"]["exact"]), eq["bodies"]["backscatter_unequal_mass"]["count_4"]["tag"]],
        ["bodies.backscatter_unequal_mass.count_6", text(eq["bodies"]["backscatter_unequal_mass"]["count_6"]["exact"]), eq["bodies"]["backscatter_unequal_mass"]["count_6"]["tag"]],
        ["tipped.delta", text(eq["tipped"]["delta"]["exact"]), eq["tipped"]["delta"]["tag"]],
        ["tipped.deg_60", text(eq["tipped"]["deg_60"]["exact"]), eq["tipped"]["deg_60"]["tag"]],
        ["tipped.deg_90", text(eq["tipped"]["deg_90"]["value"]), eq["tipped"]["deg_90"]["tag"]],
        ["tipped.deg_180", text(eq["tipped"]["deg_180"]["exact"]), eq["tipped"]["deg_180"]["tag"]],
    ]
    T.write("equal_strength_summary", ["quantity", "value", "provenance"], eq_rows)
    T.array("equal_strength_tipped_curve", eq["tipped"]["curve"])

    # 7. Self-interaction
    sa = F["self_action"]
    T.cases("self_action_counts", sa["counts"], first="count [Model input / derived bound]", keys=["0", "2", "4", "6", "8"])
    T.cases("self_action_weights", sa["weights"], first="angle", keys=["at_3_4_5", "deg_60", "deg_90"])
    T.write("self_action_impostors", ["impostor", "key", "value", "provenance"], [
        [imp, k, parts(v)[0][1], v["tag"]]
        for imp in ("two_gravities", "negative_kind", "mixture", "count_8_without_gravity", "scalar_fixed_s")
        for k, v in sa["impostors"][imp].items() if is_leaf(v)
    ] + [["tables_of_three_kinds", k, parts(v)[0][1], v["tag"]] for k, v in sa["tables_of_three_kinds"].items() if is_leaf(v)])

    # 8. Missing rule and shift clause
    T.array("missing_rule_readable", F["missing_rule"]["readable"])
    mw = F["missing_rule"]["worlds"]
    mw_rows = [
        [w, k, parts(v)[0][1], v["tag"]]
        for w in ("light_alone", "light_and_gravity")
        for k, v in mw[w].items() if is_leaf(v)
    ] + [
        ["witnesses", k, parts(v)[0][1], v["tag"]]
        for k, v in mw.items() if is_leaf(v)
    ]
    T.write("missing_rule_worlds", ["sector", "key", "value", "provenance"], mw_rows)
    sc = F["shift_clause"]
    T.write("shift_clause_sample",
            ["z [Model input / derived bound]", "light [Calculated]", "gravity [Calculated]"],
            [[z, parts(sc["sample"]["light"][f"z_{z}"])[0][1], parts(sc["sample"]["gravity"][f"z_{z}"])[0][1]] for z in ("0", "9", "99", "999")])
    T.cases("shift_clause_growth", sc["growth"], first="quantum", keys=["count_2", "count_4"])
    T.write("shift_clause_orientations", ["case", "degree [Calculated]"],
            [[k, parts(v)[0][1]] for k, v in sc["both_orientations"].items() if is_leaf(v)])
    T.array("shift_clause_switches", sc["switches"])

    # 9. Neutral atom and physical constants
    at = F["atom"]
    T.write("atom_charges",
            ["particle", "with_weak_ring [Calculated]", "without_weak_ring [Calculated]"],
            [[p, parts(at["charges"][p])[0][1], parts(at["without_weak_link"][p])[0][1]]
             for p in ("up", "down", "neutrino", "electron", "proton", "neutron")]
            + [["electron_plus_proton", parts(at["electron_plus_proton"])[0][1], parts(at["without_weak_link"]["electron_plus_proton"])[0][1]]])
    const_rows = []
    for sec in ("hydrogen", "pull_ratio"):
        for k, d in at[sec].items():
            if is_leaf(d):
                const_rows.append([f"{sec}.{k}", parts(d)[0][1], d.get("source", d.get("note", "")), d["tag"]])
    T.write("atom_hydrogen_and_constants", ["quantity", "value", "source_or_note", "provenance"], const_rows)

    # 10. Permanent soft marks
    mk = F["marks"]
    mark_rows = []
    for hist in ("history_a", "history_b"):
        h = mk[hist]
        for c in ("x", "y", "z"):
            mark_rows.append([hist, f"push.{c}", parts(h["push"][c])[0][1], h["push"][c]["tag"]])
        mark_rows.append([hist, "push_length", text(h["push_length"]["value"]), h["push_length"]["tag"]])
        mark_rows.append([hist, "push_length_square", parts(h["push_length_square"])[0][1], h["push_length_square"]["tag"]])
        for c in ("xx", "xy", "xz", "yy", "yz", "zz"):
            mark_rows.append([hist, f"shift.{c}", parts(h["shift"][c])[0][1], h["shift"][c]["tag"]])
        mark_rows.append([hist, "shift_length", text(h["shift_length"]["value"]), h["shift_length"]["tag"]])
        mark_rows.append([hist, "shift_length_square", parts(h["shift_length_square"])[0][1], h["shift_length_square"]["tag"]])
    T.write("marks_histories", ["history", "component", "value", "provenance"], mark_rows)
    T.array("marks_sky", mk["sky"])

    # 11. Empirical bounds
    meas_rows = []
    for grp, d in F["measured"].items():
        if isinstance(d, dict):
            for k, v in d.items():
                if is_leaf(v):
                    meas_rows.append([f"{grp}.{k}", parts(v)[0][1], v.get("source", ""), v.get("note", ""), v["tag"]])
    T.write("measured_bounds", ["measurement", "value", "source", "note", "provenance"], meas_rows)

    # 12. Assumptions and undecided items
    au_rows = [["assumed", k, v["text"], v["tag"]] for k, v in F["assumed"].items() if is_leaf(v)]
    au_rows += [["undecided", k, v["text"], v["tag"]] for k, v in F["undecided"].items() if is_leaf(v)]
    T.write("assumed_and_undecided", ["category", "item", "statement", "provenance"], au_rows)

    # 13. Randomized verification summary
    T.write("checks",
            ["name", "what", "cases [Calculated]", "limit [Calculated]"],
            [[k, d["what"], parts(d["cases"])[0][1], d["limit"]["text"]] for k, d in F["checks"].items() if isinstance(d, dict)])

    return T.names


if __name__ == "__main__":
    if not __debug__ or sys.flags.optimize or os.environ.get("PYTHONOPTIMIZE"):
        sys.exit("run without -O")
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    with open(os.path.join(sys.argv[1], "fixtures.json"), encoding="utf-8") as f:
        names = tables(json.load(f), sys.argv[2])
    print(f"{len(names)} CSV files")
