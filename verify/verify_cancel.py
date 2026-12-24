#!/usr/bin/env python3
"""
Exact, zero-dependency verification suite for the proof of the open idempotent
direct-summand cancellation case (dim A = 2, D = C*e, e^2 = e) of Conjecture 8
in Kaygorodov–Khudoyberdiyev–Yusupov (arXiv:2612.38449v1, Dec 23, 2026).

Uses ONLY Python standard library (`fractions.Fraction`, `itertools`).
Verifies:
  1. Exhaustive S_3-orbit partition of all 3^9 = 19,683 three-element magmas
     into exactly 3,330 isomorphism classes (matching Burnside's formula).
  2. Exact pure-Q linear system solve for Case 3 (character l = (1, 1, 1),
     e*g_j = g_j*e = e, sum(e_i) = 1) across ALL 3,330 orbits:
     - Exactly 62 decompositions;
     - 57 immediately admit a multiplicative basis from 2 projected generators;
     - Exactly 5 require a basis change (precisely the 5 order-3 quasigroups,
       all with e = (1/3, 1/3, 1/3)).
  3. Exact algebraic field verification of all 5 exceptional multiplicative bases:
     - Z_3 (3060-type) & 3269-type over Q;
     - 3007-type & 2677-type over Q[xi]/(xi^2 - xi + 1);
     - 2653-type over Q[d]/(27 d^6 + 54 d^4 + 27 d^2 + 1), including exact Bezout
       invertibility (-9 d^3 - 9 d)(6 d^3 + 6 d) + 2 P(d) = 2.
  4. Five Red-Beam planted-error calibration tests confirming the verifier
     immediately rejects every broken instance.
"""

from fractions import Fraction as F
import itertools


S3_PERMS = list(itertools.permutations((0, 1, 2)))


def canonical_magma(tbl):
    """Return lexicographically minimal S_3-relabelling of 9-tuple magma table."""
    best = None
    for p in S3_PERMS:
        inv = [0, 0, 0]
        for i, v in enumerate(p):
            inv[v] = i
        rel = tuple(inv[tbl[p[i] * 3 + p[j]]] for i in range(3) for j in range(3))
        if best is None or rel < best:
            best = rel
    return best


def enumerate_3330_orbits():
    """Exhaustively partition all 3^9 = 19,683 three-element magmas into S_3-orbits."""
    orbits = set()
    count = 0
    for tbl in itertools.product((0, 1, 2), repeat=9):
        count += 1
        orbits.add(canonical_magma(tbl))
    assert count == 3 ** 9 == 19683
    assert len(orbits) == 3330
    return sorted(orbits)


def solve_linear_exact(rows, rhs):
    """Solve M * x = rhs over Q for 3 unknowns x_0, x_1, x_2.
    Returns: None (inconsistent), ('unique', (x0, x1, x2)), or ('infinite', ...)."""
    aug = [[F(v) for v in row] + [F(b)] for row, b in zip(rows, rhs)]
    m = len(aug)
    piv_row = 0
    piv_cols = []
    for col in range(3):
        found = None
        for r in range(piv_row, m):
            if aug[r][col] != 0:
                found = r
                break
        if found is None:
            continue
        aug[piv_row], aug[found] = aug[found], aug[piv_row]
        pv = aug[piv_row][col]
        aug[piv_row] = [v / pv for v in aug[piv_row]]
        for r in range(m):
            if r != piv_row and aug[r][col] != 0:
                fac = aug[r][col]
                aug[r] = [aug[r][c] - fac * aug[piv_row][c] for c in range(4)]
        piv_cols.append(col)
        piv_row += 1
    for r in range(piv_row, m):
        if aug[r][3] != 0:
            return None
    if len(piv_cols) < 3:
        return ("infinite", aug)
    return ("unique", (aug[0][3], aug[1][3], aug[2][3]))


def find_central_idempotent_all_ones(tbl):
    """Find e = (a0, a1, a2) in C[S] with a0+a1+a2 = 1 and e*g_j = g_j*e = e for j=0,1,2."""
    rows = [[F(1), F(1), F(1)]]
    rhs = [F(1)]
    for j in range(3):
        # e * g_j = sum_i a_i g_{tbl[i, j]} == sum_k a_k g_k
        for k in range(3):
            row = [F(0), F(0), F(0)]
            for i in range(3):
                if tbl[i * 3 + j] == k:
                    row[i] += F(1)
            row[k] -= F(1)
            rows.append(row)
            rhs.append(F(0))
        # g_j * e = sum_i a_i g_{tbl[j, i]} == sum_k a_k g_k
        for k in range(3):
            row = [F(0), F(0), F(0)]
            for i in range(3):
                if tbl[j * 3 + i] == k:
                    row[i] += F(1)
            row[k] -= F(1)
            rows.append(row)
            rhs.append(F(0))
    return solve_linear_exact(rows, rhs)


