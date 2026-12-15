#!/usr/bin/env python3
"""Re-derives the stem figures for Lentane, the Ossiri's world
(story-bible/species-design.md, The Ossiri, of Lentane: Figures;
story-bible/ecology-design.md, Lentane).

LOCAL AUTHORING TOOL - not part of the build, not run by `npm test`, not
touched by CI, never a gate. Standard library only.

    python scripts/lentane-stem.py            # the figures of record
    python scripts/lentane-stem.py --selftest # the method against four closed forms and a tip-mass formula

What it works out, for a stem that tapers evenly from its foot to the base of
its crown, standing in Lentane's gravity:

  1. how thick a stem the ruled body can hold (the line round a stem);
  2. how high on the stem that thickness is reached;
  3. how far the stem is from bowing under its own weight, its crown and the
     people on it (the factor by which gravity would have to grow);
  4. how slowly it swings, bare and loaded;
  5. how far a landing swings it.

Method: Rayleigh-Ritz on an Euler-Bernoulli cantilever, clamped at the foot.
The trial shapes are x^2 T_k(2x - 1), x = z/H, T_k the Chebyshev polynomials,
so each is zero with zero slope at the foot. With y = sum a_k phi_k:

    K_ij = integral E I(z) phi_i'' phi_j'' dz           bending stiffness
    G_ij = integral N(z) phi_i' phi_j' dz               the weight carried above z
    M_ij = integral rho A(z) phi_i phi_j dz + sum m phi_i(z_m) phi_j(z_m)

    N(z) = g * (stem mass above z + every carried mass at or above z)

    swing:   (K - G) a = w^2 M a,   period = 2 pi / w   (lowest w)
    bowing:  K a = f G a,           f = the gravity factor (lowest f);
             the stem stands while f > 1

A Ritz frequency is an upper bound, so a period printed here is at most a
shade short. The self-test shows the size of that: under 0.1 per cent on the
four closed forms. Its fifth check, a tip mass on a uniform stem, differs by
0.2 per cent because the formula it is compared with is itself approximate.
"""
import math
import sys

G_EARTH = 9.807
G_LENTANE = 5.84          # m/s^2, species-design.md Figures (0.30 Earth masses, 0.71 radii)
E_STEM = 1.0e10           # Pa, the wood-like stiffness the section already uses
RHO_STEM = 600.0          # kg/m^3, likewise
BODY = 45.0               # kg, a grown person (species-design.md, Size)
FORE_BODY = 0.90          # m
LINE_MAX = 1.5 * FORE_BODY  # m: "not more than half as long again as the fore-body"
LINE_THICK = 0.15         # m, assumed; the blockout built 0.14
GAP = 0.15                # m of clear air between fore-body and stem (the blockout)
N_BASIS = 9
N_QUAD = 4000             # Simpson panels


def cheb_basis(n):
    """Coefficient lists (lowest power first, in x = z/H) of x^2 T_k(2x - 1)."""
    t_prev, t_cur = [1.0], [-1.0, 2.0]
    out = []
    for k in range(n):
        t = t_prev if k == 0 else t_cur
        out.append([0.0, 0.0] + t)
        if k >= 1:
            nxt = [0.0] * (len(t_cur) + 1)
            for i, c in enumerate(t_cur):          # 2 (2x - 1) T_k
                nxt[i] -= 2.0 * c
                nxt[i + 1] += 4.0 * c
            for i, c in enumerate(t_prev):
                nxt[i] -= c
            t_prev, t_cur = t_cur, nxt
    return out


def deriv(c):
    return [i * c[i] for i in range(1, len(c))] or [0.0]


def horner(c, x):
    s = 0.0
    for a in reversed(c):
        s = s * x + a
    return s


def solve(a, b):
    """Gaussian elimination with partial pivoting; a is n x n, b a vector."""
    n = len(b)
    m = [row[:] + [b[i]] for i, row in enumerate(a)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(m[r][c]))
        m[c], m[p] = m[p], m[c]
        for r in range(c + 1, n):
            f = m[r][c] / m[c][c]
            for k in range(c, n + 1):
                m[r][k] -= f * m[c][k]
    x = [0.0] * n
    for r in range(n - 1, -1, -1):
        x[r] = (m[r][n] - sum(m[r][k] * x[k] for k in range(r + 1, n))) / m[r][r]
    return x


def matvec(a, x):
    return [sum(r[k] * x[k] for k in range(len(x))) for r in a]


def dot(x, y):
    return sum(p * q for p, q in zip(x, y))


