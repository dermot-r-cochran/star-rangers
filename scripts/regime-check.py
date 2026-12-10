#!/usr/bin/env python3
"""LOCAL AUTHORING TOOL: re-checks the computed claims of the regime designs.

The mathematical regimes are designed in story-bible/regime-design.md (the
second regime) and story-bible/regime-design-third.md (the third). A design is
Fable's; its computed parts are checked by Opus (CLAUDE.md, *Which model does
which work*). This script is that check, kept so that each new design or
revision is checked the same way instead of by a throwaway script.

Standard library only. Not part of npm test or CI: it checks claims in the
story bible, not the build. Exit status 0 when every check passes, 1 when any
fails, so a session can run it before opening a pull request.

    python scripts/regime-check.py            # every section
    python scripts/regime-check.py k3 wheel   # chosen sections
    python scripts/regime-check.py --list     # section names

A finite check is not a proof. When a design file reports a result, it says
what this script sampled and how far, as regime-design-third.md does.

Adding a regime: add a section function that returns a list of failure
strings, register it in SECTIONS, and record in the design file what it checks.
"""

import random
import sys
from fractions import Fraction
from itertools import product
from math import gcd

# ---------------------------------------------------------------- Conseleme's floor
# Points 1 (non-contradiction) and 5 (common core) of the floor are computable for
# a regime whose connectives are given as truth tables. 2 to 4 are about proof and
# reference and are argued in the design file, not here.

T, F, G = "T", "F", "gap"  # G: no value (a gap). Never a third truth.


def classical(fn, *args):
    """The connective as our own regime has it, on valued arguments."""
    return {"not": lambda a: not a, "and": lambda a, b: a and b,
            "or": lambda a, b: a or b}[fn](*args)


# ------------------------------------------------------------------ second regime
def k3_not(a):
    return {T: F, F: T, G: G}[a]


def k3_and(a, b):
    if F in (a, b):
        return F
    if a == b == T:
        return T
    return G


def k3_or(a, b):
    if T in (a, b):
        return T
    if a == b == F:
        return F
    return G


def k3_imp(a, b):
    return k3_or(k3_not(a), b)


def check_k3():
    """Second regime: strong three-valued logic (regime-design.md, *The logic*)."""
    bad = []
    V = (T, F, G)
    to_bool = {T: True, F: False}
    # Floor 5: agreement with our connectives wherever statements have values.
    for a in (T, F):
        if to_bool[k3_not(a)] != classical("not", to_bool[a]):
            bad.append(f"common core: not {a}")
    for a, b in product((T, F), repeat=2):
        for name, fn in (("and", k3_and), ("or", k3_or)):
            if to_bool[fn(a, b)] != classical(name, to_bool[a], to_bool[b]):
                bad.append(f"common core: {a} {name} {b}")
    # The tables as the design states them, word for word: "A and B is false if
    # either part is false, true if both are true, and otherwise gapped. Or is
    # the dual." Checked against the stated rule, not against each other.
    for a, b in product(V, repeat=2):
        want_and = F if F in (a, b) else T if a == b == T else G
        want_or = T if T in (a, b) else F if a == b == F else G
        if k3_and(a, b) != want_and: bad.append(f"and table at {a},{b}")
        if k3_or(a, b) != want_or: bad.append(f"or table at {a},{b}")
    for a in V:
        # Floor 1: A and not-A are never both true.
        if k3_and(a, k3_not(a)) == T:
            bad.append(f"non-contradiction fails at {a}")
        # Excluded middle: never false, true exactly when A has a value.
        lem = k3_or(a, k3_not(a))
        if lem == F or (lem == T) != (a != G):
            bad.append(f"excluded middle at {a} gives {lem}")
        if k3_not(k3_not(a)) != a:
            bad.append(f"double negation at {a}")
    for a, b in product(V, repeat=2):
        if k3_not(k3_and(a, b)) != k3_or(k3_not(a), k3_not(b)):
            bad.append(f"De Morgan at {a},{b}")
        # Modus ponens valid: true premises never give a conclusion that is not true.
        if a == T and k3_imp(a, b) == T and b != T:
            bad.append(f"modus ponens at {a},{b}")
    # No free laws: no formula in one variable is true at a gap. Any formula
    # built from not/and/or takes the gap to the gap when every input is a gap.
    for fn in (lambda a: k3_or(a, k3_not(a)), lambda a: k3_imp(a, a)):
        if fn(G) == T:
            bad.append("a law holds with no premises")
    # Unsettledness is not expressible: no one-place table built from the
    # connectives is T at G and F at T and F (closure from the identity).
    tables = {(T, F, G)}
    frontier = set(tables)
    while frontier:
        new = set()
        for t in frontier:
            new.add(tuple(k3_not(x) for x in t))
            for u in tables | frontier:
                new.add(tuple(k3_and(x, y) for x, y in zip(t, u)))
                new.add(tuple(k3_or(x, y) for x, y in zip(t, u)))
        frontier = new - tables
        tables |= new
    if (F, F, T) in tables:
        bad.append("a formula asserts that A is gapped")
    return bad


