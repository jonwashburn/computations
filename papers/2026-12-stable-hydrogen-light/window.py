"""Finite N=3 diagnostic for the two-mode hydrogen matrix in main.tex.

Everything here is restricted to the indicated orbital chain and photon caps.
The difference of two finite minima plus m is not an essential spectral edge.
"""

from decimal import Decimal as D, localcontext
from itertools import combinations, product
import json
import sys

sys.dont_write_bytecode = True
from physics import ASSUMED, BOUND, CALC, INVERSE_ALPHA, MASS, PI, moment, require

N = 3
SITES = tuple(range(-4, 6))
FILLED = frozenset((-4, -3, -2, -1, 2))
I0 = (FILLED, 0, 0, 0)
A0 = (FILLED | {0}, 0, 0, 0)
X = (FILLED | {1}, 0, 0, 0)
Y = (FILLED | {0}, 1, 0, 0)
Z = (FILLED | {0}, 0, 0, 1)
ZERO, ONE = D(0), D(1)
PREC = 56


def parameters():
    """All energies in eV. Store positive sites as differences from g."""
    require((MASS, INVERSE_ALPHA) == (511000, 137), "unexpected illustration")
    m, alpha = D(MASS), ONE/INVERSE_ALPHA
    gamma = {n: (n*n-alpha**2).sqrt() for n in range(1, 7)}
    beta = {n: alpha/(n+gamma[n]) for n in gamma}
    g = m*gamma[1]
    gap = {n: m*alpha**2*(1-ONE/(n*n))/(gamma[n]/n+gamma[1]) for n in gamma}
    k = gap[2]
    sigma = k*(alpha/(2*PI**2)).sqrt()
    w = k/(m*alpha)
    increments = {}
    energies = {}
    for j in SITES:
        n = -j if j < 0 else j+1
        if j in FILLED:
            # Hole cost plus the extra positive electron's g.
            increments[j] = g + m*(gamma[n]+2*alpha**2/gamma[n])/n
            energies[j] = -m*gamma[n]/n - 2*alpha*(m*alpha/n)/gamma[n]
        else:
            increments[j] = gap[n]
            energies[j] = m*gamma[n]/n
    angular = [ONE]
    for n in range(1, 6):
        angular.append(angular[-1]*(2*n)/(2*n+1))
    norms = {n: (1+beta[n]**2)*angular[n-1]*moment(2*gamma[n], D(2)/n)
             for n in gamma}

    def overlap(s, decay, n):
        # x=m alpha r. Term j includes the radial cosine moment but no angular factor.
        term = moment(s, decay)
        weight = angular[n]
        total = ZERO
        for j in range(20):
            if n == 0:
                weight = ONE/(2*j+1)+beta[1]**2/(2*j+3)
            total += term*weight
            term *= -(w/decay)**2*(s+2*j+1)*(s+2*j+2)/((2*j+1)*(2*j+2))
            # Integral of mu^(2j) (1-mu^2)^n over [0,1].
            weight *= D(2*j+1)/(2*j+2*n+3)
        require(abs(term) < abs(total)*D("1e-48"), "cosine moment tail")
        return total

    f = {n: overlap(gamma[n]+gamma[n+1], ONE/n+ONE/(n+1), n) /
         (norms[n]*norms[n+1]).sqrt() for n in range(1, 6)}
    c = {j: sigma*beta[abs(j)]*f[abs(j)] for j in (-3, -2, -1, 1, 4, 5)}
    c[0] = sigma*overlap(2*gamma[1], D(2), 0)/norms[1]
    c[2] = sigma*beta[2]*beta[3]*f[2]
    c[3] = sigma*f[3]
    require(all(0 < t <= sigma for t in c.values()), "current signs or sizes")
    return g, k, c, increments, energies


def axial(label):
    """Twice the axial angular momentum, relative to the filled reference."""
    occupied, p, u, b = label
    return 2*(sum(occupied)-sum(FILLED)+p-u+b) + len(occupied)-len(FILLED)


def labels(start):
    """Use the entire fixed-charge, fixed-J_z block. The receiver is present only for X."""
    require(start in (I0, A0, X), "unsupported preparation")
    target = axial(start)
    basis = []
    for sites in combinations(SITES, len(start[0])):
        occupied = frozenset(sites)
        for p, u, b in product(range(4), range(4), range(2 if start == X else 1)):
            label = occupied, p, u, b
            if axial(label) == target:
                basis.append(label)
    require(start in basis, "missing initial state")
    return basis


def zero_matrix(size):
    return [[ZERO]*size for _ in range(size)]