class Stem:
    """A solid round stem tapering evenly from d_foot to d_top over height h.

    carried: list of (mass in kg, height in m) for the crown and any people.
    """

    def __init__(self, d_foot, d_top, h, carried=(), g=G_LENTANE, e=E_STEM, rho=RHO_STEM):
        self.rf, self.rt, self.h = d_foot / 2.0, d_top / 2.0, float(h)
        self.carried, self.g, self.e, self.rho = list(carried), g, e, rho
        self._build()

    def radius(self, x):
        return self.rf + (self.rt - self.rf) * x

    def height_at(self, d):
        """Height at which the stem has thinned to thickness d."""
        return self.h * (2 * self.rf - d) / (2 * self.rf - 2 * self.rt)

    def _build(self):
        h, n = self.h, N_BASIS
        phi = cheb_basis(n)
        d1 = [deriv(c) for c in phi]
        d2 = [deriv(c) for c in d1]
        nq = N_QUAD
        xs = [i / nq for i in range(nq + 1)]
        wts = [(1 if i in (0, nq) else 4 if i % 2 else 2) / (3.0 * nq) for i in range(nq + 1)]
        area = [math.pi * self.radius(x) ** 2 for x in xs]
        inertia = [math.pi * self.radius(x) ** 4 / 4.0 for x in xs]
        # stem mass above each point, by the closed form for a cone frustum
        def mass_above(x):
            r0, r1 = self.radius(x), self.rt
            return self.rho * math.pi * (1 - x) * h * (r0 * r0 + r0 * r1 + r1 * r1) / 3.0
        axial = [self.g * (mass_above(x) + sum(m for m, z in self.carried if z >= x * h - 1e-9))
                 for x in xs]
        K = [[0.0] * n for _ in range(n)]
        Gm = [[0.0] * n for _ in range(n)]
        M = [[0.0] * n for _ in range(n)]
        v0 = [[horner(c, x) for x in xs] for c in phi]
        v1 = [[horner(c, x) for x in xs] for c in d1]
        v2 = [[horner(c, x) for x in xs] for c in d2]
        for i in range(n):
            for j in range(i, n):
                k = g_ = m = 0.0
                for q in range(nq + 1):
                    w = wts[q]
                    k += w * inertia[q] * v2[i][q] * v2[j][q]
                    g_ += w * axial[q] * v1[i][q] * v1[j][q]
                    m += w * area[q] * v0[i][q] * v0[j][q]
                K[i][j] = K[j][i] = self.e * k / h ** 3      # d2/dz2 = (1/h^2) d2/dx2, dz = h dx
                Gm[i][j] = Gm[j][i] = g_ / h
                M[i][j] = M[j][i] = self.rho * m * h
        for mass, z in self.carried:
            pv = [horner(c, z / h) for c in phi]
            for i in range(n):
                for j in range(n):
                    M[i][j] += mass * pv[i] * pv[j]
        self.phi, self.K, self.G, self.M = phi, K, Gm, M

    def _lowest(self, a, b, iters=400):
        """Lowest eigenvalue of a x = lam b x, by inverse iteration."""
        n = len(a)
        x = [1.0] * n
        lam = 0.0
        for _ in range(iters):
            y = solve(a, matvec(b, x))
            norm = math.sqrt(dot(y, y))
            x = [v / norm for v in y]
            lam = dot(x, matvec(a, x)) / dot(x, matvec(b, x))
        return lam, x

    def period(self, gravity=True):
        kk = [[self.K[i][j] - (self.G[i][j] if gravity else 0.0) for j in range(N_BASIS)]
              for i in range(N_BASIS)]
        w2, vec = self._lowest(kk, self.M)
        self._mode = vec
        return 2 * math.pi / math.sqrt(w2)

    def gravity_factor(self):
        f, _ = self._lowest(self.K, self.G)
        return f

    def landing(self, z, speed, angle_deg=45.0, mass=BODY):
        """First-mode swing after a body of `mass`, already counted in
        `carried` at height z, arrives at `speed` on a leap at `angle_deg`.
        Returns (modal mass at z, speed of the hold, swing either way)."""
        t = self.period()
        a = self._mode
        at = sum(c * horner(p, z / self.h) for c, p in zip(a, self.phi))
        mstar = dot(a, matvec(self.M, a)) / at ** 2
        v = mass * speed * math.cos(math.radians(angle_deg)) / mstar
        return mstar, v, v * t / (2 * math.pi)