def is_collinear_or_zero(v, u):
    """True iff v = s * u for some s in Q (with u != (0, 0))."""
    return v[0] * u[1] == v[1] * u[0]


def check_immediate_mb_from_generators(tbl, e):
    """Project a_i = g_i - e in ker(l) ~ Q^2 (coords (g_0 - e_0, g_1 - e_1)) and test
    whether some pair {a_p, a_q} is already a multiplicative basis of A."""
    # Represent vector v = (v0, v1, v2) in ker(l) (v0+v1+v2=0) by (v0, v1)
    a = [((F(1) if i == 0 else F(0)) - e[0], (F(1) if i == 1 else F(0)) - e[1]) for i in range(3)]
    for p, q in ((0, 1), (0, 2), (1, 2)):
        det = a[p][0] * a[q][1] - a[p][1] * a[q][0]
        if det == 0:
            continue
        ok = True
        for x in (p, q):
            for y in (p, q):
                prod = a[tbl[x * 3 + y]]
                if not (is_collinear_or_zero(prod, a[p]) or is_collinear_or_zero(prod, a[q])):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return (p, q)
    return None


# --- Exact polynomial arithmetic over Q[x] ---

def p_trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p if p else [F(0)]


def p_add(a, b):
    n = max(len(a), len(b))
    return p_trim([(a[i] if i < len(a) else F(0)) + (b[i] if i < len(b) else F(0)) for i in range(n)])


def p_sub(a, b):
    n = max(len(a), len(b))
    return p_trim([(a[i] if i < len(a) else F(0)) - (b[i] if i < len(b) else F(0)) for i in range(n)])


def p_scale(a, c):
    return p_trim([x * c for x in a])


def p_mul(a, b):
    res = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            res[i + j] += x * y
    return p_trim(res)


def p_mod(a, m):
    a, m = list(p_trim(a)), p_trim(m)
    dm = len(m) - 1
    lm = m[-1]
    while len(a) - 1 >= dm and a != [F(0)]:
        shift = len(a) - 1 - dm
        fac = a[-1] / lm
        for i in range(dm + 1):
            a[shift + i] -= fac * m[i]
        a = p_trim(a)
    return a


def alg2_mul_mod(table, u, v, modp):
    c11 = p_mod(p_mul(u[0], v[0]), modp)
    c12 = p_mod(p_mul(u[0], v[1]), modp)
    c21 = p_mod(p_mul(u[1], v[0]), modp)
    c22 = p_mod(p_mul(u[1], v[1]), modp)
    x = [F(0)]
    y = [F(0)]
    for coeff, (px, py) in [(c11, table[(0, 0)]), (c12, table[(0, 1)]),
                            (c21, table[(1, 0)]), (c22, table[(1, 1)])]:
        x = p_mod(p_add(x, p_mul(coeff, px)), modp)
        y = p_mod(p_add(y, p_mul(coeff, py)), modp)
    return (x, y)


def extract_2d_table_from_quasigroup(tbl, e):
    """Extract structure constants of A = ker(l) in basis {b1 = a0, b2 = a1} (with a2 = -b1 - b2)."""
    assert e == (F(1, 3), F(1, 3), F(1, 3))
    vecs = {0: ([F(1)], [F(0)]), 1: ([F(0)], [F(1)]), 2: ([F(-1)], [F(-1)])}
    return {(i, j): vecs[tbl[i * 3 + j]] for i in range(2) for j in range(2)}


