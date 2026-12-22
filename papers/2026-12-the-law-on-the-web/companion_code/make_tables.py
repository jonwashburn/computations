"""Writes the tables and the data behind every figure as CSV files.

    python3 make_tables.py <folder with fixtures.json> <folder for the CSV files>

Every row ends with a tag that says where its numbers come from: [Calculated], [Model input], [Estimated], [Assumed].
Standard library only.
"""
from __future__ import annotations

import csv
import json
import math
import os
import sys
from fractions import Fraction

import web_check as wc
import weblaw_engine as wl
from build_fixtures import ASSUMED, CALC, INPUT, REAL_WEBS, SEED, lepton


def write(folder, name, head, rows):
    """decimals with 15 digits; a cell that needs every digit comes in as text"""
    with open(os.path.join(folder, name), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        for r in rows:
            w.writerow([f"{x:.15g}" if isinstance(x, float) else x for x in r])
    return name


def value(leaf):
    return leaf.get("exact", leaf["value"]) if not isinstance(leaf.get("exact"), list) else leaf["value"]


def tables(F, folder):
    os.makedirs(folder, exist_ok=True)
    out = []
    add = lambda *a: out.append(write(folder, *a))
    ex, asy, br = F["exchange"], F["asymmetry"], F["break_it"]

    add("kinds.csv", ["kind", "sides of the two accounts", "cost J", "price", "J at 60 degrees", "J at 90 degrees", "J at 120 degrees", "tag"],
        [[k, d["signs"], d["cost"]["text"], d["price"]["text"]] + [value(ex["at_angle"][f"{k}_{a}"]["J"]) for a in (60, 90, 120)] + [CALC] for k, d in ex["kinds"].items()])
    c = ex["curve"]
    add("cost_and_chance_by_angle.csv", ["angle in degrees", "J turn", "J boost", "J trade", "chance turn", "chance boost", "chance trade", "tag"],
        [[d, a, b, t, wl.chance(a), wl.chance(b), wl.chance(t), CALC] for d, a, b, t in zip(c["theta_deg"], c["turn"], c["boost"], c["trade"])])
    add("boosts_by_cost.csv", ["cost J = price", "angle in degrees", "rapidity r", "speed (light = 1)", "light rises by", "chance over (g1 g2)^2", "tag"],
        [[value(d["J"]), d["theta_deg"]["value"], d["rapidity"]["value"], d["speed"]["value"], d["light_ratio"]["value"], value(d["chance_over_g"]), CALC] for d in ex["boost_costs"].values()])
    add("one_share_in_n.csv", ["n", "clock: stays", "clock: crosses", "clock: price", "books: stays", "books: crosses", "books: price = J", "speed", "light rises by", "chance over (g1 g2)^2", "tag"],
        [[d["n"]] + [value(d[k]) for k in ("clock_stays", "clock_crosses", "clock_price", "books_stays", "books_crosses", "J")] + [d["speed"]["value"], d["light_ratio"]["value"], value(d["chance_over_g"]), CALC]
         for d in ex["one_share_in"].values()])
    add("twice_the_cost.csv", ["cost", "twice the cost", "kind", "as often as", "tag"], [[r["J_exact"], r["J_twice_exact"], r["kind"], int(r["ratio"]), CALC] for r in ex["twice_the_cost"]["rows"]])

    add("electrons_right_angle.csv", ["rule", "rate, equal hands", "rate, opposite hands", "asymmetry", "tag"],
        [[words, value(asy[f"{r}_90_rates"]["equal_hands"]), value(asy[f"{r}_90_rates"]["opposite_hands"]), value(asy[f"{r}_90"]), CALC]
         for r, words in (("law", "the law"), ("no_front", "factor in front left out"), ("plus", "plus sign between the readings"), ("apart", "chances added"))])
    c = asy["curve"]
    add("electrons_by_angle.csv", ["angle in degrees", "law", "factor in front left out", "plus sign", "chances added", "tag"],
        [[*r, CALC] for r in zip(c["theta_deg"], c["law"], c["no_front"], c["plus"], c["apart"])])
    lab = asy["laboratory"]
    r = lab["cost_ratio"]
    add("two_instruments.csv", ["what", "value", "uncertainty", "source", "tag"],
        [["polarization by electrons on electrons, percent", lab["by_electrons"]["value"], lab["by_electrons_error"]["value"], lab["by_electrons"]["source"], INPUT],
         ["polarization by light on electrons, percent", lab["by_light"]["value"], lab["by_light_error"]["value"], lab["by_light"]["source"], INPUT],
         ["size of the asymmetry at 90 degrees that follows", lab["size"]["value"], lab["size_error"]["value"], "7/9 x ratio of the two", CALC],
         ["chance at cost 1 over chance at cost 2 that follows", r["two_instruments"]["value"], r["two_instruments_error"]["value"], "(1 + x) / (2 (1 - x))", CALC],
         ["the same ratio by the law", value(r["law"]), "", "", CALC], ["the same ratio with the factor in front left out", value(r["front_left_out"]), "", "", CALC],
         ["the same ratio with 1 + J/3 behind the factor in front", value(F["rivals"]["cost_factor"]["laboratory_ratio"]), "", "", CALC]])

    add("small_loop.csv", ["book of account 1", "book of account 2", "weight", "in one order", "tag"],
        [[h["book_1"], h["book_2"], value(h["weight"]), "yes" if h["in_order"] else "no", CALC] for h in F["small_loop"]["rows"]]
        + [["sum", "", value(F["small_loop"]["sum"]), "", CALC], ["diagrams with Dirac matrices, over 4", "", str(Fraction(value(F["small_loop"]["dirac"])) / 4), "", CALC],
           ["wrong rule: sum if every middle weighed 1/|det P|", "", value(F["small_loop"]["sum_with_sizes"]), "", CALC]])
    lit = F["lit_loop"]
    add("loop_with_light_144.csv", ["history", "book of account 1", "book of account 2", "class", "weight", "tag"],
        [[h["history"], lit["books_1"][h["row"]], lit["books_2"][h["column"]], h["class"], h["exact"], CALC] for h in lit["list"]])
    add("loop_with_light_sums.csv", ["class", "histories", "sum of weights", "tag"],
        [["zero", value(lit["zero"]), "0", CALC], ["in order", value(lit["in_order"]), value(lit["sum_in_order"]), CALC], ["crossed", value(lit["crossed"]), value(lit["sum_crossed"]), CALC],
         ["all", value(lit["histories"]), value(lit["sum"]), CALC], ["diagrams with Dirac matrices, over 4", value(lit["diagrams"]), str(Fraction(value(lit["dirac"])) / 4), CALC]])

    three = br["add_all_histories"]
    add("three_meetings_curve.csv", ["t", "x", "y", "w", "weight per t", "tag"], [[r["t"], r["x"], r["y"], r["w"], r["weight_per_t"] or "pole", CALC] for r in three["curve"]["rows"]])
    add("three_meetings_histories.csv", ["postings", "t", "weight", "size of the weight", "residue at t", "added by the law", "tag"],
        [["{" + ", ".join(h["uses"]) + "}", h["t"], value(h["weight"]), value(h["size"]), value(three["residues"][k]), "yes" if h["in_the_law"] else "no", CALC] for k, h in three["histories"].items()])
    add("three_meetings_orders.csv", ["order", "the law's two histories", "the other two", "tag"],
        [["".join(map(str, r["order"])), r["law_exact"], r["other_rule_exact"], CALC] for r in three["six_orders"]["rows"]]
        + [["all six", value(three["total"]), str(Fraction(value(three["total_with_all_four"])) - Fraction(value(three["total"]))), CALC], ["diagrams with Dirac matrices, over 8", str(Fraction(value(three["dirac"])) / 8), "", CALC]])
    un = br["read_unseen"]
    add("readings.csv", ["exchange", "account 1 read", "account 2 read", "weight with F = 1", "weight with F = 1 + x/2", "tag"],
        [[e["kind"], r["account_1_read"], r["account_2_read"], " + i ".join(e["weight"]), " + i ".join(r["weight_exact"]), CALC] for e in un["entries"] for r in e["readings"]])
    add("private_unit.csv", ["unit", "size of the unit", "chance with the law", "chance with the factor in front left out", "tag"],
        [[" + i ".join(r["unit_exact"]) if isinstance(r["unit_exact"], list) else r["unit_exact"], r["size"], r["law"], r["front_left_out_exact"], CALC] for r in br["front_factor"]["private_unit"]["rows"]])

    add("light.csv", ["charges", "quanta left standing", "events", "histories in each", "terms of the short formula", "limit on the miss", "tag"],
        [[k.split("_")[1], k.split("_")[3], value(d["events"]), value(d["histories_each"]), value(d["terms_each"]), d["bound"]["value"], CALC] for k, d in F["light"]["cases"].items()])
    w = F["webs"]
    e, q = w["exact"], w["real"]
    batch = wc.real_batch(SEED, REAL_WEBS)
    some, none = [r for r in batch if r["miss"] is not None], [r for r in batch if r["miss"] is None]
    part = lambda rows: [len(rows), sum(r["histories"] for r in rows), sum(r["loops"] > 0 for r in rows), sum(r["loops"] > 0 and r["quanta"] > 0 for r in rows), sum(r["complex_total"] for r in rows)]
    add("random_webs.csv", ["batch", "webs", "histories", "with a loop", "with loop and light", "with a complex total inside", "agreement", "tag"],
        [["exact complex fractions", value(e["webs"]), value(e["histories"]), value(e["with_loop"]), value(e["with_loop_and_light"]), "", f"{value(e['equal'])} equal as fractions", CALC],
         ["real momenta on record, diagrams add to more than " + f"{q['size_limit']['value']:g}", *part(some), f"relative difference below {q['bound']['value']:g}", CALC],
         ["real momenta on record, diagrams add to zero", *part(none), f"sum over histories exactly 0 in {value(q['without_size_law_zero'])}, size of the difference below {q['zero_bound']['value']:g}", CALC]])
    add("limits.csv", ["what is limited", "limit", "tag"],
        [["one exchange: relative difference", ex["against_dirac"]["turn"]["bound"]["value"], INPUT], ["two polarized electrons: relative difference", asy["against_dirac"]["bound"]["value"], INPUT],
         ["light of one hand: relative difference", F["light"]["bound"]["value"], INPUT], ["random web, diagrams do not add to zero: relative difference", q["bound"]["value"], INPUT],
         ["random web counts as zero when its diagrams add to at most", q["size_limit"]["value"], INPUT], ["random web, diagrams add to zero: size of the difference", q["zero_bound"]["value"], INPUT],
         ["a wrong rule counts as agreeing on a web under the relative difference", w["wrong_rules"]["agree_limit"]["value"], INPUT]])
    add("wrong_rules.csv", ["rule", "agrees with the diagrams on", "of", "tag"], [[d["rule"], value(d["agrees_on"]), value(d["of"]), CALC] for k, d in w["wrong_rules"].items() if "rule" in d])
    # every web, with every digit, so that each difference can be worked out again from this file
    yes = lambda x: "yes" if x else "no"
    both = lambda z: [repr(complex(z).real), repr(complex(z).imag)]
    add("random_webs_each.csv", ["web", "accounts", "exchanges", "loops", "quanta", "debt", "pair made or used up", "complex total inside", "histories", "histories with a weight", "sum of the diagrams, real part",
                                 "sum of the diagrams, imaginary part", "sum over histories, real part", "sum over histories, imaginary part", "size of the difference", "relative difference",
                                 "largest single diagram, where they add to zero", "tag"],
        [[i, r["accounts"], r["exchanges"], r["loops"], r["quanta"], yes(r["debt"]), yes(r["trade"]), yes(r["complex_total"]), r["histories"], r["alive"], *both(r["book"]), *both(r["law"]), repr(r["gap"]),
          *(("", repr(wc.largest_diagram(r["web"]))) if r["miss"] is None else (repr(r["miss"]), "")), CALC] for i, r in enumerate(batch)])

    add("count_2_and_4.csv", ["energy", "s", "J", "chance, count 2", "chance, count 4", "tag"], [[r["energy"], r["s"], r["J"], r["count_2"], r["count_4"], CALC] for r in F["count"]["rows"]["rows"]])
    g = F["strength"]
    add("strength.csv", ["what", "value", "source", "tag"],
        [["1/alpha", g["alpha_inverse"]["value"], g["alpha_inverse"]["source"], INPUT], ["g for charge one", g["g_unit_charge"]["value"], "sqrt(2) e / (2 pi)^2", CALC], ["g^2", g["g_squared"]["value"], "alpha / (2 pi^3)", CALC],
         ["fraction by which g^2 grows per account and unit of ln Q^2", F["running"]["coefficient_per_account"]["value"], "alpha / (6 pi)", CALC], ["fraction by which g^2 grows per electron and unit of ln Q^2", F["running"]["coefficient_electron"]["value"], "alpha / (3 pi)", CALC]])
    add("closed_book_share.csv", ["U = 2E/Q", "share per squared strength", "tag"], [[x / 20, wl.closed_book_share(x / 20), CALC] for x in range(1, 201) if x != 20])
    run = F["running"]
    lo, hi, a = run["measured"]["Q2_low"]["value"], run["measured"]["Q2_high"]["value"], g["alpha"]["value"]
    masses = [d["value"] for d in run["lepton_masses_GeV"].values()]
    add("growth.csv", ["Q^2 in GeV^2", "growth of g^2 since 1.81 GeV^2, one electron without mass", "growth of g^2, three leptons with their masses", "tag"],
        [[q2, run["coefficient_electron"]["value"] * math.log(q2 / lo), sum(lepton(a, m, q2) - lepton(a, m, lo) for m in masses), CALC] for q2 in [lo + (hi - lo) * i / 40 for i in range(41)]])
    m = run["measured"]
    add("growth_measured.csv", ["what", "value", "uncertainty", "source", "tag"],
        [["change of g^2, and so of alpha, between 1.81 and 6.07 GeV^2, as a fraction, measured", m["change"]["value"], m["change_error"]["value"], m["change"]["source"], INPUT],
         ["the same, standard value", m["standard_model"]["value"], m["standard_model_error"]["value"], m["standard_model"]["source"], INPUT],
         ["three leptons with their masses, textbook formula", run["leptons_with_mass"]["value"], "", "", CALC], ["strongly interacting matter: standard value less leptons", m["strongly_interacting"]["value"], "", "", CALC]])
    rest = run["left_over"]
    add("second_order_constants.csv", ["what is left over beside the logarithm, energies cut alike in all directions", "per squared strength", "for charge one", "tag"],
        [["beside a turn or a boost", rest["turn_or_boost"]["value"], "", CALC], ["beside a trade", rest["trade"]["value"], "", CALC],
         ["gap between the two, one account", rest["trade"]["value"] - rest["turn_or_boost"]["value"], rest["gap_per_account"]["value"], CALC], ["gap between the two, one electron", "", rest["gap_per_electron"]["value"], CALC]])
    add("second_order_inputs.csv", ["what is put in for the growth of g^2", "tag"], [[x, ASSUMED] for x in run["assumed"]["list"]])
    add("pair_rate.csv", ["energy in GeV", "cross section in picobarn", "tag"], [[F["pair_rate"]["energy_GeV"]["value"], F["pair_rate"]["cross_section_pb"]["value"], CALC]])
    return out


if __name__ == "__main__":
    if not __debug__:
        sys.exit("run without -O")
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    with open(os.path.join(sys.argv[1], "fixtures.json"), encoding="utf-8") as f:
        names = tables(json.load(f), sys.argv[2])
    print(f"{len(names)} CSV files")
