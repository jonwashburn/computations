"""Finite calculations accompanying the four papers. Exact rationals unless stated."""
from fractions import Fraction as F
from itertools import product, permutations
from math import prod, comb
from angles import grid, spin_identity, require, MAXIMAL


def determinant(a):
    n = len(a)
    def term(p):
        inv = sum(p[i] > p[j] for i in range(n) for j in range(i+1, n))
        return (-1)**inv * prod(a[i][j] for i, j in enumerate(p))
    return sum(term(p) for p in permutations(range(n)))


def observer(d, t):
    d, t = F(d), F(t)
    require(d > 0, "observer needs positive Doppler factor")
    u = [((1+t*t)/d+d)/2, ((1+t*t)/d-d)/2, t, F(0)]
    require(u[0]**2 - sum(v*v for v in u[1:]) == 1 and u[0] > 0, "observer")
    label = [[F(i == j) - (i == 0)*u[j+1]/u[0] for j in range(3)] for i in range(3)]
    spatial = [[F(i == j) - u[i+1]*u[j+1]/u[0]**2
                for j in range(3)] for i in range(3)]
    count = determinant(label)*u[0]
    require(determinant(spatial)*u[0]**2 == 1, "volume")
    require(count == u[0]-u[1] == d, "energy and density factors disagree")
    return [d, t, u[0], u[1], count, d*count]


def beam():
    rows = [observer(d,t) for d in (F(1,2), 1, 2) for t in (0, 1, -1)]
    # Coordinates X11,X22,X33,X12,X13,X23 of the two diagonal and three shear modes.
    z = [[1,-1,0,0,0,0], [0,1,-1,0,0,0], [0,0,0,1,0,0],
         [0,0,0,0,1,0], [0,0,0,0,0,1]]
    require(all(sum(row[:3]) == 0 for row in z), "trace freedom")
    require(determinant([row[:2]+row[3:] for row in z]) != 0, "rank")
    # For a diagonal metric on the bivector basis compare each coefficient.
    signs = [1,-1,-1,-1]
    for i in range(4):
        for j in range(i+1,4):
            ric00 = signs[j] if i == 0 else 0
            scalar = 2*signs[i]*signs[j]
            require(ric00 - F(scalar,2) == -(i > 0), "spatial sign")
    # Direct contraction of -(ell wedge b) tensor (ell wedge b).
    ell, b = [1,-1,0,0], [0,0,1,0]
    form = [[l*bb-bb0*ll for ll,bb in zip(ell,b)] for l,bb0 in zip(ell,b)]
    for i,j,k,l in product(range(4),repeat=4):
        require(form[i][j]*form[k][l] + form[i][k]*form[l][j] +
                form[i][l]*form[j][k] == 0, "cyclic identity")
    ric = [[-sum(signs[k]*form[k][i]*form[k][j] for k in range(4))
            for j in range(4)] for i in range(4)]
    require(all(ric[i][j] == ell[i]*ell[j] for i,j in product(range(4),repeat=2)),
            "beam example")
    scalar = sum(signs[i]*ric[i][i] for i in range(4))
    require(scalar == 0, "null trace")
    branches = []
    for d,t,u0,u1,_,density in rows:
        u = [u0,u1,t,0]
        q = sum(u[i]*u[j]*ric[i][j] for i,j in product(range(4),repeat=2))-F(scalar,2)
        require(q == density, "curvature contraction")
        if t == 0:
            branches.append([density,q,-q])
    return {
        "observers": (["d","transverse","u0","u1","count_per_volume","density"],rows),
        "traffic": (["d","pulses","pulse_energy","density"],
                    [[u[0],int(8*u[4]),u[0],u[5]] for u in (rows[3],rows[0])]),
        "tidal": (["X11","X22","X33","X12","X13","X23"],z),
        "branches": (["z","q_plus","q_minus"], branches),
    }


