"""Exact rational and floating-point model engine for:
  "Why Ordinary Flat Exchange Webs Cannot Confine Light"

Pure Python 3.10+ standard library only. Deterministic, zero third-party packages.
Finite-web conservation identities, sharpness witnesses, yo-yo dynamics,
and rational smooth-onset illustrations are evaluated in exact rational arithmetic.
"""
from __future__ import annotations

import math
from fractions import Fraction as F
from itertools import combinations
from typing import Any


# 1. Flat conserved four-flow webs (Theorems 1-3)

def spatial_dot(p: tuple[F, F, F, F], x: tuple[F, F, F, F]) -> F:
    return p[1] * x[1] + p[2] * x[2] + p[3] * x[3]


def spatial_norm_sq(x: tuple[F, F, F, F]) -> F:
    return spatial_dot(x, x)


def minkowski_norm_sq(x: tuple[F, F, F, F]) -> F:
    return x[0] * x[0] - spatial_norm_sq(x)


def in_future_cone(v: tuple[F, F, F, F]) -> bool:
    return v[0] >= 0 and spatial_norm_sq(v) <= v[0] * v[0]


def vec_sub(a: tuple[F, F, F, F], b: tuple[F, F, F, F]) -> tuple[F, F, F, F]:
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2], a[3] - b[3])


def vec_add(a: tuple[F, F, F, F], b: tuple[F, F, F, F]) -> tuple[F, F, F, F]:
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3])


def vec_neg(a: tuple[F, F, F, F]) -> tuple[F, F, F, F]:
    return (-a[0], -a[1], -a[2], -a[3])


def vec_scale(c: F, a: tuple[F, F, F, F]) -> tuple[F, F, F, F]:
    return (c * a[0], c * a[1], c * a[2], c * a[3])


def is_null_proportional(p: tuple[F, F, F, F], dx: tuple[F, F, F, F]) -> bool:
    if minkowski_norm_sq(dx) != 0:
        return False
    idx = next((k for k in range(4) if dx[k] != 0), None)
    if idx is None:
        return all(comp == 0 for comp in p)
    c = p[idx] / dx[idx]
    return all(p[k] == c * dx[k] for k in range(4))


def evaluate_web(
    places: list[tuple[F, F, F, F]],
    edges: list[tuple[int, int, tuple[F, F, F, F]]],
    early: set[int],
    late: set[int],
    light_edges: set[int],
    t_cut: F,
    radius: F,
    bundle_ids: list[Any] | None = None,
) -> dict[str, Any]:
    """Audit a finite flat four-flow web using exact rational arithmetic.
    Bundle compatibility groups edges by common displacement vector dx (or by an
    explicit supplied bundle partition bundle_ids, checking all edges in each
    bundle share the same displacement dx).
    """
    n_v = len(places)
    assert early.isdisjoint(late), "Early and late cuts must be disjoint"
    assert radius >= 0, "Radius must be nonnegative"
    if bundle_ids is not None:
        assert len(bundle_ids) == len(edges), "bundle_ids length must match edges"

    zero = (F(0), F(0), F(0), F(0))
    net = [zero for _ in range(n_v)]
    for s_idx, t_idx, flow in edges:
        net[s_idx] = vec_sub(net[s_idx], flow)
        net[t_idx] = vec_add(net[t_idx], flow)

    interior_residuals: dict[int, tuple[F, F, F, F]] = {}
    for v in range(n_v):
        if v not in early and v not in late and net[v] != zero:
            interior_residuals[v] = net[v]

    conserved = len(interior_residuals) == 0

    cuts_valid = True
    for v in early:
        if places[v][0] != 0 or not in_future_cone(vec_neg(net[v])) or spatial_norm_sq(places[v]) > radius * radius:
            cuts_valid = False
    for v in late:
        if places[v][0] != t_cut or not in_future_cone(net[v]) or spatial_norm_sq(places[v]) > radius * radius:
            cuts_valid = False

    whole = zero
    for v in late:
        whole = vec_add(whole, net[v])
    M = whole[0]

    L = F(0)
    C = F(0)
    A = F(0)
    N_neg = F(0)
    all_causal = True
    rays_valid = True
    ordinary = True

    bundles: dict[Any, list[tuple[tuple[F, F, F, F], tuple[F, F, F, F]]]] = {}
    for idx, (s_idx, t_idx, flow) in enumerate(edges):
        dx = vec_sub(places[t_idx], places[s_idx])
        if not (in_future_cone(flow) and in_future_cone(dx)):
            all_causal = False
        dur = flow[0] * dx[0]
        mom = spatial_dot(flow, dx)
        if idx in light_edges:
            if not is_null_proportional(flow, dx):
                rays_valid = False
            L += dur
        else:
            C += dur
            A += mom
            if mom < 0:
                ordinary = False
                N_neg += -mom
        bkey = bundle_ids[idx] if bundle_ids is not None else dx
        bundles.setdefault(bkey, []).append((dx, flow))

    bundle_compatible = True
    for items in bundles.values():
        dx0 = items[0][0]
        if any(dx != dx0 for dx, _ in items):
            bundle_compatible = False
            continue
        p_sum = zero
        for _, fl in items:
            p_sum = vec_add(p_sum, fl)
        lhs = vec_scale(p_sum[0], dx0)
        rhs = vec_scale(dx0[0], p_sum)
        if lhs != rhs:
            bundle_compatible = False

    B = F(0)
    for v in early | late:
        B += spatial_dot(net[v], places[v])

    max_vertex_radius_sq = max((spatial_norm_sq(p) for p in places), default=F(0))

    if conserved and cuts_valid and rays_valid:
        assert L + C == M * t_cut, f"Energy-time ledger failed: {L}+{C} != {M}*{t_cut}"
        assert L + A == B, f"Spatial-moment ledger failed: {L}+{A} != {B}"
        assert abs(B) <= 2 * radius * M, f"Boundary bound failed: |{B}| > 2*{radius}*{M}"
        assert N_neg >= -A >= L - 2 * radius * M
        if A >= 0:
            assert L <= 2 * radius * M
        if ordinary:
            assert A >= 0 and L <= 2 * radius * M
        if all_causal:
            assert 2 * L <= M * t_cut + 2 * radius * M
            assert C >= M * t_cut / 2 - radius * M
        if all_causal and bundle_compatible:
            assert L <= 2 * radius * M

    return {
        "M": M,
        "t": t_cut,
        "R": radius,
        "L": L,
        "C": C,
        "A": A,
        "N": N_neg,
        "B": B,
        "Mt": M * t_cut,
        "two_RM": 2 * radius * M,
        "max_vertex_radius_sq": max_vertex_radius_sq,
        "all_vertices_within_R": max_vertex_radius_sq <= radius * radius,
        "conserved": conserved,
        "cuts_valid": cuts_valid,
        "all_causal": all_causal,
        "rays_valid": rays_valid,
        "ordinary": ordinary,
        "bundle_compatible": bundle_compatible,
        "interior_residuals": {str(k): [str(c) for c in v] for k, v in interior_residuals.items()},
    }