def verify_quasigroup_mb(tbl, e, override=None):
    """Verify exact MB closure & invertibility for each of the 5 order-3 quasigroups."""
    table = extract_2d_table_from_quasigroup(tbl, e)

    if tbl == (0, 1, 2, 1, 2, 0, 2, 0, 1):  # Z_3 (3060-type)
        modp = [F(0), F(1)]  # d = 0 (pure Q)
        X = ([F(1)], [F(0)])
        Y = ([F(1)], [F(2)] if override != "3060" else [F(1)])
        det = p_mod(p_sub(p_mul(X[0], Y[1]), p_mul(X[1], Y[0])), modp)
        assert det == [F(2)]
        assert alg2_mul_mod(table, X, X, modp) == X
        assert alg2_mul_mod(table, X, Y, modp) == Y
        assert alg2_mul_mod(table, Y, X, modp) == Y
        assert alg2_mul_mod(table, Y, Y, modp) == (p_scale(X[0], F(-3)), p_scale(X[1], F(-3)))
        return "Z3 (3060-type)"

    if tbl == (0, 1, 2, 2, 0, 1, 1, 2, 0):  # 3007-type over Q[xi]/(xi^2 - xi + 1)
        modp = [F(1), F(-1), F(1)]
        U = ([F(0), F(1)], [F(1)])
        V = ([F(-1), F(1)], [F(-1)] if override != "3007" else [F(1)])
        two_xi_m1 = [F(-1), F(2)]
        det = p_mod(p_sub(p_mul(U[0], V[1]), p_mul(U[1], V[0])), modp)
        assert p_mod(p_mul(det, two_xi_m1), modp) == [F(3)]
        assert alg2_mul_mod(table, U, U, modp) == ([F(0)], [F(0)])
        assert alg2_mul_mod(table, U, V, modp) == (p_mod(p_mul(two_xi_m1, V[0]), modp),
                                                   p_mod(p_mul(two_xi_m1, V[1]), modp))
        assert alg2_mul_mod(table, V, U, modp) == (p_mod(p_mul(two_xi_m1, U[0]), modp),
                                                   p_mod(p_mul(two_xi_m1, U[1]), modp))
        assert alg2_mul_mod(table, V, V, modp) == ([F(0)], [F(0)])
        return "3007-type"

    if tbl == (0, 2, 1, 1, 0, 2, 2, 1, 0):  # 2677-type over Q[xi]/(xi^2 - xi + 1)
        modp = [F(1), F(-1), F(1)]
        U = ([F(-1), F(1)], [F(-1)])
        V = ([F(0), F(1)], [F(1)])
        two_xi_m1 = [F(-1), F(2)]
        det = p_mod(p_sub(p_mul(U[0], V[1]), p_mul(U[1], V[0])), modp)
        assert p_mod(p_mul(det, two_xi_m1), modp) == [F(-3)]
        assert alg2_mul_mod(table, U, U, modp) == ([F(0)], [F(0)])
        assert alg2_mul_mod(table, U, V, modp) == (p_mod(p_mul(two_xi_m1, U[0]), modp),
                                                   p_mod(p_mul(two_xi_m1, U[1]), modp))
        assert alg2_mul_mod(table, V, U, modp) == (p_mod(p_mul(two_xi_m1, V[0]), modp),
                                                   p_mod(p_mul(two_xi_m1, V[1]), modp))
        assert alg2_mul_mod(table, V, V, modp) == ([F(0)], [F(0)])
        return "2677-type"

    if tbl == (0, 2, 1, 2, 1, 0, 1, 0, 2):  # 3269-type over Q
        modp = [F(0), F(1)]
        X = ([F(1)], [F(0)])
        Y = ([F(1)], [F(2)])
        det = p_mod(p_sub(p_mul(X[0], Y[1]), p_mul(X[1], Y[0])), modp)
        assert det == [F(2)]
        assert alg2_mul_mod(table, X, X, modp) == X
        assert alg2_mul_mod(table, X, Y, modp) == (p_scale(Y[0], F(-1)), p_scale(Y[1], F(-1)))
        assert alg2_mul_mod(table, Y, X, modp) == (p_scale(Y[0], F(-1)), p_scale(Y[1], F(-1)))
        assert alg2_mul_mod(table, Y, Y, modp) == (p_scale(X[0], F(-3)), p_scale(X[1], F(-3)))
        return "3269-type"

    if tbl == (1, 0, 2, 0, 2, 1, 2, 1, 0):  # 2653-type over Q[d]/(27 d^6 + 54 d^4 + 27 d^2 + 1)
        modp = [F(1) if override != "2653_mod" else F(2), F(0), F(27), F(0), F(54), F(0), F(27)]
        X = ([F(0), F(0), F(11), F(0), F(30), F(0), F(18)],
             [F(0), F(0), F(31), F(0), F(69), F(0), F(36)])
        Y = ([F(0), F(6), F(0), F(15), F(0), F(9)], [F(0), F(1)])
        det = p_mod(p_sub(p_mul(X[0], Y[1]), p_mul(X[1], Y[0])), modp)
        assert det == [F(0), F(6), F(0), F(6)]
        # Exact Bezout invertibility: (-9 d^3 - 9 d) * det + 2 * modp == 2
        bez_u = [F(0), F(-9), F(0), F(-9)]
        assert p_add(p_mul(bez_u, det), p_scale(modp, F(2))) == [F(2)]
        assert alg2_mul_mod(table, X, X, modp) == (p_mod(X[0], modp), p_mod(X[1], modp))
        assert alg2_mul_mod(table, X, Y, modp) == (p_mod(p_scale(Y[0], F(-1)), modp),
                                                   p_mod(p_scale(Y[1], F(-1)), modp))
        assert alg2_mul_mod(table, Y, X, modp) == (p_mod(p_scale(Y[0], F(-1)), modp),
                                                   p_mod(p_scale(Y[1], F(-1)), modp))
        assert alg2_mul_mod(table, Y, Y, modp) == (p_mod(X[0], modp), p_mod(X[1], modp))
        return "2653-type"

    raise AssertionError(f"Unexpected non-immediate magma table: {tbl}")