def matrix(start, basis, g, k, c, increments, energies):
    """Subtract 0, g or g+k. Generate each emission and absorption pair once."""
    number = {label: i for i, label in enumerate(basis)}
    h = zero_matrix(len(basis))
    root = [D(i).sqrt() for i in range(4)]
    charge = int(start != I0)
    offset = int(start == X)
    for i, (s, p, u, b) in enumerate(basis):
        def edge(target, value):
            require(target in number and value > 0, "missing target or wrong current sign")
            j = number[target]
            require(i != j and h[i][j] == 0, "duplicate transition")
            h[i][j] = h[j][i] = value

        # Avoid subtracting two rest energies when computing a resonant diagonal.
        h[i][i] = sum(increments[j] for j in sorted(s ^ FILLED)) + (p+u+b-offset)*k
        explicit = (sum(energies[j] for j in sorted(s-FILLED))
                    - sum(energies[j] for j in sorted(FILLED-s))
                    + (p+u+b)*k - (charge*g+offset*k))
        require(abs(explicit-h[i][i]) < D("1e-39"), "reference subtraction")
        for j in SITES[1:]:
            if j in s and j-1 not in s and p < N:
                edge(((s-{j}) | {j-1}, p+1, u, b), c[j]*root[p+1])
            if j-1 in s and j not in s and u < N:
                edge(((s-{j-1}) | {j}, p, u+1, b), c[j]*root[u+1])
        if start == X and not b and p:
            edge((s, p-1, u, 1), c[1]*root[p])
    # Inspect pairs independently using their occupation differences and conserved J_z.
    for i, (s, p, u, b) in enumerate(basis):
        for j in range(i):
            t, v, w, d = basis[j]
            expected = ZERO
            difference = s ^ t
            if not difference and u == w and b != d and p+b == v+d:
                expected = c[1]*root[max(p, v)]
            if len(difference) == 2 and max(difference)-min(difference) == 1:
                if b == d and abs(p-v)+abs(u-w) == 1:
                    expected = c[max(difference)]*root[max(p, v) if p != v else max(u, w)]
            require(h[i][j] == h[j][i] == expected, "independent adjacency mismatch")
    i = number[start]
    require(h[i][i] == 0, "initial energy")
    if start == X:
        x, y, z = (number[label] for label in (X, Y, Z))
        require(h[y][y] == h[z][z] == h[x][z] == 0 and h[x][y] == h[y][z] == c[1],
                "resonant matrix")
    return h


def dot(a, b):
    return sum((x*y for x, y in zip(a, b)), ZERO)


def matvec(h, v):
    return [dot(row, v) for row in h]


def identity(n):
    return [[ONE if i == j else ZERO for i in range(n)] for j in range(n)]


def jacobi(h):
    """Symmetric cyclic Jacobi rotations. Return eigenvectors as rows."""
    n = len(h)
    a, vectors = [row[:] for row in h], identity(n)
    threshold = D("1e-32")
    for sweep in range(40):
        active = False
        for p in range(n):
            for q in range(p+1, n):
                pivot = a[p][q]
                if abs(pivot) <= threshold:
                    continue
                active = True
                tau = (a[q][q]-a[p][p])/(2*pivot)
                t = (ONE if tau >= 0 else -ONE)/(abs(tau)+(1+tau*tau).sqrt())
                c = ONE/(1+t*t).sqrt()
                s = t*c
                a[p][p] -= t*pivot
                a[q][q] += t*pivot
                a[p][q] = a[q][p] = ZERO
                for r in range(n):
                    if r != p and r != q:
                        x, y = a[p][r], a[q][r]
                        if x or y:
                            a[p][r] = a[r][p] = c*x-s*y
                            a[q][r] = a[r][q] = s*x+c*y
                    x, y = vectors[p][r], vectors[q][r]
                    if x or y:
                        vectors[p][r], vectors[q][r] = c*x-s*y, s*x+c*y
        if not active:
            break
    else:
        raise ValueError("Jacobi iteration did not converge")
    values = [row[i] for i, row in enumerate(a)]
    residual = sum((r-lam*x)**2 for lam, v in zip(values, vectors)
                   for r, x in zip(matvec(h, v), v)).sqrt()
    gram = sum((dot(v, w)-int(i == j))**2 for i, v in enumerate(vectors)
               for j, w in enumerate(vectors)).sqrt()
    require(residual < D("1e-27") and gram < D("1e-40"), "Jacobi residual or orthogonality")
    return values, vectors, residual, gram, sweep


def phase(angle):
    """Real and imaginary parts of exp(-i angle)."""
    x = angle % (2*PI)
    if x > PI:
        x -= 2*PI
    elif x < -PI:
        x += 2*PI
    even, odd = ONE, -x
    real, imag = even, odd
    for j in range(1, 54):
        even *= -x*x/((2*j-1)*(2*j))
        odd *= -x*x/((2*j)*(2*j+1))
        real += even
        imag += odd
        if max(abs(even), abs(odd)) < D("1e-51"):
            return real, imag
    raise ValueError("unresolved scalar phase")


