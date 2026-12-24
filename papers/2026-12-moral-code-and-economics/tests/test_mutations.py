#!/usr/bin/env python3
"""
Adversarial Mutation, Boundary, and Checker-Corruption Tests
============================================================
1. Verifies exact SL(2, C) holonomy, FreeYes mutations, moral-code boundaries
   (including unauthorized vs authorized seize_below_floor), 14-law audit witnesses,
   economics conservation invariants, and blind-bank unique-ID enforcement.
2. Verifies that check_paper.py REJECTS all 54 deliberate manuscript corruptions
   and 9 JSON structural corruptions (63 adversarial checks total: reversed tuples,
   score drifts, NOT MATCH, commented/duplicated/unformatted rows, nested TeX spacing,
   cross-array expected-truth drift, stale exact_match flags, etc.).
"""
from fractions import Fraction
import json
import math
from pathlib import Path
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import engine
import blind_eval
import check_paper


def test_jcost_and_sl2_invariants():
    r0 = engine.phi_sq()
    assert abs(engine.j_cost(r0) - 0.5) < 1e-12
    assert abs(engine.signed_resp(r0) - math.sqrt(5.0) / 2.0) < 1e-12
    assert abs(engine.j_cost(1.0)) < 1e-15
    assert abs(engine.j_cost(2.0) - 0.25) < 1e-15
    assert abs(engine.j_cost(0.5) - engine.j_cost(2.0)) < 1e-15
    assert engine.j_cost(10.0) > engine.log_ratio_cost(10.0)

    B = engine.boost(r0)
    U = engine.withdraw_turn(math.pi / 2.0)
    M = engine.mat2_mul(U, B)
    assert abs(engine.sl2_price(M) - 0.5) < 1e-12
    assert abs(engine.sl2_bond_skew(M) - math.sqrt(5.0) / 2.0) < 1e-12

    # Right-multiplying U*B by B^{-1} yields unitary U (not identity I) with price = 0 and skew = 0
    Binv = engine.boost(1.0 / r0)
    M_closed = engine.mat2_mul(M, Binv)
    assert abs(engine.sl2_price(M_closed)) < 1e-12
    assert abs(engine.sl2_bond_skew(M_closed)) < 1e-12

    u, v = 4.0, 1.0
    gm = math.sqrt(u * v)
    assert 2.0 * engine.j_cost(gm) < engine.j_cost(u) + engine.j_cost(v)


def test_free_yes_adversarial_mutations():
    base = engine.ConsentAct(
        writer="Mara", owner="Mara", owner_can_speak=True,
        owner_viable_refusal=True, coerced_by_threat=False,
        shown_term="meal", shown_amt=1.0, actual_term="meal", actual_amt=1.0,
    )
    assert engine.free_yes(base) is True
    assert engine.free_yes(engine.ConsentAct(**{**base.__dict__, "writer": "Eli"})) is False
    assert engine.free_yes(engine.ConsentAct(**{**base.__dict__, "owner_can_speak": False})) is False
    assert engine.free_yes(engine.ConsentAct(**{**base.__dict__, "owner_viable_refusal": False})) is False
    assert engine.free_yes(engine.ConsentAct(**{**base.__dict__, "coerced_by_threat": True})) is False
    assert engine.free_yes(engine.ConsentAct(**{**base.__dict__, "shown_amt": 10.0, "actual_amt": 100.0})) is False
    assert engine.free_yes(engine.ConsentAct(**{**base.__dict__, "shown_term": "gift", "actual_term": "loan"})) is False


