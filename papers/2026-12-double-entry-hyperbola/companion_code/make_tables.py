"""Writes the tables and the data behind every figure as CSV files.

    python3 make_tables.py <folder with fixtures.json> <folder for the CSV files>

Every column says in its heading where its numbers come from: [Calculated], [Model input], [Estimated] or [Assumed]. Where that changes
from row to row, a second column says it. A complex number takes two columns, its real and its imaginary part. A number that is a
fraction is written as a fraction. Standard library only.
"""
from __future__ import annotations

import csv
import json
import os
import sys


def text(x):
    return f"{x:.15g}" if isinstance(x, float) else str(x)


def parts(leaf):
    """[(ending of the heading, cell)] of one number, formula or list"""
    if "text" in leaf:
        return [("", leaf["text"])]
    if "list" in leaf:
        return [("", "; ".join(str(x) for x in leaf.get("list_exact", leaf["list"])))]
    v = leaf.get("exact", leaf["value"])
    return [(".re", text(v[0])), (".im", text(v[1]))] if isinstance(v, list) else [("", text(v))]


def is_leaf(x):
    return isinstance(x, dict) and "tag" in x and ("value" in x or "text" in x or "list" in x)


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
        """a table of the file of numbers as it stands"""
        first = table["rows"][0]
        head = [h for c, x in zip(table["columns"], first) for h in ([f"{c}.re", f"{c}.im"] if isinstance(x, list) else [c])]
        self.write(name, [f"{h} {table['tag']}" for h in head], [[text(y) for x in r for y in (x if isinstance(x, list) else [x])] for r in table["rows"]])

    def cases(self, name, group, first="name"):
        """one row for each member of the group, one column for each number in it"""
        members = [(k, d) for k, d in group.items() if isinstance(d, dict) and any(is_leaf(x) for x in d.values())]
        fields = list(dict.fromkeys(k for _, d in members for k, x in d.items() if is_leaf(x)))
        head, columns = [first], [[k for k, _ in members]]
        for field in fields:
            leaves = [d.get(field) for _, d in members]
            tags = {x["tag"] for x in leaves if x}
            endings = max((parts(x) for x in leaves if x), key=len)
            for i, (ending, _) in enumerate(endings):
                head.append(f"{field}{ending}" + (f" {tags.copy().pop()}" if len(tags) == 1 else ""))
                columns.append([(parts(x)[i][1] if i < len(parts(x)) else "0") if x else "" for x in leaves])
            if len(tags) > 1:
                head.append(f"{field}: from")
                columns.append([x["tag"] if x else "" for x in leaves])
        self.write(name, head, list(zip(*columns)))


def tables(F, folder):
    T = Tables(folder)
    T.cases("surface_points", F["surface"]["points"], "ratio")
    T.array("surface_decimal_stops", F["surface"]["decimal_stops"])
    T.array("surface_next_to_one", F["surface"]["next_to_one"])
    T.array("surface_grid", F["surface"]["grid"])
    T.array("ratios_200", F["curves"]["ratios"])
    con = F["contours"]
    T.cases("kinds", con["kinds"], "kind")
    for k in ("turns", "boosts", "trades", "middles"):
        T.cases(k, con[k])
    T.array("cost_line", F["curves"]["cost_line"])
    T.array("turns_by_angle", F["curves"]["angle"])
    T.array("boosts_by_rapidity", F["curves"]["rapidity"])
    T.array("circles_of_z", F["curves"]["ellipses"])
    T.cases("change_of_side", F["swap"]["examples"], "ratio")

    win = F["winding"]
    T.cases("walks", {k: d for k, d in win.items() if isinstance(d, dict) and "end_W" in d}, "walk")
    T.array("walk_round_both_ends", win["both_ends"]["steps"])
    T.array("walk_round_one_end", win["one_end"]["steps"])
    T.array("two_walks_with_one_cost", win["two_walks"]["steps"])
    T.cases("three_boosts", F["triangle"]["cases"], "legs")

    two = F["two_exchanges"]
    T.cases("two_exchanges", two["examples"], "ratios")
    T.cases("two_exchanges_by_loop", {f"{k}, {n}": d for k, g in two["examples"].items() for n, d in g["loops"].items()}, "ratios and loop")
    T.cases("two_turns", two["two_turns"]["loops"], "loop")
    T.cases("boost_then_turn", two["boost_then_turn"]["loops"], "loop")
    T.array("cost_against_loop", F["curves"]["loops"])
    T.cases("there_and_back", F["breaks"]["at"], "ratio")
    T.array("three_breaks", F["breaks"]["lamps"])

    four = F["four_point"]
    T.cases("four_particles_18_points", four["points"], "point")
    T.cases("four_particles_exact", four["exact_points"], "point")
    T.cases("four_particles_at_angle", four["at_angle"], "angle")
    T.cases("four_particles_channels", four["channels"], "kind")
    T.array("four_particles_by_angle", F["curves"]["four_point"])

    field = F["schwarzschild"]
    T.cases("field_places", field["places"], "place")
    T.array("field_outside", F["curves"]["field"])
    T.array("field_inside", F["curves"]["inside"])
    T.array("field_equations", field["empty_space"]["places"])
    T.cases("field_equations_other_laws", {"at z = 8": field["empty_space"]["other_laws_at_z_8"]}, "place")

    sun = F["solar_tests"]
    T.cases("sun", dict(sun["laws"], measured={k: sun["measured"][m] for k, m in (("redshift_m_per_s", "redshift_m_per_s"), ("bending_arcsec", "bending_arcsec"), ("echo_us", "echo_us"), ("mercury_arcsec", "mercury_arcsec"))}), "law")
    named = [("input: " + k, d) for k, d in sun["inputs"].items()] + [("measured: " + k, d) for k, d in sun["measured"].items() if is_leaf(d)]
    T.write("sun_inputs_and_measurements", ["what", "value", "source or note", "from"], [[k, text(d["value"]), d.get("source", d.get("note", "")), d["tag"]] for k, d in named])

    T.cases("motion", F["mass_shell"]["cases"], "ratio")
    T.array("motion_by_price", F["curves"]["motion"])
    dis = F["dissipation"]
    T.cases("histories", dis["examples"], "pair")
    T.cases("near_equilibrium", dis["approach"], "distance")
    T.cases("the_two_is_sharp", dis["the_two_is_sharp"], "share")
    T.cases("logarithm_between_the_sides", dis["logarithm"]["cases"], "ratio")
    T.array("mismatch", F["curves"]["mismatch"])

    T.write("identities", ["name", "identity, for every value of the letters", "from"], [[k, d["text"], d["tag"]] for k, d in F["identities"].items() if is_leaf(d)])
    T.write("checks", ["name", "result", "how it was tried", "cases [Calculated]", "limit on the miss", "from"],
            [[k, d["what"], d["how"], text(d["cases"]["value"]), text(d["limit"].get("text", d["limit"].get("value"))) + (f" ({d['limit']['note']})" if "text" in d["limit"] and "note" in d["limit"] else ""), d["limit"]["tag"]] for k, d in F["checks"].items() if isinstance(d, dict)])
    return T.names


if __name__ == "__main__":
    if not __debug__:
        sys.exit("run without -O")
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    with open(os.path.join(sys.argv[1], "fixtures.json"), encoding="utf-8") as f:
        names = tables(json.load(f), sys.argv[2])
    print(f"{len(names)} CSV files")