def spectrum(state, observed):
    """Schmidt probabilities for the two-qubit examples via bipartite support.

    All nonzero basis amplitudes of these examples are equal and positive.
    Each connected component must be a complete rectangle, hence rank one.
    """
    idx = set(observed)
    require(idx <= set(range(4)), "unknown output")
    pairs = {(tuple(x[i] for i in range(4) if i in idx),
              tuple(x[i] for i in range(4) if i not in idx)) for x in state}
    require(len(pairs) == len(state), "basis collision")
    probs = []
    while pairs:
        a,b = next(iter(pairs))
        left, right = {a},{b}
        for _ in range(len(pairs)):
            left.update(x for x,y in pairs if y in right)
            right.update(y for x,y in pairs if x in left)
        rect = set(product(left,right))
        require(rect <= pairs, "component not rank one")
        probs.append(F(len(rect),len(state)))
        pairs -= rect
    require(sum(probs) == 1, "spectrum not normalized")
    return sorted(probs)


def entropy(probs):
    require(all(p > 0 and p.numerator == 1 and
                p.denominator.bit_count() == 1 for p in probs), "need dyadic reciprocals")
    return sum(p*(p.denominator.bit_length()-1) for p in probs)


def outputs(messages):
    state = []
    for message in messages:
        for path in product(range(2), repeat=2):
            ports = ["v"] * 4
            for i, p in enumerate(path):
                ports[i + 2*p] = str(message[i])
            state.append(ports)
    return state


def survival(ts):
    require(all(F(0) <= x <= 1 for x in ts), "transmission out of range")
    return prod((1-F(x) for x in ts), start=F(1))


def dephase(rho):
    """Average rho with Z rho Z for one rail qubit."""
    signs = (1,-1)
    return [[(rho[i][j]+signs[i]*rho[i][j]*signs[j])/F(2)
             for j in range(2)] for i in range(2)]


def bell_cut(k):
    """Subset formula for a Bell pair, with the two early ports first."""
    complete = max(0,k-2)
    active = min(k,4-k)
    # A subset of a Bell pair has entropy one exactly when it is a singleton.
    total = sum(comb(active,r) for r in range(active+1) if complete+r==1)
    return active+F(total,2**active)


def block_loss(n, r):
    require(type(n) is int and n > 0 and 0 <= r <= 1, "block domain")
    r = F(r)
    loss = 1-(1-r)**n
    require(n*r/(1+n*r) <= loss <= n*r, "block loss")
    return loss


def radiation():
    # Tensor product of two balanced Hadamard-like temporal rotations.
    col = list(product((0,1), repeat=2))
    temporal = [[F((-1)**sum(i*(1-j) for i,j in zip(src,dest)), 2)
                 for src in col] for dest in col]
    for i,j in product(range(4),repeat=2):
        require(sum(row[i]*row[j] for row in temporal) == (i==j), "inverse")
    product_input = outputs([(0,1)])
    superposition = outputs([(0,0),(1,0)])
    fixed = outputs([(0,0)])
    bell = outputs([(0,0),(1,1)])
    rows = []
    for k in range(5):
        early = list(range(k))
        paired = [0,2,1,3][:k]
        p = spectrum(product_input,early)
        require(p == spectrum(fixed,early), "hidden memory example")
        require(p == spectrum(superposition,early), "superposed product")
        q = min(k,4-k)
        require(p == [F(1,2**q)]*2**q, "cut count")
        value = entropy(spectrum(bell,early))
        require(value==bell_cut(k), "Bell pair subset formula")
        rows.append([k, entropy(p), entropy(spectrum(product_input,paired)),value])
    # Entropies of R, O, RO after decoding: Bell pairs with O vs R maximally
    # mixed and an independent fixed pure O. Reference dimension is 2**2.
    h = entropy([F(1,len(col)) for _ in col])
    mi = [[method,r,o,joint,r+o-joint] for method,r,o,joint in
          (("transfer",h,h,0),("swap",h,0,h))]
    for s in (-1,1):
        vector = (1,s)
        rho = [[F(i*j,2) for i in vector] for j in vector]
        require(dephase(rho) == [[F(1,2),0],[0,F(1,2)]], "dephasing")
    tails = []
    for k in range(1,9):
        r = survival([F(1,(j+2)**2) for j in range(k)])
        require(r == F(k+2,2*(k+1)), "survivor")
        dilute = F(1,k*k)
        tails.append([k,r,block_loss(k,r),dilute,block_loss(k,dilute)])
    return {"schedules": (["k","product_early","product_paired","Bell_early"],rows),
            "reference": (["process","R","O","RO","mutual_information"],mi),
            "loss": (["contacts_and_block_size","residual","any_loss",
                      "small_residual","any_loss_small_residual"],tails)}