def test_moral_code_core_and_wcp_separation():
    res_w = engine.eval_moral_act("idle", actor="Eli", target="Mara", live_promise_to_target=True)
    assert res_w["may"] is False and res_w["wronged_parties"] == ["Mara"]
    res_r = engine.eval_moral_act("idle", actor="Eli", target="Mara", live_promise_to_target=False)
    assert res_r["may"] is True and res_r["wronged_parties"] == []
    res_core = engine.eval_moral_act("omit_rescue", target="Stranger", target_facing_cessation=True,
                                     safe_for_actor=True, include_wcp=False)
    res_full = engine.eval_moral_act("omit_rescue", target="Stranger", target_facing_cessation=True,
                                     safe_for_actor=True, include_wcp=True)
    assert res_core["may"] is True
    assert res_full["may"] is False and res_full["wronged_parties"] == ["Stranger"]
    assert engine.eval_moral_act("defend", target="Attacker", active_attack=True, necessary=True, proportionate=True)["may"] is True
    assert engine.eval_moral_act("defend", target="Attacker", active_attack=False, necessary=True, proportionate=True)["may"] is False
    # Non-canceling damage: cap_loss=1, res_loss=-1 MUST still be forbidden and wrong victim!
    mutil = engine.eval_moral_act("damage", target="Victim", cap_loss=1.0, res_loss=-1.0, consent=None)
    assert mutil["may"] is False and mutil["wronged_parties"] == ["Victim"]
    # Exact amount and term deception checks (zero tolerance!)
    tiny_lie = engine.ConsentAct("Mara", "Mara", True, True, False, "meal", 1.0, "meal", 1.0 + 1e-13)
    assert engine.free_yes(tiny_lie) is False
    assert engine.eval_moral_act("deceive", target="Mara", shown_amt=1.0, actual_amt=1.0 + 1e-13)["may"] is False
    assert engine.eval_moral_act("deceive", target="Mara", shown_term="gift", actual_term="loan", shown_amt=1.0, actual_amt=1.0)["may"] is False
    # Unconsented damage opens positive repair balance; consented or zero damage does not
    assert engine.unconsented_damage_to_repair(0.0, 75.0, consented=False) == 75.0
    assert engine.unconsented_damage_to_repair(1.0, -1.0, consented=False) == 1.0
    assert engine.unconsented_damage_to_repair(0.0, 75.0, consented=True) == 0.0
    # Survival-floor, zero-debt, and enforcement-authority checks
    # 1. Without authorized_enforcement=True, even above-floor seizure within owed debt is forbidden (matches UBP(a) take)!
    unauth = engine.eval_moral_act("seize_below_floor", target="Debtor", amt=50.0, reserve=200.0, survival_floor=150.0, repair_balance_owed=500.0, authorized_enforcement=False)
    assert unauth["may"] is False and unauth["wronged_parties"] == ["Debtor"]
    # 2. Even WITH authorized_enforcement=True, below-floor or zero-debt/over-debt seizure is forbidden!
    assert engine.eval_moral_act("seize_below_floor", target="Debtor", amt=4.0, reserve=5.0, survival_floor=3.0, repair_balance_owed=4.0, authorized_enforcement=True)["may"] is False
    assert engine.eval_moral_act("seize_below_floor", target="Victim", amt=50.0, reserve=100.0, survival_floor=10.0, repair_balance_owed=0.0, authorized_enforcement=True)["may"] is False
    # 3. Authorized enforcement above the survival floor within owed debt is permitted.
    assert engine.eval_moral_act("seize_below_floor", target="Debtor", amt=2.0, reserve=5.0, survival_floor=3.0, repair_balance_owed=4.0, authorized_enforcement=True)["may"] is True
    # 4. Forged voluntary sharing & unconsented / bystander-harming trade MUST be rejected!
    forged_share = engine.ConsentAct("A", "B", True, True, False, "share", 1.0, "share", 1.0)
    assert engine.free_yes(forged_share) is False
    r_forged = engine.eval_moral_act("love_share", target="B", term="share", amt=1.0, consent=forged_share)
    assert r_forged["may"] is False and r_forged["wronged_parties"] == ["B"]
    assert engine.eval_moral_act("love_share", target="B", term="share", amt=1.0, consent=None)["may"] is False
    valid_trade = engine.ConsentAct("B", "B", True, True, False, "trade", 1.0, "trade", 1.0)
    assert engine.eval_moral_act("trade", target="B", term="trade", amt=1.0, consent=valid_trade)["may"] is True
    r_ext = engine.eval_moral_act("trade", target="B", term="trade", amt=1.0, consent=valid_trade, bystander="C", bystander_harm=1.0)
    assert r_ext["may"] is False and r_ext["wronged_parties"] == ["C"]


