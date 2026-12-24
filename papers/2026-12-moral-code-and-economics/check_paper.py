#!/usr/bin/env python3
r"""
Strict Normalized-Math, Uncommented, Multi-Occurrence, and Result-Reconciled LaTeX Lockstep Checker
===================================================================================================
Strips LaTeX % comments, normalizes LaTeX math spacing macros (\, \; \! \: \quad \qquad ~),
normalizes whitespace before signed numbers and arithmetic operators (rejecting -0.25, - 0.25,
-  0.25, -\n0.25, -29, -  29, -29/30, 4\times2, 4\,\times2, 4\cdot 2, 4\,\cdot 2, 4/9, 4 / 9,
4+1, 4\n+1, 4^2, 4e2, 4.99, 3/20, 10.25), recognizes equivalent table delimiters (\begin {longtable}),
validates BOTH cases_full and cases_ubp_only against exact missed-ID lists and unique BT01..BT30
production cardinality, and checks ordered inputs, repeated assertions, and all 30 literal
party-bound scorecard rows in supplement.tex.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple


def strip_tex_comments(text: str) -> str:
    """Remove unescaped LaTeX % comments line-by-line so commented rows cannot satisfy checks."""
    out_lines = []
    for line in text.splitlines():
        out_lines.append(re.sub(r"(?<!\\)%.*$", "", line))
    return "\n".join(out_lines)


def strip_balanced_tex_spacing_cmds(text: str) -> str:
    """Replace TeX spacing commands with arbitrary nested `{...}` args (e.g. \\hspace{\\stretch{1}}) by a space."""
    cmd_re = re.compile(r"\\(?:hspace|mkern|mskip|kern|hskip)\*?(?![A-Za-z])")
    out: List[str] = []
    i = 0
    n = len(text)
    while i < n:
        m = cmd_re.search(text, i)
        if not m:
            out.append(text[i:])
            break
        out.append(text[i:m.start()])
        j = m.end()
        while j < n and text[j].isspace():
            j += 1
        if j < n and text[j] == "{":
            depth = 1
            j += 1
            while j < n and depth > 0:
                if text[j] == "\\" and j + 1 < n:
                    j += 2
                    continue
                if text[j] == "{":
                    depth += 1
                elif text[j] == "}":
                    depth -= 1
                j += 1
            out.append(" ")
            i = j
        else:
            # Dimension token form e.g. \kern 2pt, \kern1pt0.25, \mkern 3mu (TeX letter-only unit boundary)
            dim_m = re.match(r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)\s*(?:pt|pc|in|bp|cm|mm|dd|cc|sp|em|ex|mu)(?![A-Za-z])", text[j:])
            if dim_m:
                out.append(" ")
                i = j + dim_m.end()
            else:
                out.append(text[m.start():m.end()])
                i = m.end()
    return "".join(out)


def normalize_tex_for_check(text: str) -> str:
    """Strip comments and normalize LaTeX math spacing macros (including nested braces) and operator whitespace."""
    s = strip_tex_comments(text)
    # Strip balanced-brace spacing macros (\hspace{\stretch{1}}, \mkern..., etc.) and fixed TeX space macros
    prev = None
    while prev != s:
        prev = s
        s = strip_balanced_tex_spacing_cmds(s)
        s = re.sub(
            r"\\(?:[,;:! ]|(?:qquad|quad|enspace|thinspace|medspace|thickspace|negthinspace|negmedspace|negthickspace)(?![A-Za-z]))|~",
            " ",
            s,
        )
    # Normalize \begin {longtable} / \end {longtable} delimiter whitespace
    s = re.sub(r"\\begin\s*\{\s*longtable\s*\}", r"\\begin{longtable}", s)
    s = re.sub(r"\\end\s*\{\s*longtable\s*\}", r"\\end{longtable}", s)
    # Collapse arbitrary whitespace/newlines between a unary minus and a following digit so
    # `-  0.25`, `-\n0.25`, `-\quad0.25`, `-\hspace{\stretch{1}}0.25`, `-  29` become `-0.25` and `-29`
    s = re.sub(r"(?<![\dA-Za-z}\)])-\s+(?=\d)", "-", s)
    return s


def require_regex(text: str, pattern: str, label: str, doc: str, errors: List[str], *, dotall: bool = False) -> None:
    flags = re.MULTILINE | (re.DOTALL if dotall else 0)
    if not re.search(pattern, text, flags=flags):
        errors.append(f"[LOCKSTEP {doc}] failed '{label}': pattern {pattern!r} not found")


def require_count(text: str, pattern: str, expected_n: int, label: str, doc: str, errors: List[str], *, dotall: bool = False) -> None:
    flags = re.MULTILINE | (re.DOTALL if dotall else 0)
    n = len(re.findall(pattern, text, flags=flags))
    if n != expected_n:
        errors.append(f"[LOCKSTEP {doc}] '{label}': expected {expected_n} exact occurrence(s), found {n}")


NUM_PRE = r"(?<![\d./^\\+-])"
NUM_POST = r"(?![\d/eE^+-]|\.\d|\s*(?:[/+*^]|\\times|\\cdot|\\div|-\s*\d))"


def run_check(results_json_path: Path, tex_paths: Dict[str, Path], *, allow_synthetic_subset: bool = False) -> Tuple[bool, List[str]]:
    data = json.loads(results_json_path.read_text(encoding="utf-8"))
    errors: List[str] = []

    j_phi2 = data["holonomy"]["j_phi_sq"]
    d_phi2 = data["holonomy"]["d_phi_sq"]
    j_phi2_1 = re.escape(f"{j_phi2:.1f}")
    j_phi2_4 = re.escape(f"{j_phi2:.4f}")
    d_phi2_4 = re.escape(f"{d_phi2:.4f}")
    jc = data.get("j_convexity", {})
    la = data.get("laws_audit", {})
    aq_w = data["commons_aquifer"].get("allocation_base_gross_withdrawals", [8, 4, 2])
    aq = data["commons_aquifer"]["shares"]
    seq = data["commons_aquifer"]["chronological_shares"]
    aq_dmg = data["commons_aquifer"].get("damage", sum(aq))
    aq_total = sum(aq)
    base_T = data["commons_aquifer"]["allocation_base_total_T"]
    recharge = data["commons_aquifer"].get("recharge", 10)
    net_over = data["commons_aquifer"]["physical_net_overdraw"]
    shap = data["commons_aquifer"]["shapley_counterexample"]
    shap_e = shap.get("extractions", [6, 1])
    blind = data["blind_test"]

    # Zero-trust recomputation of exact_match from verdict-and-party equality for BOTH result arrays!
    def check_case_array_matches(arr: List[dict], arr_name: str) -> List[str]:
        recomputed_misses: List[str] = []
        for c in arr:
            ev = c.get("expected_verdict")
            pv = c.get("predicted_verdict")
            ep = c.get("expected_party")
            pp = c.get("predicted_party")
            if not all(isinstance(v, str) and len(v) > 0 for v in (ev, pv, ep, pp)):
                errors.append(f"[LOCKSTEP results] missing or non-string verdict/party field in {arr_name} for {c.get('id')}")
                recomputed = False
            else:
                recomputed = (pv == ev and pp == ep)
            if c.get("exact_match") is not recomputed:
                errors.append(
                    f"[LOCKSTEP results] stale exact_match flag in {arr_name} for {c.get('id')}: "
                    f"stored={c.get('exact_match')} vs recomputed={recomputed}"
                )
            if not recomputed:
                recomputed_misses.append(c["id"])
        return recomputed_misses

    case_ids = [c["id"] for c in blind["cases_full"]]
    if len(case_ids) != len(set(case_ids)):
        errors.append(f"[LOCKSTEP results] duplicate blind-test case IDs in cases_full: {len(case_ids)} entries, {len(set(case_ids))} distinct")
    full_missed_computed = check_case_array_matches(blind["cases_full"], "cases_full")
    if (len(case_ids) - len(full_missed_computed)) != blind.get("exact_match"):
        errors.append("[LOCKSTEP results] cases_full recomputed exact_match sum disagrees with exact_match")
    if len(full_missed_computed) != blind.get("misses"):
        errors.append("[LOCKSTEP results] cases_full recomputed miss count disagrees with misses")
    missed_ids = blind.get("missed_ids")
    if not isinstance(missed_ids, list) or len(missed_ids) != len(set(missed_ids)) or missed_ids != full_missed_computed:
        errors.append(f"[LOCKSTEP results] mandatory duplicate-free missed_ids {missed_ids} disagrees with cases_full misses {full_missed_computed}")

    ubp_cases = blind.get("cases_ubp_only")
    ubp_missed_ids_raw = blind.get("ubp_only_missed_ids")
    if not isinstance(ubp_cases, list) or len(ubp_cases) != len(case_ids):
        errors.append(f"[LOCKSTEP results] cases_ubp_only missing or length mismatch: expected {len(case_ids)}, got {0 if not isinstance(ubp_cases, list) else len(ubp_cases)}")
    else:
        ubp_ids = [c["id"] for c in ubp_cases]
        if set(ubp_ids) != set(case_ids) or len(ubp_ids) != len(set(ubp_ids)):
            errors.append("[LOCKSTEP results] cases_ubp_only ID set does not match unique cases_full ID set")
        full_exp_map = {c["id"]: (c.get("expected_verdict"), c.get("expected_party")) for c in blind["cases_full"]}
        for uc in ubp_cases:
            uid = uc.get("id")
            if uid in full_exp_map and (uc.get("expected_verdict"), uc.get("expected_party")) != full_exp_map[uid]:
                errors.append(
                    f"[LOCKSTEP results] expected ground truth mismatch between cases_full and cases_ubp_only for {uid}"
                )
        ubp_missed_computed = check_case_array_matches(ubp_cases, "cases_ubp_only")
        if (len(ubp_cases) - len(ubp_missed_computed)) != blind.get("ubp_only_exact"):
            errors.append("[LOCKSTEP results] cases_ubp_only recomputed exact_match sum disagrees with ubp_only_exact")
        if len(ubp_missed_computed) != blind.get("ubp_only_misses"):
            errors.append("[LOCKSTEP results] cases_ubp_only recomputed miss count disagrees with ubp_only_misses")
        if (
            not isinstance(ubp_missed_ids_raw, list)
            or len(ubp_missed_ids_raw) != len(set(ubp_missed_ids_raw))
            or ubp_missed_ids_raw != ubp_missed_computed
        ):
            errors.append(f"[LOCKSTEP results] mandatory duplicate-free ubp_only_missed_ids {ubp_missed_ids_raw} disagrees with cases_ubp_only misses {ubp_missed_computed}")

    if not allow_synthetic_subset:
        expected_30 = {f"BT{i:02d}" for i in range(1, 31)}
        if blind["total"] != 30 or len(case_ids) != 30 or set(case_ids) != expected_30:
            errors.append(f"[LOCKSTEP results] production blind_test must have exact unique BT01..BT30 (got total={blind['total']}, {len(case_ids)} rows)")

    # 1. Core paper
    if "core" not in tex_paths or not tex_paths["core"].exists():
        errors.append("[MISSING] core manuscript")
    else:
        core = normalize_tex_for_check(tex_paths["core"].read_text(encoding="utf-8"))
        require_regex(core, rf"J\(\\varphi\^2\)[ \t]*=[ \t]*(?:[^,\n]*?=[ \t]*)?{NUM_PRE}{j_phi2_1}{NUM_POST}", "core_J_phi2", "core", errors)
        require_count(core, rf"\\Delta J[ \t]*(?:\(W\)[ \t]*)?=[ \t]*{NUM_PRE}{j_phi2_1}{NUM_POST}", 4, "core_all_deltaJ_0_5", "core", errors)
        require_count(core, rf"\\Delta D[ \t]*=[^\n]*?\\approx[ \t]*{NUM_PRE}{d_phi2_4}{NUM_POST}|\\Delta D[ \t]*\\approx[ \t]*{NUM_PRE}{d_phi2_4}{NUM_POST}", 2, "core_all_D_phi2", "core", errors)
        require_count(
            core,
            rf"{NUM_PRE}{blind['misses']}[ \t]+hard[ \t]+miss\b[\s\S]*?{NUM_PRE}{blind['exact_match']}[ \t]+(?:exact|verdict-and-party)[ \t]+matches[ \t]+out[ \t]+of[ \t]+{NUM_PRE}{blind['total']}{NUM_POST}",
            2, "core_full_score_abstract_and_body", "core", errors,
        )
        require_count(
            core,
            rf"{NUM_PRE}{blind['ubp_only_misses']}[ \t]+misses[ \t]*\([ \t]*{NUM_PRE}{blind['ubp_only_exact']}[ \t]+out[ \t]+of[ \t]+{NUM_PRE}{blind['total']}[ \t]*\)",
            3, "core_ubp_only_all_3_misses_first", "core", errors,
        )

    # 2. Supplement
    if "supplement" not in tex_paths or not tex_paths["supplement"].exists():
        errors.append("[MISSING] supplement manuscript")
    else:
        supp = normalize_tex_for_check(tex_paths["supplement"].read_text(encoding="utf-8"))
        require_count(supp, rf"J\(\\varphi\^2\)[ \t]*=[ \t]*{NUM_PRE}{j_phi2_4}{NUM_POST}", 2, "supp_J_phi2_lemma_and_proof", "supplement", errors)
        require_count(supp, rf"(?:D\(\\varphi\^2\)|\\mathrm\{{bondSkew\}}\(B\(r_0\)\))[^\n]*?\\approx[ \t]*{NUM_PRE}{d_phi2_4}{NUM_POST}|\\mathrm\{{bondSkew\}}\\approx[ \t]*{NUM_PRE}{d_phi2_4}{NUM_POST}", 3, "supp_all_D_phi2", "supplement", errors)
        require_regex(supp, rf"withdrawals[ \t]+\$?\({aq_w[0]},[ \t]*{aq_w[1]},[ \t]*{aq_w[2]}\)\$?", "supp_ordered_withdrawals", "supplement", errors)
        require_regex(supp, rf"e[ \t]*=[ \t]*\({shap_e[0]},[ \t]*{shap_e[1]}\)", "supp_shapley_extractions", "supplement", errors)
        require_count(supp, rf"\bT[ \t]*=[ \t]*{NUM_PRE}{base_T}{NUM_POST}", 2, "supp_both_T_14", "supplement", errors)
        require_regex(supp, rf"{NUM_PRE}{base_T}[ \t]*-[ \t]*{recharge}[ \t]*=[ \t]*{NUM_PRE}{net_over}{NUM_POST}", "supp_exact_overdraw", "supplement", errors)
        require_regex(supp, rf"\bD[ \t]*=[ \t]*{NUM_PRE}{aq_dmg}{NUM_POST}", "supp_exact_damage_420", "supplement", errors)
        require_regex(supp, rf"\({aq[0]},[ \t]*{aq[1]},[ \t]*{aq[2]}\)\$?[ \t]+summing[ \t]+to[ \t]+\$?{NUM_PRE}{aq_total}{NUM_POST}", "supp_aquifer_ordered_tuple", "supplement", errors)
        require_regex(supp, rf"\({seq[0]},[ \t]*{seq[1]},[ \t]*{seq[2]}\)", "supp_chronological_ordered_tuple", "supplement", errors)
        require_regex(
            supp,
            rf"Shapley[ \t]+assigns[ \t]+\$?\({re.escape(shap['shapley'][0])},[ \t]*{re.escape(shap['shapley'][1])}\)\$?[^\n]*?proportional[ \t]+attribution[ \t]+assigns[ \t]+\$?\({re.escape(shap['proportional'][0])},[ \t]*{re.escape(shap['proportional'][1])}\)\$?",
            "supp_shapley_label_bound", "supplement", errors,
        )
        if "split_shapley" in shap:
            ss = shap["split_shapley"]
            require_regex(supp, rf"\({re.escape(ss[0])},[ \t]*{re.escape(ss[1])},[ \t]*{re.escape(ss[2])}\)", "supp_shapley_split_tuple", "supplement", errors)
            require_regex(supp, rf"{NUM_PRE}{re.escape(ss[0])}[ \t]*\+[ \t]*{re.escape(ss[1])}[ \t]*=[ \t]*{re.escape(shap['split_combined'])}[ \t]*\\neq[ \t]*{re.escape(shap['shapley'][0])}{NUM_POST}", "supp_shapley_split_neq_s4", "supplement", errors)
            expected_split_neq_count = 2 if r"\textbf{V13" in supp else 1
            require_count(supp, rf"{NUM_PRE}{re.escape(shap['split_combined'])}[ \t]*\\neq[ \t]*{re.escape(shap['shapley'][0])}{NUM_POST}", expected_split_neq_count, "supp_all_shapley_split_neq", "supplement", errors)
        if jc:
            j10_s = re.escape(f"{jc['j_at_10']:.4f}")
            gm22_s = re.escape(f"{jc['geometric_mean_2_2']:.4f}")
            u41_s = re.escape(f"{jc['unequal_pair_4_1']:.4f}")
            require_regex(supp, rf"J\(10\)[ \t]*=[ \t]*{NUM_PRE}{j10_s}{NUM_POST}[ \t]*>[ \t]*\|\\ln 10\|", "supp_J10_gt_log10", "supplement", errors)
            require_regex(supp, rf"2J\(2\)[ \t]*=[ \t]*{NUM_PRE}{gm22_s}{NUM_POST}[ \t]*<[ \t]*J\(4\)[ \t]*\+[ \t]*J\(1\)[ \t]*=[ \t]*{NUM_PRE}{u41_s}{NUM_POST}", "supp_J_convexity_lt", "supplement", errors)
        if la:
            fifo = la.get("fifo_witness", [1, 2])
            lifo = la.get("lifo_witness", [2, 1])
            v4 = la.get("v4_agreed_falsehood_output", [0, 0])
            require_regex(supp, rf"FIFO[ \t]+(?:settlement[ \t]+)?\$?\[{fifo[0]},{fifo[1]}\]\$?[^\n]*?LIFO[ \t]+\$?\[{lifo[0]},{lifo[1]}\]\$?", "supp_fifo_lifo", "supplement", errors)
            require_regex(supp, rf"v_4\(5,0,0\)[ \t]*=[ \t]*\({v4[0]},{v4[1]}\)", "supp_v4", "supplement", errors)
            if "v14_ex_ante_expected_harm" in la:
                v14 = la["v14_ex_ante_expected_harm"]
                require_regex(supp, rf"{NUM_PRE}{re.escape(str(v14['prob']))}[ \t]*\\times[ \t]*{NUM_PRE}{re.escape(str(v14['harm']))}[ \t]*=[ \t]*{NUM_PRE}{re.escape(str(v14['expected']))}[ \t]*>[ \t]*0{NUM_POST}", "supp_v14_expected", "supplement", errors)

        require_regex(supp, rf"{NUM_PRE}{blind['misses']}[ \t]+hard[ \t]+miss\b[^\n]*?{NUM_PRE}{blind['exact_match']}[ \t]*/[ \t]*{NUM_PRE}{blind['total']}{NUM_POST}", "supp_blind_full", "supplement", errors)
        require_regex(supp, rf"{NUM_PRE}{blind['ubp_only_misses']}[ \t]+misses\b[^\n]*?{NUM_PRE}{blind['ubp_only_exact']}[ \t]*/[ \t]*{NUM_PRE}{blind['total']}{NUM_POST}", "supp_blind_ubp_only", "supplement", errors)

        ubp_missed_ids = set(blind.get("ubp_only_missed_ids", []))
        all_lts = re.findall(r"\\begin\{longtable\}([\s\S]*?)\\end\{longtable\}", supp)
        if len(all_lts) > 1:
            errors.append(f"[LOCKSTEP supplement] found {len(all_lts)} longtable environments; expected at most 1 scorecard table")
        table_body = "\n".join(all_lts) if all_lts else supp
        all_bt_tokens = re.findall(r"\bBT\d{2}\b", table_body)
        if len(all_bt_tokens) != len(blind["cases_full"]):
            errors.append(f"[LOCKSTEP supplement] scorecard BT-ID token count mismatch: expected {len(blind['cases_full'])}, found {len(all_bt_tokens)}")
        for c in blind["cases_full"]:
            cid = c["id"]
            require_count(table_body, rf"\b{cid}\b", 1, f"supp_unique_token_{cid}", "supplement", errors)
            exp_pat = re.escape(c["expected_verdict"])
            pred_pat = re.escape(c["predicted_verdict"])
            status_start = r"(?:\\textbf\{)?MISS\b" if not c["exact_match"] else r"(?:\\textbf\{)?MATCH\b"
            row_pat = (
                rf"^[ \t]*\\texttt\{{{cid}\}}[ \t]*&[^&\n]*&[ \t]*"
                rf"\\texttt\{{{exp_pat}\}}[ \t]*\({re.escape(c['expected_party'])}\)[ \t]*&[ \t]*"
                rf"\\texttt\{{{pred_pat}\}}[ \t]*\({re.escape(c['predicted_party'])}\)[ \t]*&[ \t]*{status_start}"
            )
            require_regex(supp, row_pat, f"supp_row_{cid}", "supplement", errors)
            if cid in ubp_missed_ids and c["exact_match"]:
                require_regex(supp, rf"^[ \t]*\\texttt\{{{cid}\}}[ \t]*&[^\n]*\([ \t]*(?:\\textbf\{{)?MISS[ \t]+w/o[ \t]+\\textsc\{{WCP\}}", f"supp_row_{cid}_wcp_miss", "supplement", errors)

    # 3. Economics
    if "economics" not in tex_paths or not tex_paths["economics"].exists():
        errors.append("[MISSING] economics manuscript")
    else:
        econ = normalize_tex_for_check(tex_paths["economics"].read_text(encoding="utf-8"))
        require_regex(econ, rf"\\Delta J[ \t]*=[ \t]*{NUM_PRE}{j_phi2_1}{NUM_POST}", "econ_forward_deltaJ", "economics", errors)
        require_regex(econ, rf"withdrawals[ \t]+\$?\({aq_w[0]},[ \t]*{aq_w[1]},[ \t]*{aq_w[2]}\)\$?", "econ_ordered_withdrawals", "economics", errors)
        require_regex(econ, rf"withdrawals[ \t]+\$?\({shap_e[0]},[ \t]*{shap_e[1]}\)\$?", "econ_shapley_extractions", "economics", errors)
        require_count(econ, rf"\bT[ \t]*=[ \t]*{NUM_PRE}{base_T}{NUM_POST}", 2, "econ_both_T_14", "economics", errors)
        require_regex(econ, rf"{NUM_PRE}{base_T}[ \t]*-[ \t]*{recharge}[ \t]*=[ \t]*{NUM_PRE}{net_over}{NUM_POST}", "econ_exact_overdraw", "economics", errors)
        require_regex(econ, rf"\bD[ \t]*=[ \t]*{NUM_PRE}{aq_dmg}{NUM_POST}", "econ_exact_damage_420", "economics", errors)
        require_regex(econ, rf"\({aq[0]},[ \t]*{aq[1]},[ \t]*{aq[2]}\)\$?[ \t]+summing[ \t]+to[ \t]+\$?{NUM_PRE}{aq_total}{NUM_POST}", "econ_aquifer_ordered_tuple", "economics", errors)
        require_regex(econ, rf"\({seq[0]},[ \t]*{seq[1]},[ \t]*{seq[2]}\)", "econ_chronological_ordered_tuple", "economics", errors)
        require_regex(
            econ,
            rf"Shapley[ \t]+value(?:[ \t]*\\cite\{{[^}}]+\}})?,[ \t]+which[ \t]+yields[ \t]+\$?\({re.escape(shap['shapley'][0])},[ \t]*{re.escape(shap['shapley'][1])}\)\$?[^\n]*?proportional[ \t]+attribution[ \t]+yields[ \t]+\$?\({re.escape(shap['proportional'][0])},[ \t]*{re.escape(shap['proportional'][1])}\)\$?",
            "econ_shapley_label_bound", "economics", errors,
        )
        if "split_shapley" in shap:
            ss = shap["split_shapley"]
            require_regex(econ, rf"\({re.escape(ss[0])},[ \t]*{re.escape(ss[1])},[ \t]*{re.escape(ss[2])}\)", "econ_shapley_split_tuple", "economics", errors)
            require_regex(econ, rf"split[ \t]+share[ \t]+\$?{NUM_PRE}{re.escape(shap['split_combined'])}[ \t]*\\neq[ \t]*{re.escape(shap['shapley'][0])}{NUM_POST}\$?", "econ_shapley_split_neq", "economics", errors)

    return (len(errors) == 0, errors)


def main() -> int:
    if len(sys.argv) < 5:
        print("Usage: check_paper.py <reproduced_results.json> <core_main.tex> <supplement.tex> <economics.tex>", file=sys.stderr)
        return 2
    ok, errors = run_check(
        Path(sys.argv[1]),
        {"core": Path(sys.argv[2]), "supplement": Path(sys.argv[3]), "economics": Path(sys.argv[4])},
    )
    if ok:
        print("CHECK_PAPER_PASS: all normalized-math, uncommented, ordered-input, result-reconciled, and 30/30 literal party-bound checks passed.")
        return 0
    print(f"CHECK_PAPER_FAIL ({len(errors)} issue(s)):", file=sys.stderr)
    for err in errors:
        print("  -", err, file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