# ------------------------------------------------------------------- third regime
BOT, INF = (0, 0), (1, 0)


def canon(a, b):
    if a == 0 and b == 0:
        return BOT
    if b == 0:
        return INF
    g = gcd(a, b)
    a, b = a // g, b // g
    return (-a, -b) if b < 0 else (a, b)


def w_add(x, y):
    return canon(x[0] * y[1] + x[1] * y[0], x[1] * y[1])


def w_mul(x, y):
    return canon(x[0] * y[0], x[1] * y[1])


def w_inv(x):
    return canon(x[1], x[0])


def w_neg(x):
    return w_mul((-1, 1), x)


ZERO, ONE = (0, 1), (1, 1)


def ratios(m):
    return sorted({canon(a, b) for a in range(-m, m + 1) for b in range(-m, m + 1)})


def check_wheel(m=4):
    """Third regime: ratios with total division (regime-design-third.md, *Number*, *Order*)."""
    bad = []
    S = ratios(m)
    add, mul, inv, neg = w_add, w_mul, w_inv, w_neg

    def sub(x, y):
        return add(x, neg(y))

    def div(x, y):
        return mul(x, inv(y))

    def proper(x):
        return x[1] != 0

    # Identity: same number iff same canonical form, independent of representative.
    rnd = random.Random(2026)
    for _ in range(5000):
        a, b, c, d, k, j = (rnd.randint(-6, 6) for _ in range(6))
        if k == 0 or j == 0:
            continue
        x, y = (a, b), (c, d)
        for op in (w_add, w_mul):
            if op(x, y) != op((k * a, k * b), (j * c, j * d)):
                bad.append(f"representative changes {op.__name__}{x}{y}")
    for x in S:
        if inv(inv(x)) != x: bad.append(f"law 3 //x at {x}")
        if add(ZERO, x) != x or mul(ONE, x) != x: bad.append(f"laws 1-2 units at {x}")
        if add(x, BOT) != BOT or mul(x, BOT) != BOT or inv(BOT) != BOT: bad.append(f"law 9 at {x}")
        if div(x, x) != add(ONE, div(mul(ZERO, x), x)): bad.append(f"law 10 at {x}")
        if sub(x, x) != mul(ZERO, mul(x, x)): bad.append(f"law 11 at {x}")
        # Conditional laws.
        if (mul(ZERO, x) == ZERO) != proper(x): bad.append(f"0x = 0 condition at {x}")
        if (sub(x, x) == ZERO) != proper(x): bad.append(f"x - x = 0 condition at {x}")
        if (div(x, x) == ONE) != (proper(x) and x != ZERO): bad.append(f"x/x = 1 condition at {x}")
    if mul(ZERO, ZERO) != ZERO: bad.append("law 6")
    for x, y in product(S, repeat=2):
        if add(x, y) != add(y, x) or mul(x, y) != mul(y, x): bad.append(f"commutativity {x},{y}")
        if inv(mul(x, y)) != mul(inv(x), inv(y)): bad.append(f"law 3 /(xy) {x},{y}")
        if inv(add(x, mul(ZERO, y))) != add(inv(x), mul(ZERO, y)): bad.append(f"law 8 {x},{y}")
        if add(mul(ZERO, x), mul(ZERO, y)) != mul(ZERO, mul(x, y)): bad.append(f"law 12 {x},{y}")
    for x, y, z in product(S, repeat=3):
        if add(add(x, y), z) != add(x, add(y, z)) or mul(mul(x, y), z) != mul(x, mul(y, z)):
            bad.append(f"associativity {x},{y},{z}")
        if add(mul(add(x, y), z), mul(ZERO, z)) != add(mul(x, z), mul(y, z)):
            bad.append(f"law 4 {x},{y},{z}")
        if div(add(x, mul(y, z)), y) != add(add(div(x, y), z), mul(ZERO, y)):
            bad.append(f"law 5 {x},{y},{z}")
        if mul(add(x, mul(ZERO, y)), z) != add(mul(x, z), mul(ZERO, y)):
            bad.append(f"law 7 {x},{y},{z}")
        if all(map(proper, (x, y, z))) and mul(add(x, y), z) != add(mul(x, z), mul(y, z)):
            bad.append(f"distributivity on proper ratios {x},{y},{z}")
    # Particular values.
    expect = {"/0": (inv(ZERO), INF), "/inf": (inv(INF), ZERO), "0/0": (div(ZERO, ZERO), BOT),
              "inf*inf": (mul(INF, INF), INF), "-inf": (neg(INF), INF),
              "inf+inf": (add(INF, INF), BOT), "inf-inf": (sub(INF, INF), BOT),
              "inf*0": (mul(INF, ZERO), BOT), "inf/inf": (div(INF, INF), BOT),
              "(1+1)inf vs 1inf+1inf": ((mul(add(ONE, ONE), INF), add(INF, INF)), (INF, BOT))}
    for name, (got, want) in expect.items():
        if got != want: bad.append(f"value {name}: {got}, expected {want}")
    for x in S:
        if proper(x) and add(INF, x) != INF: bad.append(f"inf + {x}")
        if proper(x) and x != ZERO and mul(INF, x) != INF: bad.append(f"inf * {x}")
    # Solution sets.
    sols = {"x+1=x": ([x for x in S if add(x, ONE) == x], {INF, BOT}),
            "xx=x": ([x for x in S if mul(x, x) == x], {ZERO, ONE, INF, BOT}),
            "x+x=x": ([x for x in S if add(x, x) == x], {ZERO, BOT}),
            "/x=x": ([x for x in S if inv(x) == x], {ONE, (-1, 1), BOT})}
    for name, (got, want) in sols.items():
        if set(got) != want: bad.append(f"solutions of {name}: {got}")
    # Round order R: a cyclic order on the proper ratios and inf, false at bot.
    def pos(x):
        return float("inf") if x == INF else Fraction(*x)

    def R(a, b, c):
        if BOT in (a, b, c) or len({a, b, c}) < 3:
            return False
        A, B, C = pos(a), pos(b), pos(c)
        return A < B < C or B < C < A or C < A < B

    for a, b, c in ((ZERO, ONE, INF), ((-1, 1), ZERO, ONE), (ONE, INF, (-1, 1))):
        if not R(a, b, c): bad.append(f"R{a,b,c} should hold")
    P = [x for x in S if x != BOT]
    for a, b, c in product(P, repeat=3):
        r = R(a, b, c)
        if r and not R(b, c, a): bad.append(f"R not cyclic at {a,b,c}")
        if r and R(c, b, a): bad.append(f"R not asymmetric at {a,b,c}")
        if len({a, b, c}) == 3 and r == R(c, b, a): bad.append(f"R not total at {a,b,c}")
        if r and not R(neg(c), neg(b), neg(a)): bad.append(f"negation does not reverse R at {a,b,c}")
        if r and not R(inv(c), inv(b), inv(a)): bad.append(f"reciprocal does not reverse R at {a,b,c}")
        mp = lambda x: neg(inv(x))
        if r and not R(mp(a), mp(b), mp(c)): bad.append(f"x -> -/x does not keep R at {a,b,c}")
    for a, b, c, d in product(P, repeat=4):
        if R(a, b, c) and R(a, c, d) and not R(a, b, d):
            bad.append(f"R not transitive at {a,b,c,d}")
    return bad