def witness_crossing_rays() -> dict[str, Any]:
    """Two free rays crossing opposite diameters of R=1 in t=2 (M=2, L=4=2RM)."""
    places = [
        (F(0), F(-1), F(0), F(0)),
        (F(0), F(1), F(0), F(0)),
        (F(2), F(1), F(0), F(0)),
        (F(2), F(-1), F(0), F(0)),
    ]
    edges = [
        (0, 2, (F(1), F(1), F(0), F(0))),
        (1, 3, (F(1), F(-1), F(0), F(0))),
    ]
    return evaluate_web(places, edges, {0, 1}, {2, 3}, {0, 1}, F(2), F(1))


def witness_diamond(s: F, extra_modes: list[int]) -> dict[str, Any]:
    """Four-event diamond with half-duration s."""
    places = [
        (F(0), F(0), F(0), F(0)),
        (s, s, F(0), F(0)),
        (s, -s, F(0), F(0)),
        (2 * s, F(0), F(0), F(0)),
    ]
    legs = [(0, 1, F(1)), (0, 2, F(-1)), (1, 3, F(-1)), (2, 3, F(1))]
    edges = []
    light_edges = set()
    for a, b, sgn in legs:
        light_edges.add(len(edges))
        edges.append((a, b, (F(1), sgn, F(0), F(0))))
        for mode in extra_modes:
            edges.append((a, b, (F(1), F(mode) * sgn, F(0), F(0))))
    return evaluate_web(places, edges, {0}, {3}, light_edges, 2 * s, F(0))


def witness_repeated_counterflow_diamonds(s: F = F(1), k_repeats: int = 3, cut_radius: F | None = None) -> dict[str, Any]:
    """Concatenate k_repeats counterflow diamonds of half-duration s end-to-end.
    Every vertex satisfies |x_v| <= s, with M = 4, t = 2 k s, L = C = 4 k s, A = -4 k s.
    """
    assert s > 0 and k_repeats >= 1
    rad = s if cut_radius is None else cut_radius
    places: list[tuple[F, F, F, F]] = [(F(0), F(0), F(0), F(0))]
    edges: list[tuple[int, int, tuple[F, F, F, F]]] = []
    light_edges: set[int] = set()
    center = 0
    t_now = F(0)
    for _ in range(k_repeats):
        up = len(places)
        places.append((t_now + s, s, F(0), F(0)))
        dn = len(places)
        places.append((t_now + s, -s, F(0), F(0)))
        nxt = len(places)
        places.append((t_now + 2 * s, F(0), F(0), F(0)))
        for a, b, sgn in [(center, up, F(1)), (center, dn, F(-1)), (up, nxt, F(-1)), (dn, nxt, F(1))]:
            light_edges.add(len(edges))
            edges.append((a, b, (F(1), sgn, F(0), F(0))))
            edges.append((a, b, (F(1), -sgn, F(0), F(0))))
        center = nxt
        t_now += 2 * s
    return evaluate_web(places, edges, {0}, {center}, light_edges, t_now, rad)