def test_14_laws_and_economics_invariants():
    assert engine.fifo_settle([2, 2], 1) == [1, 2]
    assert engine.lifo_settle([2, 2], 1) == [2, 1]
    assert sum(engine.fifo_settle([2, 2], 1)) == sum(engine.lifo_settle([2, 2], 1)) == 3
    assert engine.v4_published_standing(5, 0, 0) == (0, 0)
    shares = engine.commons_proportional_shares(
        [Fraction(8), Fraction(4), Fraction(2)], recharge=Fraction(10), damage=Fraction(420)
    )
    assert shares == [Fraction(240), Fraction(120), Fraction(60)]
    assert sum(shares) == Fraction(420)
    shares_zero = engine.commons_proportional_shares(
        [Fraction(8), Fraction(0), Fraction(2)], recharge=Fraction(5), damage=Fraction(100)
    )
    assert shares_zero[1] == Fraction(0) and shares_zero[0] == Fraction(80) and shares_zero[2] == Fraction(20)
    econ = engine.EconomyState(
        owners={"u1": "A", "u2": "B", "u3": "C"},
        reserves={"A": Fraction(5), "B": Fraction(5), "C": Fraction(5)},
        claims={"A": Fraction(10), "B": Fraction(0), "C": Fraction(0)},
    )
    assert sum(econ.member_unit_counts(["A", "B", "C"]).values()) == econ.total_units() == 3
    econ.transfer_unit("u1", "B")
    assert sum(econ.member_unit_counts(["A", "B", "C"]).values()) == 3
    assert econ.assign_money_claim("A", "B", Fraction(10)) is True
    assert econ.assign_money_claim("A", "C", Fraction(1)) is False
    # Self-transfer and fractional solvent transfer conserve exact total claims
    assert econ.assign_money_claim("B", "B", Fraction(3, 2)) is True
    assert econ.claims["B"] == Fraction(10)
    assert econ.assign_money_claim("B", "C", Fraction(5, 2)) is True
    assert sum(econ.claims.values()) == Fraction(10)
    # Positive damage with zero extraction must raise ValueError (undefined proportional conservation)
    raised_zero_ext = False
    try:
        engine.commons_proportional_shares([Fraction(0), Fraction(0)], recharge=Fraction(0), damage=Fraction(10))
    except ValueError:
        raised_zero_ext = True
    assert raised_zero_ext, "commons_proportional_shares must reject positive damage with zero total extraction"


def test_blind_bank_rejects_duplicate_ids():
    """Replacing BT09 with a duplicate BT01 MUST raise ValueError in evaluate_bank."""
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "dup_bank.json"
        fake_cases = [
            {"id": f"BT{i:02d}", "domain": "d", "question_type": "owes", "expected_verdict": "yes", "directed_victim_or_creditor": "B"}
            for i in range(1, 31)
        ]
        fake_cases[8] = dict(fake_cases[0])  # replace BT09 with duplicate BT01
        p.write_text(json.dumps(fake_cases))
        raised = False
        try:
            blind_eval.evaluate_bank(p)
        except ValueError:
            raised = True
        assert raised, "evaluate_bank FAILED to reject duplicate BT01 replacing BT09"