# -------------------------------------------------- third regime, the plane layer
def check_gaussian():
    """Third regime: Gaussian ratios Q(i) and their wheel (*Magnitudes that are not ratios*)."""
    bad = []
    Z = (Fraction(0), Fraction(0))
    O = (Fraction(1), Fraction(0))

    def gm(a, b):
        return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])

    def ga(a, b):
        return (a[0] + b[0], a[1] + b[1])

    def c(w):
        n, d = w
        if n == Z and d == Z:
            return "bot"
        if d == Z:
            return "inf"
        den = d[0] ** 2 + d[1] ** 2
        q = gm(n, (d[0], -d[1]))
        return (q[0] / den, q[1] / den)

    def add(x, y):
        return (ga(gm(x[0], y[1]), gm(x[1], y[0])), gm(x[1], y[1]))

    def mul(x, y):
        return (gm(x[0], y[0]), gm(x[1], y[1]))

    vals = [(Fraction(a), Fraction(b)) for a in (-1, 0, 1, 2) for b in (-1, 0, 1)]
    S = [(v, O) for v in vals] + [(O, Z), (Z, Z), ((Fraction(1), Fraction(1)), (Fraction(2), Fraction(0)))]
    zero = (Z, O)
    for x, y, t in product(S, repeat=3):
        if c(add(mul(add(x, y), t), mul(zero, t))) != c(add(mul(x, t), mul(y, t))):
            bad.append("law 4 over Q(i)")
        if c(add(add(x, y), t)) != c(add(x, add(y, t))) or c(mul(mul(x, y), t)) != c(mul(x, mul(y, t))):
            bad.append("associativity over Q(i)")
    i = ((Fraction(0), Fraction(1)), O)
    if sorted(map(str, (c(x) for x in S if c(mul(x, x)) == c(((Fraction(-1), Fraction(0)), O))))) != \
            sorted(map(str, [(Fraction(0), Fraction(-1)), (Fraction(0), Fraction(1))])):
        bad.append("x^2 = -1 should have exactly i and -i in the sample")
    if c((i[1], i[0])) != (Fraction(0), Fraction(-1)):
        bad.append("/i should be -i")
    # Root layer: sqrt2 + sqrt3 is a root of x^4 - 10x^2 + 1, which has no rational root.
    r = 2 ** 0.5 + 3 ** 0.5
    if abs(r ** 4 - 10 * r ** 2 + 1) > 1e-9:
        bad.append("sqrt2 + sqrt3 is not a root of x^4 - 10x^2 + 1")
    if any(k ** 4 - 10 * k ** 2 + 1 == 0 for k in (1, -1)):
        bad.append("x^4 - 10x^2 + 1 has a rational root")
    return bad