def propagate(values, vectors, initial, time):
    factors = [phase(lam*time) for lam in values]
    return tuple(matvec(zip(*vectors), [v[initial]*f[part] for v, f in zip(vectors, factors)])
                 for part in (0, 1))


def symmetric_product(a, b, factor):
    """Only called for commuting real symmetric matrices."""
    result = zero_matrix(len(a))
    for i, row in enumerate(a):
        for j in range(i+1):
            result[i][j] = result[j][i] = dot(row, b[j])*factor
    return result


def double_angle(h, initial, time):
    """Independent exp(-iHt) action via Taylor series and repeated doubling.

    Compute the full matrix cos(Ht) but only the column -sin(Ht)|x> needed
    here.  The recursion has no eigenvalues, eigenvectors or scalar phases.
    """
    norm = max(sum(map(abs, row)) for row in h)*time
    steps = 0
    while norm > ONE/64:
        norm /= 2
        steps += 1
    require(1 <= steps <= 64, "unexpected matrix scale")
    scale = time/(2**steps)
    small = [[x*scale for x in row] for row in h]
    square = symmetric_product(small, small, ONE)
    n = len(h)
    even, cosine = identity(n), identity(n)
    odd = [-row[initial] for row in small]
    imag = odd[:]
    for j in range(1, 13):
        even = symmetric_product(even, square, -ONE/((2*j-1)*2*j))
        odd = [-x/(2*j*(2*j+1)) for x in matvec(square, odd)]
        for i in range(n):
            cosine[i] = [x+y for x, y in zip(cosine[i], even[i])]
            imag[i] += odd[i]
    require(max(max(map(abs, row)) for row in even+[odd]) < D("1e-54"),
            "unresolved Taylor series")
    states = []
    for step in range(1, steps+1):
        imag = [2*x for x in matvec(cosine, imag)]
        cosine = symmetric_product(cosine, cosine, 2)
        for i in range(n):
            cosine[i][i] -= 1
        if step >= steps-1:
            states.append(([row[initial] for row in cosine], imag))
    return states, steps


def distance(x, y):
    return sum((a-b)**2 for v, w in zip(x, y) for a, b in zip(v, w)).sqrt()


def switch_work(h, basis, state):
    """Mean work in eV. The initial ready state contributes zero."""
    real, imag = state
    return -2*sum(h[i][j]*(real[i]*real[j]+imag[i]*imag[j])
                  for i in range(len(h)) for j in range(i)
                  if h[i][j] and basis[i][3] != basis[j][3])


def observations(h, basis, state, k):
    real, imag = state
    prob = [a*a+b*b for a, b in zip(real, imag)]
    norm_error = abs(sum(prob)-1)
    energy_error = abs(sum(dot(v, matvec(h, v)) for v in state))
    # Evaluate the disconnected generator directly, retaining all matter edges.
    # The initial energy g+k was subtracted from both generators.
    off = sum(h[i][i]*p for i, p in enumerate(prob))
    off += 2*sum(h[i][j]*(real[i]*real[j]+imag[i]*imag[j])
                 for i in range(len(h)) for j in range(i)
                 if h[i][j] and basis[i][3] == basis[j][3])
    work = switch_work(h, basis, state)
    require(norm_error < D("1e-17") and energy_error < D("1e-15")
            and abs(work-off)/k < D("1e-17"), "norm, energy or work mismatch")
    click = sum(p for p, label in zip(prob, basis) if label[3])
    events = {"P_x": prob[basis.index(X)], "P_y": prob[basis.index(Y)],
              "P_z": prob[basis.index(Z)], "P_receiver": click,
              "P_receiver_except_z": click-prob[basis.index(Z)],
              "P_forward_nonempty": sum(p for p, label in zip(prob, basis) if label[1]),
              "P_reverse_nonempty": sum(p for p, label in zip(prob, basis) if label[2]),
              "P_any_hole": sum(p for p, label in zip(prob, basis) if not FILLED <= label[0]),
              "W_over_k": work/k, "net_over_k": click-work/k}
    require(abs(work) <= k/2000, "work bound")
    errors = {"norm_squared_error": norm_error, "connected_energy_error_eV": energy_error,
              "work_difference_over_k": abs(work-off)/k}
    return events, errors


def compare_events(first, second):
    return max(abs(x-second[key]) for key, x in first.items())


def solve(start, args):
    basis = labels(start)
    h = matrix(start, basis, *args)
    values, vectors, residual, gram, sweeps = jacobi(h)
    info = {"dimension": len(h), "twice_Jz": axial(start),
            "undirected_edges": sum(bool(y) for i, row in enumerate(h) for y in row[:i]),
            "maximum_holes": max(len(FILLED-label[0]) for label in basis),
            "jacobi_sweeps": sweeps, "eigen_residual_F_eV": residual,
            "orthogonality_error_F": gram}
    return basis, h, values, vectors, info