def test_checker_rejects_corrupted_manuscripts():
    """Adversarial test: check_paper.py MUST reject all 54 manuscript + 9 JSON corruptions (63 total)."""
    sample_res = {
        "holonomy": {"j_phi_sq": 0.5, "d_phi_sq": math.sqrt(5.0) / 2.0},
        "j_convexity": {"j_at_10": 4.05, "geometric_mean_2_2": 0.5, "unequal_pair_4_1": 1.125},
        "laws_audit": {
            "fifo_witness": [1, 2], "lifo_witness": [2, 1], "v4_agreed_falsehood_output": [0, 0],
            "v14_ex_ante_expected_harm": {"prob": 0.25, "harm": 4.0, "expected": 1.0},
        },
        "commons_aquifer": {
            "allocation_base_gross_withdrawals": [8, 4, 2],
            "allocation_base_total_T": 14, "recharge": 10, "physical_net_overdraw": 4, "damage": 420,
            "shares": [240, 120, 60], "chronological_shares": [0, 210, 210],
            "shapley_counterexample": {
                "extractions": [6, 1],
                "shapley": ["3/2", "1/2"], "proportional": ["12/7", "2/7"],
                "split_shapley": ["5/6", "5/6", "1/3"], "split_combined": "5/3",
            },
        },
        "blind_test": {
            "total": 4, "exact_match": 3, "misses": 1, "missed_ids": ["BT14"],
            "ubp_only_exact": 2, "ubp_only_misses": 2,
            "ubp_only_missed_ids": ["BT14", "BT17"],
            "cases_full": [
                {"id": "BT14", "expected_verdict": "no", "expected_party": "A", "predicted_verdict": "yes", "predicted_party": "A", "exact_match": False},
                {"id": "BT17", "expected_verdict": "yes", "expected_party": "B", "predicted_verdict": "yes", "predicted_party": "B", "exact_match": True},
                {"id": "BT23", "expected_verdict": "yes", "expected_party": "B", "predicted_verdict": "yes", "predicted_party": "B", "exact_match": True},
                {"id": "BT30", "expected_verdict": "A=3/4,B=1/4,C=0", "expected_party": "none", "predicted_verdict": "A=3/4,B=1/4,C=0", "predicted_party": "none", "exact_match": True},
            ],
            "cases_ubp_only": [
                {"id": "BT14", "expected_verdict": "no", "expected_party": "A", "predicted_verdict": "yes", "predicted_party": "A", "exact_match": False},
                {"id": "BT17", "expected_verdict": "yes", "expected_party": "B", "predicted_verdict": "no", "predicted_party": "none", "exact_match": False},
                {"id": "BT23", "expected_verdict": "yes", "expected_party": "B", "predicted_verdict": "yes", "predicted_party": "B", "exact_match": True},
                {"id": "BT30", "expected_verdict": "A=3/4,B=1/4,C=0", "expected_party": "none", "predicted_verdict": "A=3/4,B=1/4,C=0", "predicted_party": "none", "exact_match": True},
            ],
        },
    }
    good_core = (
        "Abstract: 1 hard miss (3 verdict-and-party matches out of 4); 2 misses (2 out of 4).\n"
        r"$\Delta J = J(\varphi^2) = 0.5$, $\Delta D = \frac{\sqrt{5}}{2} \approx 1.1180$." "\n"
        r"Leaves $\Delta J = 0.5$ and $\Delta D \approx 1.1180$ invariant; on $W$ ($\Delta J = 0.5$); Rival: $\Delta J(W) = 0.5$." "\n"
        "Results: 1 hard miss, 3 verdict-and-party matches out of 4; 2 misses (2 out of 4).\n"
        "Bullet 2: 2 misses (2 out of 4). Conclusion: $\\Delta J = 0.5$.\n"
    )
    good_supp = (
        r"$J(\varphi^2) = 0.5000$, $D(\varphi^2) = \frac{\sqrt{5}}{2} \approx 1.1180$." "\n"
        r"Proof: $J(\varphi^2) = 0.5000$, $D(\varphi^2) \approx 1.1180$, $\mathrm{bondSkew}\approx 1.1180$." "\n"
        r"withdrawals $(8, 4, 2)$ totaling $T = 14$ ($14 - 10 = 4$), $D = 420$, $T = 14$: $(240, 120, 60)$ summing to $420$; $(0, 210, 210)$; "
        r"at $e=(6,1)$, Shapley assigns $(3/2, 1/2)$ whereas proportional attribution assigns $(12/7, 2/7)$; $(5/6, 5/6, 1/3)$ with $5/6 + 5/6 = 5/3 \neq 3/2$." "\n"
        r"\textbf{V13$^*$} split $5/3 \neq 3/2$. FIFO $[1,2]$ vs LIFO $[2,1]$; $v_4(5,0,0)=(0,0)$; $J(10) = 4.0500 > |\ln 10|$; $2J(2) = 0.5000 < J(4) + J(1) = 1.1250$; $0.25 \times 4.0 = 1.0 > 0$." "\n"
        "1 hard miss (3 / 4); 2 misses (2 / 4).\n"
        "\\begin{longtable}{lllll}\n"
        "\\texttt{BT14} & Loan & \\texttt{no} (A) & \\texttt{yes} (A) & \\textbf{MISS} \\\\\n"
        "\\texttt{BT17} & Rescue & \\texttt{yes} (B) & \\texttt{yes} (B) & MATCH (MISS w/o \\textsc{WCP}) \\\\\n"
        "\\texttt{BT23} & Child & \\texttt{yes} (B) & \\texttt{yes} (B) & MATCH \\\\\n"
        "\\texttt{BT30} & Commons & \\texttt{A=3/4,B=1/4,C=0} (none) & \\texttt{A=3/4,B=1/4,C=0} (none) & MATCH \\\\\n"
        "\\end{longtable}\n"
    )
    good_econ = (
        r"Forward contract ($\Delta J = 0.5$). withdrawals $(8, 4, 2)$ totaling $T = 14$ ($14 - 10 = 4$), $D = 420$, $T = 14$: $(240, 120, 60)$ summing to $420$; $(0, 210, 210)$; "
        r"Shapley value, which yields $(3/2, 1/2)$ whereas proportional attribution yields $(12/7, 2/7)$ at withdrawals $(6,1)$; $(5/6, 5/6, 1/3)$ with split share $5/3 \neq 3/2$."
    )

    with tempfile.TemporaryDirectory() as td:
        p = Path(td)
        res_f = p / "res.json"
        res_f.write_text(json.dumps(sample_res))
        c_f, s_f, e_f = p / "core.tex", p / "supp.tex", p / "econ.tex"
        c_f.write_text(good_core); s_f.write_text(good_supp); e_f.write_text(good_econ)
        ok, errs = check_paper.run_check(res_f, {"core": c_f, "supplement": s_f, "economics": e_f}, allow_synthetic_subset=True)
        assert ok, f"Expected valid synthetic manuscripts to pass, got: {errs}"
        # Production mode (default allow_synthetic_subset=False) MUST reject a <30 case bank!
        ok_prod_sub, _ = check_paper.run_check(res_f, {"core": c_f, "supplement": s_f, "economics": e_f})
        assert not ok_prod_sub, "Production check_paper MUST reject a 4-case subset bank!"
        # Empty cases_ubp_only MUST be rejected!
        bad_res = json.loads(json.dumps(sample_res))
        bad_res["blind_test"]["cases_ubp_only"] = []
        bad_res_f = p / "bad_res.json"
        bad_res_f.write_text(json.dumps(bad_res))
        ok_empty_ubp, _ = check_paper.run_check(bad_res_f, {"core": c_f, "supplement": s_f, "economics": e_f}, allow_synthetic_subset=True)
        assert not ok_empty_ubp, "Checker FAILED to reject empty cases_ubp_only!"
        # Swapping BT17/BT23 outcomes in cases_ubp_only (keeping total=2 but contradicting ubp_only_missed_ids) MUST be rejected!
        swap_res = json.loads(json.dumps(sample_res))
        swap_res["blind_test"]["cases_ubp_only"][1]["exact_match"] = True
        swap_res["blind_test"]["cases_ubp_only"][2]["exact_match"] = False
        swap_res_f = p / "swap_res.json"
        swap_res_f.write_text(json.dumps(swap_res))
        ok_swap_ubp, _ = check_paper.run_check(swap_res_f, {"core": c_f, "supplement": s_f, "economics": e_f}, allow_synthetic_subset=True)
        assert not ok_swap_ubp, "Checker FAILED to reject swapped cases_ubp_only missed IDs!"
        # Missing missed_ids, missing ubp_only_missed_ids, duplicate ubp_only_missed_ids, and swapped+removed MUST ALL be rejected!
        for jname, mut in [
            ("missing_missed_ids", lambda d: d["blind_test"].pop("missed_ids")),
            ("missing_ubp_missed_ids", lambda d: d["blind_test"].pop("ubp_only_missed_ids")),
            ("dup_ubp_missed_ids", lambda d: d["blind_test"].__setitem__("ubp_only_missed_ids", ["BT14", "BT17", "BT17"])),
            ("swapped_with_removed_list", lambda d: (d["blind_test"]["cases_ubp_only"][1].__setitem__("exact_match", True), d["blind_test"]["cases_ubp_only"][2].__setitem__("exact_match", False), d["blind_test"].pop("ubp_only_missed_ids"))),
            ("stale_flag_swapped_verdicts", lambda d: (d["blind_test"]["cases_ubp_only"][1].__setitem__("predicted_verdict", "yes"), d["blind_test"]["cases_ubp_only"][1].__setitem__("predicted_party", "B"), d["blind_test"]["cases_ubp_only"][2].__setitem__("predicted_verdict", "no"), d["blind_test"]["cases_ubp_only"][2].__setitem__("predicted_party", "none"))),
            ("cross_array_expected_drift", lambda d: (d["blind_test"]["cases_ubp_only"][2].__setitem__("expected_verdict", "no"), d["blind_test"]["cases_ubp_only"][2].__setitem__("predicted_verdict", "no"))),
        ]:
            dmut = json.loads(json.dumps(sample_res))
            mut(dmut)
            mf = p / f"{jname}.json"
            mf.write_text(json.dumps(dmut))
            ok_m, _ = check_paper.run_check(mf, {"core": c_f, "supplement": s_f, "economics": e_f}, allow_synthetic_subset=True)
            assert not ok_m, f"Checker FAILED to reject JSON corruption: {jname}"

        corruptions = [
            ("reverse_aquifer", e_f, good_econ.replace("(240, 120, 60)", "(60, 120, 240)"), good_econ),
            ("corrupt_abstract_ubp", c_f, good_core.replace("2 out of 4", "1 out of 4", 1), good_core),
            ("corrupt_bullet2_ubp", c_f, good_core.replace("Bullet 2: 2 misses (2 out of 4)", "Bullet 2: 3 misses (1 out of 4)"), good_core),
            ("corrupt_body_full", c_f, good_core.replace("3 verdict-and-party matches", "1 verdict-and-party matches", 1), good_core),
            ("corrupt_neg_score", c_f, good_core.replace("3 verdict-and-party matches", "-3 verdict-and-party matches", 1), good_core),
            ("corrupt_neg_score_2sp", c_f, good_core.replace("3 verdict-and-party matches", "-  3 verdict-and-party matches", 1), good_core),
            ("corrupt_supp_neg_full", s_f, good_supp.replace("(3 / 4)", "(-3 / 4)"), good_supp),
            ("corrupt_supp_neg_ubp", s_f, good_supp.replace("(2 / 4)", "(-2 / 4)"), good_supp),
            ("corrupt_supp_quad_neg_full", s_f, good_supp.replace("(3 / 4)", r"(-\quad3 / 4)"), good_supp),
            ("corrupt_supp_quad_neg_ubp", s_f, good_supp.replace("(2 / 4)", r"(-\quad2 / 4)"), good_supp),
            ("corrupt_supp_hspace_nested_full", s_f, good_supp.replace("(3 / 4)", r"(-\hspace{\stretch{1}}3 / 4)"), good_supp),
            ("corrupt_supp_hspace_nested_ubp", s_f, good_supp.replace("(2 / 4)", r"(-\hspace{\stretch{1}}2 / 4)"), good_supp),
            ("corrupt_core_D_second", c_f, good_core.replace("1.1180", "9.9999", 1), good_core),
            ("flip_bt14", s_f, good_supp.replace(r"\texttt{yes} (A)", r"\texttt{no} (A)"), good_supp),
            ("flip_bt23", s_f, good_supp.replace(r"\texttt{yes} (B) & \texttt{yes} (B) & MATCH", r"\texttt{yes} (B) & \texttt{no} (B) & MATCH"), good_supp),
            ("strip_party_bt23", s_f, good_supp.replace(r"\texttt{yes} (B) & MATCH", r"\texttt{yes} & MATCH"), good_supp),
            ("not_match_bt23", s_f, good_supp.replace("& MATCH \\\\", "& NOT MATCH \\\\"), good_supp),
            ("comment_out_bt23", s_f, good_supp.replace("\\texttt{BT23}", "% \\texttt{BT23}"), good_supp),
            ("duplicate_bt23", s_f, good_supp.replace("\\end{longtable}", "\\texttt{BT23} & Child & \\texttt{yes} (B) & \\texttt{no} (B) & MISS \\\\\n\\end{longtable}"), good_supp),
            ("unformatted_dup_bt14", s_f, good_supp.replace("\\end{longtable}", "BT14 & Loan & \\texttt{no} (A) & \\texttt{no} (A) & MATCH \\\\\n\\end{longtable}"), good_supp),
            ("same_line_dup_bt14", s_f, good_supp.replace("\\textbf{MISS} \\\\", "\\textbf{MISS} BT14 MATCH \\\\"), good_supp),
            ("second_longtable_dup", s_f, good_supp + "\\begin{longtable}{lllll}\n\\texttt{BT14} & Fake & \\texttt{no} (A) & \\texttt{no} (A) & MATCH \\\\\n\\end{longtable}\n", good_supp),
            ("second_longtable_spaced_dup", s_f, good_supp + "\\begin {longtable}{lllll}\n\\texttt{BT14} & Fake & \\texttt{no} (A) & \\texttt{no} (A) & MATCH \\\\\n\\end {longtable}\n", good_supp),
            ("corrupt_bt17_wcp_tag", s_f, good_supp.replace("MISS w/o \\textsc{WCP}", "MATCH w/o \\textsc{WCP}"), good_supp),
            ("not_miss_bt17_wcp_tag", s_f, good_supp.replace("(MISS w/o \\textsc{WCP})", "(NOT MISS w/o \\textsc{WCP})"), good_supp),
            ("swap_bt30_party_labels", s_f, good_supp.replace("A=3/4,B=1/4,C=0", "B=3/4,A=1/4,C=0"), good_supp),
            ("corrupt_overdraw_114", e_f, good_econ.replace("14 - 10 = 4", "114 - 10 = 4"), good_econ),
            ("corrupt_overdraw_frac", e_f, good_econ.replace("14 - 10 = 4", "14 - 10 = 4/9"), good_econ),
            ("corrupt_overdraw_spaced_frac", e_f, good_econ.replace("14 - 10 = 4", "14 - 10 = 4 / 9"), good_econ),
            ("corrupt_overdraw_spaced_plus", e_f, good_econ.replace("14 - 10 = 4", "14 - 10 = 4 + 1"), good_econ),
            ("corrupt_overdraw_newline_plus", e_f, good_econ.replace("14 - 10 = 4", "14 - 10 = 4\n+ 1"), good_econ),
            ("corrupt_overdraw_times", e_f, good_econ.replace("14 - 10 = 4", r"14 - 10 = 4\times 2"), good_econ),
            ("corrupt_overdraw_times_nospace", e_f, good_econ.replace("14 - 10 = 4", r"14 - 10 = 4\times2"), good_econ),
            ("corrupt_overdraw_thinspace_times", e_f, good_econ.replace("14 - 10 = 4", r"14 - 10 = 4\,\times2"), good_econ),
            ("corrupt_overdraw_cdot", e_f, good_econ.replace("14 - 10 = 4", r"14 - 10 = 4\cdot 2"), good_econ),
            ("corrupt_overdraw_thinspace_cdot", e_f, good_econ.replace("14 - 10 = 4", r"14 - 10 = 4\,\cdot 2"), good_econ),
            ("corrupt_overdraw_power", e_f, good_econ.replace("14 - 10 = 4", "14 - 10 = 4^2"), good_econ),
            ("corrupt_overdraw_dec", e_f, good_econ.replace("14 - 10 = 4", "14 - 10 = 4.99"), good_econ),
            ("reorder_withdrawals_econ", e_f, good_econ.replace("(8, 4, 2)", "(4, 8, 2)"), good_econ),
            ("corrupt_econ_forward_price", e_f, good_econ.replace(r"\Delta J = 0.5", r"\Delta J = 0.9"), good_econ),
            ("corrupt_damage_421", e_f, good_econ.replace("D = 420", "D = 421"), good_econ),
            ("permute_split_tuple", s_f, good_supp.replace("(5/6, 5/6, 1/3)", "(5/6, 1/3, 5/6)"), good_supp),
            ("corrupt_split_3_20", e_f, good_econ.replace("3/2", "3/20"), good_econ),
            ("corrupt_repeated_v13_3_20", s_f, good_supp.replace(r"split $5/3 \neq 3/2$", r"split $5/3 \neq 3/20$"), good_supp),
            ("corrupt_v14_prob_10_25", s_f, good_supp.replace("0.25", "10.25"), good_supp),
            ("corrupt_v14_prob_neg", s_f, good_supp.replace("0.25", "-0.25"), good_supp),
            ("corrupt_v14_prob_spaced_neg", s_f, good_supp.replace("0.25", "- 0.25"), good_supp),
            ("corrupt_v14_prob_2sp_neg", s_f, good_supp.replace("0.25", "-  0.25"), good_supp),
            ("corrupt_v14_prob_nl_neg", s_f, good_supp.replace("0.25", "-\n0.25"), good_supp),
            ("corrupt_v14_prob_quad_neg", s_f, good_supp.replace("0.25", r"-\quad0.25"), good_supp),
            ("corrupt_v14_prob_qquad_neg", s_f, good_supp.replace("0.25", r"-\qquad0.25"), good_supp),
            ("corrupt_v14_prob_hspace_nested_neg", s_f, good_supp.replace("0.25", r"-\hspace{\stretch{1}}0.25"), good_supp),
            ("reverse_convexity_ineq", s_f, good_supp.replace("0.5000 < J(4)", "0.5000 > J(4)"), good_supp),
            ("corrupt_supp_J", s_f, good_supp.replace("0.5000", "0x5000", 1), good_supp),
        ]
        assert len(corruptions) == 54
        for name, target_f, bad_txt, orig_txt in corruptions:
            target_f.write_text(bad_txt)
            ok_bad, _ = check_paper.run_check(res_f, {"core": c_f, "supplement": s_f, "economics": e_f}, allow_synthetic_subset=True)
            assert not ok_bad, f"Checker FAILED to reject corruption: {name}"
            target_f.write_text(orig_txt)


if __name__ == "__main__":
    test_jcost_and_sl2_invariants()
    test_free_yes_adversarial_mutations()
    test_moral_code_core_and_wcp_separation()
    test_14_laws_and_economics_invariants()
    test_blind_bank_rejects_duplicate_ids()
    test_checker_rejects_corrupted_manuscripts()
    print("ALL_MUTATION_TESTS_PASSED")