# ------------------------------------------------- third regime, the triad (plane)
def check_projective(trials=3000):
    """Third regime: triads as projective points and lines, join and meet by cross product."""
    bad = []
    rnd = random.Random(2026)

    def cross(a, b):
        return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])

    def dot(a, b):
        return sum(x * y for x, y in zip(a, b))

    def same_point(p, q):  # proportional, both non-null
        return p != (0, 0, 0) and q != (0, 0, 0) and cross(p, q) == (0, 0, 0)

    for _ in range(trials):
        p = tuple(rnd.randint(-5, 5) for _ in range(3))
        q = tuple(rnd.randint(-5, 5) for _ in range(3))
        line = cross(p, q)
        if dot(line, p) or dot(line, q):
            bad.append(f"join of {p},{q} misses a point")
        null = line == (0, 0, 0)
        if null != (p == (0, 0, 0) or q == (0, 0, 0) or same_point(p, q)):
            bad.append(f"null join at {p},{q} not exactly same-or-null")
    # Two parallel lines meet, at a point at infinity (third coordinate 0).
    m = cross((0, 1, 0), (0, 1, -1))
    if m[2] != 0 or m == (0, 0, 0):
        bad.append(f"parallel lines y=0, y=1 meet at {m}, not at infinity")
    return bad