def binding(args):
    g, k, c, _, _ = args
    eta = 180*k / INVERSE_ALPHA**3
    shifts, blocks = [], {}
    for start, name in ((I0, "ion"), (A0, "atom")):
        _, _, values, _, info = solve(start, args)
        ground = min(values)
        require(-eta <= ground <= 0, name+" minimum bound")
        shifts.append(ground)
        blocks[name] = info
    # Outside these blocks the diagonal is at least G+k. At most two
    # photon moves per bond, each bounded by sqrt(3)*max(c), without receiver.
    margin = k-2*(len(SITES)-1)*D(N).sqrt()*max(c.values())
    require(margin > 0, "complementary blocks not excluded")
    shift = shifts[0]-shifts[1]
    require(abs(shift) <= eta, "finite binding comparison")
    return {"I3_eV": shifts[0], "A3_minus_g_eV": shifts[1],
            "B3_eV": MASS-g+shift, "B3_minus_bare_eV": shift,
            "other_Jz_lower_margin_eV": margin}, blocks


def diagnostic(spinor_links=None):
    """Compute the N=3 example. Optional spinor links repeat the matrix calculation."""
    with localcontext() as ctx:
        ctx.prec = PREC
        args = parameters()
        g, k, c, increments, energies = args
        time = PI/(D(2).sqrt()*c[1])
        minima, blocks = binding(args)
        basis, h, values, vectors, blocks["connected"] = solve(X, args)
        require([v["dimension"] for v in blocks.values()] == [39, 24, 62],
                "unexpected block dimensions")
        initial = basis.index(X)
        alternate, steps = double_angle(h, initial, time)
        events, errors = {}, {}
        times = {"T_over_2": time/2, "T": time}
        for (key, t), trial in zip(times.items(), alternate):
            state = propagate(values, vectors, initial, t)
            obs, err = observations(h, basis, state, k)
            independent, _ = observations(h, basis, trial, k)
            err["alternate_state_distance"] = distance(trial, state)
            err["alternate_max_event_difference"] = compare_events(obs, independent)
            require(max(err.values()) < D("1e-15"), "independent evolution mismatch")
            events[key] = obs
            errors[key] = err
        require(events["T_over_2"]["P_y"] >= ONE/4 and events["T"]["P_z"] >= ONE/4
                and events["T"]["net_over_k"] >= D(499)/2000, "transfer bounds")
        result = {"blocks": blocks, "binding": minima, "events": events, "errors": errors,
                  "T_per_eV": time, "k_eV": k, "a_eV": c[1], "doublings": steps,
                  "links_eV": {str(j): c[j] for j in sorted(c)}}
        if spinor_links is not None:
            require(set(spinor_links) == set(c), "missing spinor link")
            independent = {j: D(str(x)) for j, x in spinor_links.items()}
            require(all(v.is_finite() and v > 0 for v in independent.values()),
                    "spinor sign or magnitude")
            relative = max(abs(independent[j]/c[j]-1) for j in c)
            require(relative < D("1e-10"), "spinor quadrature mismatch")
            trial_args = (g, k, independent, increments, energies)
            second, _ = binding(trial_args)
            disagreement = abs(second["B3_eV"]-minima["B3_eV"])
            require(disagreement < D("1e-13"), "spinor binding mismatch")
            _, other, vals, vecs, _ = solve(X, trial_args)
            checks = {"max_relative_link_difference": relative,
                      "binding_difference_eV": disagreement}
            for key, t in times.items():
                # The independently evaluated c_1 fixes both coupling and exposure.
                state = propagate(vals, vecs, initial, t*c[1]/independent[1])
                obs, _ = observations(other, basis, state, k)
                delta = compare_events(events[key], obs)
                require(delta < D("1e-10"), "spinor propagation mismatch")
                checks[key+"_max_event_difference"] = delta
            result["spinor_comparison"] = checks
        report = {ASSUMED: {"m_eV": MASS, "inverse_alpha": INVERSE_ALPHA, "N": N},
                  BOUND: {"eta_eV": 180*k/INVERSE_ALPHA**3,
                          "P_y_half_lower": 0.25, "P_z_final_lower": 0.25,
                          "abs_W_over_k_upper": 1/2000, "net_final_over_k_lower": 499/2000},
                  CALC: result}
        return json.loads(json.dumps(report, default=float, allow_nan=False))


if __name__ == "__main__":
    from spinor import links
    print(json.dumps(diagnostic(links(fine=True)), sort_keys=True, indent=2))