def witness_finite_radius_cone_cap_arbitrary(R: F, t_cut: F, M: F = F(4)) -> dict[str, Any]:
    """Arbitrary-duration finite-radius sharpness construction for Theorem 3(3) with R > 0, t > 2R, M > 0."""
    assert R > 0 and t_cut > 2 * R and M > 0
    ell = t_cut - 2 * R
    # Smallest integer k >= ell / (2R) so middle diamond half-duration s = ell / (2k) <= R
    ratio = ell / (2 * R)
    k = max(1, ratio.numerator // ratio.denominator + (1 if ratio.numerator % ratio.denominator else 0))
    s = ell / (2 * k)
    assert s <= R
    scale = M / 4
    places: list[tuple[F, F, F, F]] = [
        (F(0), -R, F(0), F(0)),
        (F(0), R, F(0), F(0)),
        (R, F(0), F(0), F(0)),
    ]
    edges: list[tuple[int, int, tuple[F, F, F, F]]] = [
        (0, 2, (M / 2, M / 2, F(0), F(0))),
        (1, 2, (M / 2, -M / 2, F(0), F(0))),
    ]
    light_edges = {0, 1}
    center = 2
    t_now = R
    for _ in range(k):
        up = len(places)
        places.append((t_now + s, s, F(0), F(0)))
        dn = len(places)
        places.append((t_now + s, -s, F(0), F(0)))
        nxt = len(places)
        places.append((t_now + 2 * s, F(0), F(0), F(0)))
        for a, b, sgn in [(center, up, F(1)), (center, dn, F(-1)), (up, nxt, F(-1)), (dn, nxt, F(1))]:
            light_edges.add(len(edges))
            edges.append((a, b, (scale, sgn * scale, F(0), F(0))))
            edges.append((a, b, (scale, -sgn * scale, F(0), F(0))))
        center = nxt
        t_now += 2 * s
    assert t_now == t_cut - R
    out_r = len(places)
    places.append((t_cut, R, F(0), F(0)))
    out_l = len(places)
    places.append((t_cut, -R, F(0), F(0)))
    light_edges.add(len(edges))
    edges.append((center, out_r, (M / 2, M / 2, F(0), F(0))))
    light_edges.add(len(edges))
    edges.append((center, out_l, (M / 2, -M / 2, F(0), F(0))))
    res = evaluate_web(places, edges, {0, 1}, {out_r, out_l}, light_edges, t_cut, R)
    bridge_places = places[2:-2]
    res["bridge_s"] = s
    res["bridge_vertices_within_s"] = all(spatial_norm_sq(p) <= s * s for p in bridge_places)
    return res


def witness_finite_radius_ordinary_cap(R: F = F(1), t_cut: F = F(6)) -> dict[str, Any]:
    """Attains L = 2RM with ordinary transport (A = 0) for t >= 2R (including R = 0)."""
    assert R >= 0 and t_cut >= 2 * R
    if R == 0:
        assert t_cut > 0
        places = [(F(0), F(0), F(0), F(0)), (t_cut, F(0), F(0), F(0))]
        edges = [(0, 1, (F(2), F(0), F(0), F(0)))]
        return evaluate_web(places, edges, {0}, {1}, set(), t_cut, F(0))
    places = [
        (F(0), -R, F(0), F(0)),
        (F(0), R, F(0), F(0)),
        (R, F(0), F(0), F(0)),
        (t_cut - R, F(0), F(0), F(0)),
        (t_cut, R, F(0), F(0)),
        (t_cut, -R, F(0), F(0)),
    ]
    edges = [
        (0, 2, (F(1), F(1), F(0), F(0))),
        (1, 2, (F(1), F(-1), F(0), F(0))),
        (2, 3, (F(2), F(0), F(0), F(0))),
        (3, 4, (F(1), F(1), F(0), F(0))),
        (3, 5, (F(1), F(-1), F(0), F(0))),
    ]
    return evaluate_web(places, edges, {0, 1}, {4, 5}, {0, 1, 3, 4}, t_cut, R)


def witness_finite_radius_cone_cap(R: F = F(1), n_diamonds: int = 2) -> dict[str, Any]:
    """Attains 2L = Mt + 2RM at positive radius R."""
    t_cut = 2 * R * (n_diamonds + 1)
    places: list[tuple[F, F, F, F]] = [
        (F(0), -R, F(0), F(0)),
        (F(0), R, F(0), F(0)),
        (R, F(0), F(0), F(0)),
    ]
    edges = [
        (0, 2, (F(2), F(2), F(0), F(0))),
        (1, 2, (F(2), F(-2), F(0), F(0))),
    ]
    light_edges = {0, 1}
    center = 2
    t_now = R
    for _ in range(n_diamonds):
        up = len(places)
        places.append((t_now + R, R, F(0), F(0)))
        dn = len(places)
        places.append((t_now + R, -R, F(0), F(0)))
        nxt = len(places)
        places.append((t_now + 2 * R, F(0), F(0), F(0)))
        for a, b, sgn in [(center, up, F(1)), (center, dn, F(-1)), (up, nxt, F(-1)), (dn, nxt, F(1))]:
            light_edges.add(len(edges))
            edges.append((a, b, (F(1), sgn, F(0), F(0))))
            edges.append((a, b, (F(1), -sgn, F(0), F(0))))
        center = nxt
        t_now += 2 * R
    out_r = len(places)
    places.append((t_cut, R, F(0), F(0)))
    out_l = len(places)
    places.append((t_cut, -R, F(0), F(0)))
    light_edges.add(len(edges))
    edges.append((center, out_r, (F(2), F(2), F(0), F(0))))
    light_edges.add(len(edges))
    edges.append((center, out_l, (F(2), F(-2), F(0), F(0))))
    return evaluate_web(places, edges, {0, 1}, {out_r, out_l}, light_edges, t_cut, R)


def witness_growing_energy(n_pairs: int, a: F = F(1), R: F = F(1)) -> dict[str, Any]:
    """Sequential release of n_pairs from +/-R with A = 0 and constant time-averaged
    light energy L/t = 2a (M = 2 n a, t = 2 R n, light fraction L/(Mt) = 1/n).
    """
    t_cut = 2 * R * n_pairs
    places: list[tuple[F, F, F, F]] = []
    edges: list[tuple[int, int, tuple[F, F, F, F]]] = []
    early: set[int] = set()
    late: set[int] = set()
    light_edges: set[int] = set()

    for k in range(n_pairs):
        t0 = 2 * R * k
        t1 = 2 * R * (k + 1)
        for side in (-1, 1):
            x_start = F(side) * R
            x_end = -x_start
            p_ray = (a, F(-side) * a, F(0), F(0))
            pts = [F(0)]
            if t0 > 0:
                pts.append(t0)
            pts.append(t1)
            if t1 < t_cut:
                pts.append(t_cut)

            node_ids = []
            for tau in pts:
                x_pos = x_start if tau <= t0 else x_end
                node_ids.append(len(places))
                places.append((tau, x_pos, F(0), F(0)))
            early.add(node_ids[0])
            late.add(node_ids[-1])
            for idx_seg in range(len(node_ids) - 1):
                u, v = node_ids[idx_seg], node_ids[idx_seg + 1]
                e_id = len(edges)
                edges.append((u, v, p_ray))
                if places[u][1] != places[v][1]:
                    light_edges.add(e_id)

    res = evaluate_web(places, edges, early, late, light_edges, t_cut, R)
    res["avg_light_energy"] = res["L"] / res["t"]
    res["light_fraction"] = res["L"] / res["Mt"]
    return res


def kappa_light_fraction_bound(kappa: float, r_over_t: float) -> float:
    """Upper bound on L / (M t) from (1 + kappa) L <= kappa M t + 2 R M
    under 1 + kappa > 0, R/t >= 0, M t > 0, and C >= 0 (clipping at 1).
    """
    assert kappa > -1.0, "Stress ratio bound requires 1 + kappa > 0"
    assert r_over_t >= 0.0, "Ratio R/t must be nonnegative"
    return min(1.0, (kappa + 2.0 * r_over_t) / (1.0 + kappa))


# 2. Multi-account contact separation & cross-cut probability (Section 3)

def gram_matrix(rows: list[tuple[complex, complex]]) -> tuple[complex, complex, complex, complex]:
    g00 = sum(a.conjugate() * a for a, _ in rows)
    g01 = sum(a.conjugate() * b for a, b in rows)
    g10 = sum(b.conjugate() * a for a, b in rows)
    g11 = sum(b.conjugate() * b for _, b in rows)
    return (g00, g01, g10, g11)


def gram_energy_momentum(g: tuple[complex, complex, complex, complex]) -> tuple[float, tuple[float, float, float], float]:
    g00, g01, g10, g11 = g
    E = 0.5 * (g00.real + g11.real)
    p3 = 0.5 * (g00.real - g11.real)
    p1 = 0.5 * (g01 + g10).real
    p2 = 0.5 * (1j * (g01 - g10)).real
    det = (g00 * g11 - g01 * g10).real
    return E, (p1, p2, p3), det


def holding_cut_analysis(rows: list[tuple[complex, complex]], split_S: list[int]) -> dict[str, Any]:
    """Compute cross-cut probability in IEEE-754 binary64 arithmetic directly from pair determinants
    and via the Pauli identity. Rejects ill-conditioned holdings whose Gram determinant loses
    relative accuracy below 1e-12 * E^2 (raising ValueError rather than dividing by zero).
    """
    n = len(rows)
    set_S = set(split_S)
    set_Sc = set(range(n)) - set_S
    rows_S = [rows[i] for i in sorted(set_S)]
    rows_Sc = [rows[i] for i in sorted(set_Sc)]

    G = gram_matrix(rows)
    G1 = gram_matrix(rows_S)
    G2 = gram_matrix(rows_Sc)
    E, p_tot, detG = gram_energy_momentum(G)
    E1, p1, det1 = gram_energy_momentum(G1)
    E2, p2, det2 = gram_energy_momentum(G2)

    total_pairs = sum(abs(rows[i][0] * rows[j][1] - rows[i][1] * rows[j][0]) ** 2 for i, j in combinations(range(n), 2))
    cross_pairs = sum(
        abs(rows[i][0] * rows[j][1] - rows[i][1] * rows[j][0]) ** 2
        for i in set_S
        for j in set_Sc
    )
    if total_pairs <= 0.0 or detG <= 0.0 or detG < 1e-12 * (E * E) or not math.isclose(total_pairs, detG, rel_tol=1e-9, abs_tol=0.0):
        raise ValueError(
            f"Ill-conditioned or rank-deficient holding for binary64 Gram evaluation: "
            f"detG={detG!r}, total_pairs={total_pairs!r}, E={E!r}"
        )
    p_cross_direct = cross_pairs / total_pairs

    p1_sq = sum(c * c for c in p1)
    p2_sq = sum(c * c for c in p2)
    p_tot_sq = sum(c * c for c in p_tot)
    assert math.isclose(det1, E1 * E1 - p1_sq, rel_tol=1e-12, abs_tol=1e-15 * max(E * E, 1e-300))
    assert math.isclose(det2, E2 * E2 - p2_sq, rel_tol=1e-12, abs_tol=1e-15 * max(E * E, 1e-300))

    p_cross_formula = (2.0 * E1 * E2 + p1_sq + p2_sq - p_tot_sq) / detG
    assert math.isclose(p_cross_direct, p_cross_formula, rel_tol=1e-9, abs_tol=1e-12)
    # Scale-invariant certified center-frame check: |p_tot|^2 <= 1e-24 * E^2
    is_center_frame = (E > 0.0) and (p_tot_sq <= 1e-24 * (E * E))
    product_floor = (2.0 * E1 * E2) / detG if is_center_frame else None
    if product_floor is not None:
        assert p_cross_direct + 1e-12 >= product_floor, "Center-frame floor violated"

    return {
        "E": E,
        "M_sq": detG,
        "E1": E1,
        "E2": E2,
        "p1_norm": math.sqrt(p1_sq),
        "p2_norm": math.sqrt(p2_sq),
        "p_tot_norm": math.sqrt(p_tot_sq),
        "is_center_frame": is_center_frame,
        "p_cross_direct": p_cross_direct,
        "p_cross_formula": p_cross_formula,
        "product_floor": product_floor,
    }


def _update_writing_table(table: tuple[tuple[int, int], tuple[int, int]], event: int, swap_bit: int) -> tuple[tuple[int, int], tuple[int, int]]:
    """Deterministic writing-table update B_{k+1} = U(B_k, e_{k+1}, b_{k+1}) acting only on
    the discrete directed event e in {0, 1} and binary swap bit b in {0, 1}.
    """
    r0, r1 = table
    if swap_bit == 1:
        r0, r1 = r1, r0
    if event == 0:
        r0 = (r0[0] + 1, r0[1])
    else:
        r1 = (r1[0], r1[1] + 1)
    return (r0, r1)


def passive_two_account_distribution(
    rows: list[tuple[complex, complex]],
    horizon: int = 3,
    b0: tuple[tuple[int, int], tuple[int, int]] = ((1, 0), (0, 1)),
    joint_kernel: Any | None = None,
) -> dict[str, Any]:
    """Compute the full finite-history passive table P_{B0}(H0, H1) mapping every joint
    event-bit history h = ((e_1, b_1), ..., (e_horizon, b_horizon)) to (Pr_H(h), B_horizon(B0, h)).
    Under the mass-blind joint conditional transition kernel K(e, b | h) (default uniform 1/4
    on {0->1, 1->0} x {0, 1}, independent of H whenever det(H) != 0), the full joint history
    probabilities and final writing tables are identical across all positive-mass holdings.
    """
    assert len(rows) == 2 and horizon >= 0
    det_sq = abs(rows[0][0] * rows[1][1] - rows[0][1] * rows[1][0]) ** 2
    assert det_sq > 0, "Pair must have positive squared mass"
    if joint_kernel is None:
        def joint_kernel(_hist: tuple[tuple[int, int], ...], _e: int, _b: int, _m_sq: float) -> float:
            return 0.25

    states: list[tuple[tuple[tuple[int, int], ...], float, tuple[tuple[int, int], tuple[int, int]]]] = [
        ((), 1.0, b0)
    ]
    for _step in range(horizon):
        nxt_states = []
        for hist, prob, tbl in states:
            step_probs = []
            for ev in (0, 1):
                for bit in (0, 1):
                    p_step = float(joint_kernel(hist, ev, bit, det_sq))
                    assert p_step >= 0.0
                    step_probs.append((ev, bit, p_step))
            assert math.isclose(sum(p for _, _, p in step_probs), 1.0, rel_tol=1e-12, abs_tol=1e-12)
            for ev, bit, p_step in step_probs:
                nxt_states.append((hist + ((ev, bit),), prob * p_step, _update_writing_table(tbl, ev, bit)))
        states = nxt_states

    history_table: dict[str, dict[str, Any]] = {}
    for hist, prob, tbl in states:
        key = "".join(f"({ev},{bit})" for ev, bit in hist)
        history_table[key] = {
            "prob": prob,
            "table": [[tbl[0][0], tbl[0][1]], [tbl[1][0], tbl[1][1]]],
        }
    return {
        "m_sq": det_sq,
        "first_dark_zero": first_dark_zero(det_sq),
        "horizon": horizon,
        "n_histories": len(history_table),
        "history_table": history_table,
    }


def passive_correlated_bit_counterexample(rows: list[tuple[complex, complex]]) -> dict[str, Any]:
    """Demonstrate why directional marginal symmetry alone does not imply Theorem 5:
    with fair direction d in {0, 1} and mass-dependent swap bit b = d XOR 1_{m^2 > 100},
    both marginals are fair (1/2, 1/2), yet one step separates m^2 <= 100 from m^2 > 100.
    """
    def correlated_kernel(_hist: tuple[tuple[int, int], ...], ev: int, bit: int, m_sq: float) -> float:
        flag = 1 if m_sq > 100.0 else 0
        return 0.5 if bit == (ev ^ flag) else 0.0

    return passive_two_account_distribution(rows, horizon=1, joint_kernel=correlated_kernel)


# 3. Two-arm perturbed optical response & dark schedule escape (Section 3.3)

def first_dark_zero(q: float) -> float:
    assert q > 0
    return math.pi / (2.0 * q)


def two_arm_intensity(q: float, r: float, b: float = 1.0, h: float = 0.0) -> float:
    """Stable evaluation of I(q, r, b, h) = (1 + b^2 + 2 b cos(2 q r + h)) / (8(1 + b^2))."""
    assert b > 0
    theta = 2.0 * q * r + h
    return ((1.0 - b) ** 2 + 4.0 * b * (math.cos(0.5 * theta) ** 2)) / (8.0 * (1.0 + b * b))


def escaping_dark_index(n: int) -> int:
    """n >= 1 gives 2^n - 1 (1, 3, 7, 15, 31, ...); n == 0 gives 0."""
    assert n >= 0
    return (1 << n) - 1


def escaping_spike_delta(n: int) -> float:
    """Smallest positive fractional timing shift delta = pi / (2 q r_n) = 1 / (2^n - 1)."""
    assert n >= 1
    return 1.0 / escaping_dark_index(n)


def fixed_orbit_margin_eps(q: float, B: float) -> float:
    """Constructive uniform margin epsilon = pi / (4 (2 B q + 1)) from Theorem 6."""
    assert q > 0 and B >= 0
    return math.pi / (4.0 * (2.0 * B * q + 1.0))


# 4. Axial tension-strip localization, yo-yo dynamics & scale freedom (Sections 4-5)

def verify_tile_rigidity(
    m: F,
    D: F,
    weights: list[F],
    e_vals: list[F],
    j_vals: list[F],
    p_vals: list[F],
    interfaces: list[tuple[int, int, F, F]],
) -> dict[str, Any]:
    """Verify Theorem 7 hypotheses on a finite positive-area tiling and test forced uniformity."""
    assert m > 0 and D > 0
    n = len(weights)
    assert len(e_vals) == n and len(j_vals) == n and len(p_vals) == n
    assert all(w > 0 for w in weights)
    assert sum(weights) == D * D / 2
    null_ok = all(e_vals[i] + p_vals[i] >= 2 * abs(j_vals[i]) for i in range(n))
    en_ok = sum(weights[i] * e_vals[i] for i in range(n)) == m * D / 2
    pr_ok = sum(weights[i] * p_vals[i] for i in range(n)) == -m * D / 2
    flux_ok = True
    adj: dict[int, set[int]] = {i: set() for i in range(n)}
    for i, k, a, b in interfaces:
        if a == 0 and b == 0:
            flux_ok = False
        if a * e_vals[i] + b * j_vals[i] != a * e_vals[k] + b * j_vals[k]:
            flux_ok = False
        if a * j_vals[i] + b * p_vals[i] != a * j_vals[k] + b * p_vals[k]:
            flux_ok = False
        adj[i].add(k)
        adj[k].add(i)
    seen = {0} if n > 0 else set()
    stack = [0] if n > 0 else []
    while stack:
        cur = stack.pop()
        for nb in adj[cur]:
            if nb not in seen:
                seen.add(nb)
                stack.append(nb)
    connected = len(seen) == n
    f_target = m / D
    uniform_forced = all(j_vals[i] == 0 and e_vals[i] == f_target and p_vals[i] == -f_target for i in range(n))
    if null_ok and en_ok and pr_ok and flux_ok and connected:
        assert uniform_forced
    return {
        "null_ok": null_ok,
        "en_ok": en_ok,
        "pr_ok": pr_ok,
        "flux_ok": flux_ok,
        "connected": connected,
        "uniform_forced": uniform_forced,
        "f_target": f_target,
    }


def yoyo_exact_cell(m: F, f: F) -> dict[str, Any]:
    """Exact rational verification of one free-boundary axial tension diamond."""
    assert m > 0 and f > 0
    D = m / f
    X_max = D / 2
    r_opt = F(1, 2) / f
    T_aff = D / m
    assert 2 * m * r_opt == D
    assert f * (2 * r_opt) == 1

    def X(t: F) -> F:
        return min(t, D - t)

    def E_tip(t: F) -> F:
        return m / 2 - f * X(t)

    def P_tip(t: F) -> F:
        return m / 2 - f * t

    def S_strip(t: F) -> F:
        return 2 * f * X(t)

    for k in range(9):
        t = D * F(k, 8)
        assert E_tip(t) == abs(P_tip(t))
        assert 2 * E_tip(t) + S_strip(t) == m

    x_cut = -X_max / 11
    for a_frac, b_frac in [(F(1, 7), F(1, 2)), (F(1, 3), F(4, 5)), (F(9, 16), F(5, 6))]:
        ta, tb = a_frac * D, b_frac * D
        assert abs(x_cut) <= X(ta) and abs(x_cut) <= X(tb)
        assert E_tip(ta) + f * (X(ta) - x_cut) == E_tip(tb) + f * (X(tb) - x_cut)
        assert P_tip(tb) - P_tip(ta) == -f * (tb - ta)

    int_strip_energy = f * D * D / 2
    int_tip_energy = m * D - int_strip_energy
    int_force_moment = f * D * D / 2
    assert int_strip_energy == m * D / 2
    assert int_tip_energy == m * D / 2
    assert int_force_moment == m * D / 2
    assert int_strip_energy + int_force_moment == m * D == T_aff * m * m

    return {
        "m": m,
        "f": f,
        "D": D,
        "X_max": X_max,
        "r_opt": r_opt,
        "T_aff": T_aff,
        "int_strip_energy": int_strip_energy,
        "int_tip_energy": int_tip_energy,
        "int_force_moment": int_force_moment,
        "budget_Tm2": T_aff * m * m,
    }


def yoyo_profile_point(m: float, f: float, t: float) -> dict[str, float]:
    """Float evaluation of a single yo-yo cycle at time t in [0, m/f]."""
    assert m > 0 and f > 0
    D = m / f
    t_clamped = max(0.0, min(D, t))
    X = min(t_clamped, D - t_clamped)
    E = 0.5 * m - f * X
    P = 0.5 * m - f * t_clamped
    S = 2.0 * f * X
    return {"t": t_clamped, "D": D, "X": X, "E_tip": E, "P_tip": P, "S_strip": S}


def two_arm_intensity_dark_reduced(odd_idx: int, delta: F | int | float = F(0), b: float = 1.0, h: float = 0.0) -> float:
    """Exact-parity phase-reduced evaluation at nominal dark point r = odd_idx * a (odd_idx odd),
    where 2 q r = odd_idx * pi == pi (mod 2 pi) algebraically. Reduces odd_idx * delta modulo 2
    in exact rational arithmetic (Fraction) before converting the bounded remainder in [0, 2) to
    float, preserving exact integer parity even for odd_idx >> 2^53.
    """
    assert isinstance(odd_idx, int) and odd_idx >= 1 and odd_idx % 2 == 1, "Nominal dark point requires positive odd integer"
    assert b > 0
    delta_frac = delta if isinstance(delta, F) else F(delta)
    # Exact modular reduction: (odd_idx * p / q) mod 2 = ((odd_idx * p) mod (2 * q)) / q
    num = (odd_idx * delta_frac.numerator) % (2 * delta_frac.denominator)
    shift = float(F(num, delta_frac.denominator))
    theta = shift * math.pi + h
    return ((1.0 - b) ** 2 + 4.0 * b * (math.sin(0.5 * theta) ** 2)) / (8.0 * (1.0 + b * b))


def dark_train_comparison(m: float = 1.0, n_turns: int = 8) -> list[dict[str, Any]]:
    """Compare periodic first-dark returns (r_n = a) vs escaping dark returns (r_n = (2^n - 1)a).
    Excursion n >= 1 uses tension f_{n-1} satisfying 2 f_{n-1} r_n = 1 algebraically.
    Reference first-dark scales are f_ref = m^2 / pi and D_ref = pi / m.
    Exact nominal darkness and spike evaluation use exact integer/rational modular reduction
    (valid for arbitrarily large odd indices; float ratios f_prev_esc_over_fref = 1/idx and
    spike_delta = 1/idx represent non-underflowing binary64 schedules up to n <= 1020).
    """
    assert m > 0 and n_turns >= 1
    rows = []
    for n in range(1, n_turns + 1):
        idx = escaping_dark_index(n)
        assert idx % 2 == 1, "Escaping dark index 2^n - 1 must be odd for exact algebraic darkness"
        # Algebraic train relation: (f_{n-1}/f_ref) * (r_n/a) = (1/idx) * idx == 1 identically in Q
        f_ratio_exact = F(1, idx)
        assert f_ratio_exact * F(idx) == F(1)
        assert two_arm_intensity_dark_reduced(1, F(0)) == 0.0
        assert two_arm_intensity_dark_reduced(idx, F(0)) == 0.0
        rows.append({
            "turn": n,
            "esc_index": idx,
            "r_fix_over_a": 1,
            "r_esc_over_a": idx,
            "f_prev_fix_over_fref": 1.0,
            "f_prev_esc_over_fref": float(f_ratio_exact),
            "D_fix_over_Dref": 1,
            "D_esc_over_Dref": idx,
            "cum_time_fix_over_Dref": n,
            "cum_time_esc_over_Dref": (1 << (n + 1)) - 2 - n,
            "spike_delta": float(f_ratio_exact),
            "I_esc_at_spike": two_arm_intensity_dark_reduced(idx, f_ratio_exact),
            "I_fix_at_spike": two_arm_intensity_dark_reduced(1, f_ratio_exact),
        })
    return rows


def reversible_drift_exact(eps_denom: int = 4096, steps: int = 4096) -> dict[str, Any]:
    """Exact rational reversible multiplicative drift F(r, lam) = (r*lam, lam), I(r, lam) = (r, 1/lam)."""
    assert eps_denom >= 1 and steps >= 0
    lam = F(eps_denom + 1, eps_denom)
    inv_lam = F(eps_denom, eps_denom + 1)
    assert lam * inv_lam == 1
    gain_float = math.exp(steps * math.log1p(1.0 / eps_denom))
    gain_exact = lam ** steps
    return {
        "eps_denom": eps_denom,
        "steps": steps,
        "lam_str": f"{eps_denom + 1}/{eps_denom}",
        "gain_float": gain_float,
        "between_2_and_3": bool(F(2) < gain_exact < F(3)),
        "tension_ratio_float": 1.0 / gain_float,
    }


# 5. Microscopic ramp illustrations & surviving loopholes (Section 6)

def smooth_onset_rational(n: int, m: float = 1.0, f: float = 1.0) -> dict[str, Any]:
    """Illustrative smooth two-state real rotation near an empty sector, parameterized
    by z = t / X_max = 1 / n^2 with sin(theta) = 2z / (1 + z^2).
    Absorbed energy is m * sin^2(theta) vs linear target 2 f t = m z.
    Also evaluates the non-differentiable square-root amplitude sqrt(2 f t) numerically.
    """
    z = F(1, n * n)
    s_theta = 2 * z / (1 + z * z)
    c_theta = (1 - z * z) / (1 + z * z)
    assert s_theta * s_theta + c_theta * c_theta == 1
    ratio = (s_theta * s_theta) / z
    assert ratio <= 4 * z
    X_max = m / (2.0 * f)
    t_val = float(z) * X_max
    target = 2.0 * f * t_val
    sqrt_amp = math.sqrt(2.0 * f * t_val)
    sqrt_ratio_eval = (sqrt_amp * sqrt_amp) / target
    return {
        "n": n,
        "z_str": f"1/{n * n}",
        "z": float(z),
        "absorbed_over_target": float(ratio),
        "upper_bound_4z": float(4 * z),
        "sqrt_onset_ratio": sqrt_ratio_eval,
    }


def finite_hermitian_two_level_demo(t: float, m: float = 1.0, f: float = 1.0) -> dict[str, float]:
    """Illustrative matched two-level Hermitian evolution m * sin^2(pi t / D)
    compared against the exact triangular strip energy S(t) = 2 f min(t, D - t).
    """
    assert m > 0 and f > 0
    D = m / f
    S_exact = 2.0 * f * min(t, D - t) if 0.0 <= t <= D else 0.0
    S_analytic = m * (math.sin(math.pi * t / D) ** 2)
    return {
        "t_over_D": t / D,
        "S_exact": S_exact,
        "S_analytic": S_analytic,
        "abs_diff": abs(S_exact - S_analytic),
    }


def finite_hermitian_continuous_max_gap(m: float = 1.0) -> dict[str, float]:
    """Exact analytical continuous maximum of |2 min(x, 1 - x) - sin^2(pi x)| on x in [0, 1].
    By symmetry about x = 1/2 it suffices to maximize |2x - sin^2(pi x)| on [0, 1/2], where
    derivative 2 - pi * sin(2 pi x) = 0 gives x_* = arcsin(2/pi) / (2 pi).
    """
    assert m > 0
    x_star = math.asin(2.0 / math.pi) / (2.0 * math.pi)
    gap_unit = math.asin(2.0 / math.pi) / math.pi - 0.5 * (1.0 - math.sqrt(1.0 - 4.0 / (math.pi ** 2)))
    deriv = 2.0 - math.pi * math.sin(2.0 * math.pi * x_star)
    assert abs(deriv) < 1e-14
    direct = abs(2.0 * x_star - math.sin(math.pi * x_star) ** 2)
    assert math.isclose(gap_unit, direct, rel_tol=1e-14, abs_tol=1e-15)
    return {
        "x_star": x_star,
        "max_abs_diff_continuous": gap_unit * m,
    }


def nonsmooth_unitary_loophole(t: float, f: float = 1.0, D: float = 1.0) -> dict[str, float]:
    """Fixed continuous non-analytic scalar readout Phi(z) = (f D / pi) arccos(clip(Re z))
    evaluated on U(t) = exp(-2 pi i t / D) via the algebraically identical endpoint-stable form
    atan2(|Im z|, Re z) = arccos(Re z) for |z| = 1, reproducing 2 f min(t, D - t) across [0, D]
    including arbitrarily close to the endpoints t = 0 and t = D.
    """
    assert f > 0 and D > 0 and 0.0 <= t <= D
    theta = 2.0 * math.pi * (t / D)
    angle = math.atan2(abs(math.sin(theta)), math.cos(theta))
    phi = (f * D / math.pi) * angle
    target = 2.0 * f * min(t, D - t)
    assert math.isclose(phi, target, rel_tol=1e-12, abs_tol=1e-15 * f * D)
    return {"t": t, "phi": phi, "target": target}


def discrete_cyclic_shift_loophole(N: int = 8) -> list[dict[str, int]]:
    """Surviving discrete-tick loophole: cyclic shift on N = 2K modes of a half-filled step state."""
    assert N >= 2 and N % 2 == 0
    K = N // 2
    state = [1 if i < K else 0 for i in range(N)]
    target_region = [0 if i < K else 1 for i in range(N)]
    out = []
    for k in range(N + 1):
        shifted = [state[(i - k) % N] for i in range(N)]
        overlap = sum(shifted[i] * target_region[i] for i in range(N))
        expected = min(k, N - k)
        assert overlap == expected
        out.append({"tick": k, "overlap": overlap, "expected_triangle": expected})
    return out