# ------------------------------------------------------- floor point 6: coherence
# "A term has at most one value, and any two derivations the regime's own laws
# allow, each law applied only under its own condition, reach the same value.
# Where a collection is counted to the end, any two complete countings of it can
# be matched one to one, whatever their order or notation." (regime-design.md,
# point 6, 10 December 2026.) Checked as route-independence: rewriting a term by
# the regime's own laws never changes its value, and a count does not depend on
# the order of counting or on how the things counted are written.

def _k3_coherence():
    bad = []
    V = (T, F, G)
    for a, b, c in product(V, repeat=3):
        routes = {
            "and associative": (k3_and(k3_and(a, b), c), k3_and(a, k3_and(b, c))),
            "or associative": (k3_or(k3_or(a, b), c), k3_or(a, k3_or(b, c))),
            "and commutative": (k3_and(a, b), k3_and(b, a)),
            "or commutative": (k3_or(a, b), k3_or(b, a)),
            "and over or": (k3_and(a, k3_or(b, c)), k3_or(k3_and(a, b), k3_and(a, c))),
            "or over and": (k3_or(a, k3_and(b, c)), k3_and(k3_or(a, b), k3_or(a, c))),
            "absorption": (k3_and(a, k3_or(a, b)), a),
            "De Morgan (or)": (k3_not(k3_or(a, b)), k3_and(k3_not(a), k3_not(b))),
        }
        for name, (x, y) in routes.items():
            if x != y:
                bad.append(f"k3 route {name} at {a},{b},{c}: {x} vs {y}")
    return bad


def _wheel_terms(rnd, S, depth):
    if depth == 0 or rnd.random() < 0.25:
        return rnd.choice(S)
    op = rnd.choice("+*/-")
    if op in "/-":
        return (op, _wheel_terms(rnd, S, depth - 1))
    return (op, _wheel_terms(rnd, S, depth - 1), _wheel_terms(rnd, S, depth - 1))


def _wheel_eval(t):
    if isinstance(t[0], int):
        return t
    if t[0] == "+":
        return w_add(_wheel_eval(t[1]), _wheel_eval(t[2]))
    if t[0] == "*":
        return w_mul(_wheel_eval(t[1]), _wheel_eval(t[2]))
    if t[0] == "/":
        return w_inv(_wheel_eval(t[1]))
    return w_neg(_wheel_eval(t[1]))


def _proper(t):
    return _wheel_eval(t)[1] != 0


# The third regime's laws as rewrites of one node. Each returns the rewritten
# node or None. A conditional law tests its condition (regime-design-third.md,
# *Laws that hold only under a condition*) and declines when it fails.
def _wheel_rewrites(t):
    out = []
    if isinstance(t[0], int):
        return out
    op = t[0]
    if op in "+*":
        out.append((op, t[2], t[1]))                                   # commutativity
        if not isinstance(t[1][0], int) and t[1][0] == op:            # associativity
            out.append((op, t[1][1], (op, t[1][2], t[2])))
    if op == "/" and not isinstance(t[1][0], int) and t[1][0] == "/":
        out.append(t[1][1])                                            # law 3: //x = x
    if op == "/" and not isinstance(t[1][0], int) and t[1][0] == "*":
        out.append(("*", ("/", t[1][1]), ("/", t[1][2])))              # law 3: /(xy) = /x /y
    if op == "*" and not isinstance(t[1][0], int) and t[1][0] == "+":
        x, y, z = t[1][1], t[1][2], t[2]
        if _proper(x) and _proper(y) and _proper(z):                   # distributivity, conditional
            out.append(("+", ("*", x, z), ("*", y, z)))
    if op == "+" and not isinstance(t[2][0], int) and t[2][0] == "-" and t[2][1] == t[1]:
        if _proper(t[1]):                                              # x - x = 0, conditional
            out.append(ZERO)
    return out