def run_full_check(orbits, drop_one=False, corrupt_e=False, override=None, verbose=True):
    if drop_one:
        orbits = orbits[:-1]
    assert len(orbits) == 3330, f"Expected 3330 orbits, got {len(orbits)}"

    decomps = 0
    immediate = 0
    exceptional = []
    for tbl in orbits:
        sol = find_central_idempotent_all_ones(tbl)
        if sol is None:
            continue
        assert sol[0] == "unique", f"Infinite solution space for {tbl}"
        e = sol[1]
        if corrupt_e:
            e = (e[0] + F(1), e[1] - F(1), e[2])
        decomps += 1
        imm = check_immediate_mb_from_generators(tbl, e)
        if imm is not None:
            immediate += 1
        else:
            label = verify_quasigroup_mb(tbl, e, override=override)
            exceptional.append((tbl, label))

    assert decomps == 62, f"Expected 62 decompositions, got {decomps}"
    assert immediate == 57, f"Expected 57 immediate, got {immediate}"
    assert len(exceptional) == 5, f"Expected 5 exceptional, got {len(exceptional)}"
    if verbose:
        print(f"  [PASS] Partitioned all 19,683 magmas into {len(orbits)} S_3-orbits (Burnside exact)")
        print(f"  [PASS] Pure-Q linear solve (l = (1,1,1)): {decomps} decompositions ({immediate} immediate + {len(exceptional)} quasigroups)")
        for tbl, lbl in exceptional:
            print(f"         - Certified {lbl}: {tbl}")


def run_red_beam_calibration(orbits):
    """Five planted-error mutations: EVERY ONE must be rejected."""
    mutations = [
        ("RB1: drop 1 orbit from 3330 list", lambda: run_full_check(orbits, drop_one=True, verbose=False)),
        ("RB2: corrupt central idempotent e", lambda: run_full_check(orbits, corrupt_e=True, verbose=False)),
        ("RB3: corrupt Z_3 (3060-type) basis Y", lambda: run_full_check(orbits, override="3060", verbose=False)),
        ("RB4: corrupt 3007-type basis V", lambda: run_full_check(orbits, override="3007", verbose=False)),
        ("RB5: corrupt 2653-type modulus P(d)", lambda: run_full_check(orbits, override="2653_mod", verbose=False)),
    ]
    for label, fn in mutations:
        rejected = False
        try:
            fn()
        except AssertionError:
            rejected = True
        assert rejected, f"Red-beam mutation NOT caught: {label}"
    print(f"  [PASS] Red-Beam calibration: {len(mutations)}/{len(mutations)} planted-error mutations rejected")


def main():
    print("=" * 72)
    print("Kaygorodov–Khudoyberdiyev–Yusupov Conjecture 8 (dim A = 2, e^2 = e)")
    print("=" * 72)
    orbits = enumerate_3330_orbits()
    run_full_check(orbits, verbose=True)
    run_red_beam_calibration(orbits)
    print("=" * 72)
    print("ALL CHECKS PASSED.")
    print("=" * 72)


if __name__ == "__main__":
    main()