def selftest():
    ok = True
    def check(name, got, want, tol=0.005):
        nonlocal ok
        good = abs(got / want - 1) <= tol
        ok = ok and good
        print(f"  {'ok  ' if good else 'FAIL'} {name}: {got:.4f} (closed form {want:.4f})")
    r, h = 0.25, 60.0
    i_a = r * r / 4.0
    u = Stem(2 * r, 2 * r, h)
    # uniform column, self-buckling: H^3 = 7.837 E (I/A) / (rho g)
    check("uniform column, bowing coefficient",
          u.gravity_factor() * h ** 3 * RHO_STEM * G_LENTANE / (E_STEM * i_a), 7.837)
    # uniform cantilever: w = 1.8751^2 sqrt(E I / (rho A H^4))
    check("uniform column, swing coefficient",
          (2 * math.pi / u.period(gravity=False)) / math.sqrt(E_STEM * i_a / (RHO_STEM * h ** 4)),
          1.8751 ** 2)
    c = Stem(2 * r, 1e-6, h)
    # full cone (Greenhill): H^3 = 30.53 E (I0/A0) / (rho g); 30.53 = 3 (j_3,1 / 2)^2, j_3,1 = 6.3802
    check("cone, bowing coefficient",
          c.gravity_factor() * h ** 3 * RHO_STEM * G_LENTANE / (E_STEM * i_a), 3 * (6.3802 / 2) ** 2)
    # full cone cantilever: w = 8.719 sqrt(E I0 / (rho A0 H^4))
    check("cone, swing coefficient",
          (2 * math.pi / c.period(gravity=False)) / math.sqrt(E_STEM * i_a / (RHO_STEM * h ** 4)),
          8.719)
    # a tip mass on a light uniform stem: w^2 = 3 E I / ((m + 0.2427 m_stem) H^3), no gravity
    m_tip = 500.0
    s = Stem(0.2, 0.2, 20.0, [(m_tip, 20.0)])
    m_stem = RHO_STEM * math.pi * 0.01 * 20.0
    want = 2 * math.pi / math.sqrt(3 * E_STEM * math.pi * 0.1 ** 4 / 4 / ((m_tip + 0.2427 * m_stem) * 20.0 ** 3))
    check("tip mass on a uniform stem, period", s.period(gravity=False), want)
    return ok


def hold_table():
    print("1. The line round a stem")
    print(f"   line at most {LINE_MAX:.2f} m; one turn of a line t thick round a stem d thick")
    print("   takes pi (d + t); so d = (line - gap - free end) / pi - t")
    for t in (LINE_THICK, 0.14):
        rows = [("closed round, nothing over", 0.0, 0.0),
                ("standing off, no free end", GAP, 0.0),
                ("standing off, 0.10 m free", GAP, 0.10),
                ("standing off, 0.25 m free", GAP, 0.25)]
        for name, gap, free in rows:
            d = (LINE_MAX - gap - free) / math.pi - t
            print(f"   t = {t:.2f}: {name:28s} d = {d:.3f} m")
    turn = math.pi * (0.16 + 0.14)
    print(f"   the blockout: one turn round 0.16 at t 0.14 = {turn:.3f} m; "
          f"line 1.34 - turn - gap 0.15 = {1.34 - turn - GAP:.3f} m free")


def stem_report(name, d_foot, d_top, h, crown):
    print(f"\n{name}: {h:.0f} m, {d_foot:.2f} m at the foot, {d_top:.2f} m under the crown, crown {crown:.0f} kg")
    bare = Stem(d_foot, d_top, h)
    taper = (d_foot - d_top) / h
    print(f"   thins by {1000 * taper:.2f} mm in each metre; stem mass "
          f"{RHO_STEM * math.pi * h * ((d_foot / 2) ** 2 + d_foot * d_top / 4 + (d_top / 2) ** 2) / 3:.0f} kg")
    for d in (0.28, 0.20, 0.16):
        z = bare.height_at(d)
        t_fall = math.sqrt(2 * z / G_LENTANE)
        v_fall = math.sqrt(2 * G_LENTANE * z)
        print(f"   {d:.2f} m thick at {z:5.1f} m ({h - z:4.1f} m below the crown); a fall from there "
              f"{t_fall:.2f} s, {v_fall:.1f} m/s ({3.6 * v_fall:.0f} km/h)")
    hold = bare.height_at(0.16)
    cases = [("bare stem", []),
             ("crown", [(crown, h)]),
             ("crown + 1 person at the 0.16 m hold", [(crown, h), (BODY, hold)]),
             ("crown + 2 persons at the 0.16 m hold", [(crown, h), (2 * BODY, hold)])]
    for label, carried in cases:
        s = Stem(d_foot, d_top, h, carried)
        print(f"   {label:38s} period {s.period():5.1f} s (without weight {s.period(gravity=False):4.1f} s), "
              f"gravity factor {s.gravity_factor():.2f}")
    for others in (0, 1):
        s = Stem(d_foot, d_top, h, [(crown, h), ((others + 1) * BODY, hold)])
        for speed in (6.0, 8.0):
            mstar, v, amp = s.landing(hold, speed)
            print(f"   a landing at {speed:.0f} m/s, {others} already there: modal mass {mstar:.0f} kg, "
                  f"the hold moves at {v:.2f} m/s and swings {amp:.2f} m either way")