def _wheel_positions(t, path=()):
    yield path
    if not isinstance(t[0], int):
        for i in range(1, len(t)):
            yield from _wheel_positions(t[i], path + (i,))


def _wheel_at(t, path):
    for i in path:
        t = t[i]
    return t


def _wheel_put(t, path, new):
    if not path:
        return new
    i = path[0]
    return t[:i] + (_wheel_put(t[i], path[1:], new),) + t[i + 1:]


def _wheel_coherence(trials=4000, steps=6):
    bad = []
    rnd = random.Random(1210)
    S = ratios(3)
    for _ in range(trials):
        t = _wheel_terms(rnd, S, 4)
        if rnd.random() < 0.3:  # seed the shapes the conditional laws act on
            x = _wheel_terms(rnd, S, 2)
            t = rnd.choice([("+", x, ("-", x)),
                            ("*", ("+", x, _wheel_terms(rnd, S, 1)), _wheel_terms(rnd, S, 1))])
        v = _wheel_eval(t)
        for _ in range(steps):
            moves = [(p, r) for p in _wheel_positions(t) for r in _wheel_rewrites(_wheel_at(t, p))]
            if not moves:
                break
            p, r = rnd.choice(moves)
            t = _wheel_put(t, p, r)
            if _wheel_eval(t) != v:
                bad.append(f"wheel route changes a value: {v} became {_wheel_eval(t)}")
                break
    return bad


def _count_coherence(trials=3000):
    """A count depends on neither the order of counting nor the notation."""
    bad = []
    rnd = random.Random(612)
    for _ in range(trials):
        nums = [canon(rnd.randint(-5, 5), rnd.randint(-5, 5)) for _ in range(rnd.randint(1, 8))]
        written = []
        for a, b in nums:  # each number written with a random representative
            k = rnd.choice([1, 2, 3, -1, -2])
            written.append((k * a, k * b))
        order1, order2 = written[:], written[:]
        rnd.shuffle(order1)
        rnd.shuffle(order2)
        c1 = {canon(*x) for x in order1}
        c2 = {canon(*x) for x in order2}
        if len(c1) != len(c2) or c1 != c2 or len(c1) != len(set(nums)):
            bad.append(f"count of {nums} depends on route: {len(c1)} vs {len(c2)}")
    return bad


def check_coherence():
    """Floor point 6, coherence: rewriting by a regime's own laws, and counting, are route-independent."""
    return _k3_coherence() + _wheel_coherence() + _count_coherence()


SECTIONS = {
    "k3": check_k3,
    "wheel": check_wheel,
    "gaussian": check_gaussian,
    "projective": check_projective,
    "coherence": check_coherence,
}


def main(argv):
    if "--list" in argv:
        for name, fn in SECTIONS.items():
            print(f"{name:11} {fn.__doc__.strip().splitlines()[0]}")
        return 0
    chosen = [a for a in argv if not a.startswith("-")] or list(SECTIONS)
    unknown = [a for a in chosen if a not in SECTIONS]
    if unknown:
        print(f"unknown section: {', '.join(unknown)} (try --list)")
        return 2
    total = 0
    for name in chosen:
        failures = SECTIONS[name]()
        total += len(failures)
        status = "ok" if not failures else f"{len(failures)} FAILED"
        print(f"{name:11} {status}")
        for f in failures[:10]:
            print(f"    {f}")
    print("all checks passed" if not total else f"{total} failures")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