def heat(v,w,r,s,p):
    v,w,r,s,p = map(F,(v,w,r,s,p))
    require(v > 0 and w > 0, "nonpositive volume")
    return r+p, s*w-r*v+p*(w-v)


def mul(a,b):
    """Exact multiplication in Q(sqrt(3))."""
    x,y = a
    z,w = b
    return (x*z+3*y*w,x*w+y*z)


def bias_budget(ratios, threshold, allowance):
    """Work with exp(delta) and exp((epsilon_w+epsilon_c)/(4G))."""
    r = F(threshold)
    require(r > 1 and allowance >= 1 and len(ratios) > 0, "budget domain")
    xs = list(map(F,ratios))
    require(min(xs) > 0, "positive amplitudes")
    k = sum(x >= r or x <= 1/r for x in xs)
    excess = prod((x + 1/x)/2 for x in xs)
    floor = ((r + 1/r)/2)**k
    require(excess >= floor, "bias inequality")
    return k, excess, excess <= allowance


def patch(m, slot_area, g_log2):
    """Return area entropy in bits. The third input is G times ln 2."""
    require(m > 0 and slot_area > 0 and g_log2 > 0, "positive patch data")
    return F(m*slot_area)/(4*g_log2)


def area():
    odds = []
    for x, inv, t in [((1,0),(1,0),(F(1,2),0)),
                      ((F(1,2),0),(2,0),(F(1,5),0)),
                      ((2,-1),(2,1),(F(1,2),F(-1,4)))]:
        require(mul(x,inv) == (1,0), "reciprocal")
        square = mul(x,x)
        require(mul(t,(1+square[0],square[1])) == square, "odds")
        require(x[1]+inv[1] == 0, "irrational price")
        j = F(x[0]+inv[0],2)-1
        require(j >= 0 and (j==0) == (t==(F(1,2),0)), "cost sign")
        odds.append([*t,*x,j,2*(1+j)])
    hp = []
    for shift in (0,2):
        row = [2,3,4+shift,5+shift,1-shift]
        u,q = heat(*row)
        require(u==5 and q==8, "vacuum shift")
        hp.append([*row,u,q])
    slots = 2
    scales = []
    for a,g_log2 in ((4,1),(8,2)):
        bits = patch(slots,a,g_log2)
        require(bits == slots, "capacity at saturation")
        scales.append([F(a,4),g_log2,slots,2**slots,bits])
    band = []
    for k in range(9):
        xs = [F(1,2)]*k + [1]*(8-k)
        allowance = F(5,4)**k
        n,excess,fits = bias_budget(xs,2,allowance)
        require(fits and n == k and excess == allowance, "sharp bias bound")
        if k:
            require(not bias_budget(xs,2,(1+allowance)/2)[2],"insufficient budget")
        band.append([n,excess])
    return {"heat": (["V0","V1","rho0","rho1","P0","u0","Q0"],hp),
            "slots": (["relative_area","relative_G","count","states","entropy_in_ln2"],scales),
            "odds": (["t_real","t_sqrt3","x_real","x_sqrt3","J","exp_w"],odds),
            "band": (["biased_slots","exp_min_D_at_delta_ln2"],band)}


def calculate():
    spin_identity()
    samples, condition, matrix = grid()
    tables = {**beam(), **radiation(), **area()}
    tables["cut"] = (["r","y","c","pure_cut"],samples)
    tables["matrix"] = (["n0","n1/2","n1","n3/2"],matrix)
    tables["condition"] = (["strict_lower","strict_upper"],[[condition,condition+1]])
    tables["binomial"] = (["k","weight"],[[i,comb(8,i)] for i in range(9)])
    require(tuple(row[1] for row in tables["binomial"][1][1:5][::-1]) == MAXIMAL, "weights")
    return tables