def on_earth():
    print("\nThe tall stem on Earth (g = 9.807), with its 100 kg crown")
    hold = Stem(0.50, 0.12, 60.0).height_at(0.16)
    for label, s in (("as it is", Stem(0.50, 0.12, 60.0, [(100.0, 60.0)], g=G_EARTH)),
                     ("as it is, with two persons", Stem(0.50, 0.12, 60.0, [(100.0, 60.0), (2 * BODY, hold)], g=G_EARTH)),
                     ("1.2 times as thick", Stem(0.60, 0.144, 60.0, [(100.0, 60.0)], g=G_EARTH)),
                     ("50 m tall", Stem(0.50, 0.12, 50.0, [(100.0, 50.0)], g=G_EARTH))):
        print(f"   {label:28s} gravity factor {s.gravity_factor():.2f}")


def after_a_landing():
    print("\nAfter a landing: the slow swing's greatest acceleration, and a leap from the moving hold")
    for name, t, swing in (("tall, 6 m/s", 13.5, 0.85), ("short, 8 m/s", 10.5, 0.92)):
        a = swing * (2 * math.pi / t) ** 2
        print(f"   {name}: {swing:.2f} m in {t} s gives {a:.2f} m/s^2, {100 * a / G_LENTANE:.0f} per cent of gravity")
    for v, aloft in ((0.39, 1.45), (0.55, 1.94)):
        print(f"   a leap from a hold moving at {v:.2f} m/s, {aloft:.2f} s aloft, lands {v * aloft:.2f} m off")
    print(f"   the stem where it is 0.16 m thick: {RHO_STEM * math.pi * 0.08 ** 2:.1f} kg in each metre")


def light_landings():
    print("\nWho is heavy enough to throw a stem: a landing at 6 m/s on the tall stem, one person already there")
    hold = Stem(0.50, 0.12, 60.0).height_at(0.16)
    for mass in (1.0, 5.0, 15.0, BODY):
        s = Stem(0.50, 0.12, 60.0, [(100.0, 60.0), (BODY + mass, hold)])
        mstar, v, amp = s.landing(hold, 6.0, mass=mass)
        print(f"   {mass:4.0f} kg: the hold moves at {v:.3f} m/s and swings {amp:.2f} m either way")


def route_not_taken():
    print("\nThe route not taken: a stem 0.16 m thick from foot to crown, 22 m, crown 40 kg, people at the top")
    r, h, crown = 0.08, 22.0, 40.0
    hc = (7.837 * E_STEM * r * r / 4 / (RHO_STEM * G_LENTANE)) ** (1 / 3)
    print(f"   greatest height bare {hc:.1f} m; stem mass {RHO_STEM * math.pi * r * r * h:.0f} kg")
    for label, carried in (("crown", [(crown, h)]),
                           ("crown + 1 person", [(crown + BODY, h)]),
                           ("crown + 2 persons", [(crown + 2 * BODY, h)])):
        s = Stem(2 * r, 2 * r, h, carried)
        print(f"   {label:18s} period {s.period():5.1f} s, gravity factor {s.gravity_factor():.2f}")
    for others in (0, 1):
        s = Stem(2 * r, 2 * r, h, [(crown + (others + 1) * BODY, h)])
        mstar, v, amp = s.landing(h, 6.0)
        print(f"   a landing at 6 m/s, {others} already there: the top moves at {v:.2f} m/s and swings {amp:.1f} m either way")


def uniform_reference():
    print("\nReference: the uniform column the section first used (0.50 m thick throughout)")
    r = 0.25
    hc = (7.837 * E_STEM * r * r / 4 / (RHO_STEM * G_LENTANE)) ** (1 / 3)
    he = (7.837 * E_STEM * r * r / 4 / (RHO_STEM * G_EARTH)) ** (1 / 3)
    print(f"   greatest height {hc:.1f} m here, {he:.1f} m on Earth (ratio {hc / he:.3f})")
    for h in (45.0, 60.0):
        s = Stem(0.5, 0.5, h)
        print(f"   {h:.0f} m: period {s.period(gravity=False):.1f} s without its weight, {s.period():.1f} s with it")


def main():
    if "--selftest" in sys.argv:
        print("Self-test: the method against closed forms (tolerance 0.5 per cent)")
        sys.exit(0 if selftest() else 1)
    print(f"Lentane: g = {G_LENTANE} m/s^2; stem E = {E_STEM:.0e} Pa, density {RHO_STEM:.0f} kg/m^3; a person {BODY:.0f} kg\n")
    hold_table()
    stem_report("The tall stem", 0.50, 0.12, 60.0, 100.0)
    stem_report("The short stem", 0.40, 0.12, 45.0, 100.0)
    light_landings()
    after_a_landing()
    on_earth()
    route_not_taken()
    uniform_reference()


if __name__ == "__main__":
    main()
