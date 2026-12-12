"""Exact finite checks for the five-, six- and seven-power arguments. Python 3.9+."""
import ast
import math
from fractions import Fraction as F
from itertools import combinations, product as tuples
from pathlib import Path


def check(condition, reason):
    if not condition:
        raise RuntimeError(reason)


def audit():
    nodes = list(ast.walk(ast.parse(Path(__file__).read_text(encoding="utf-8"))))
    counts = (
        sum(isinstance(n, ast.Assert) for n in nodes),
        sum(
            isinstance(n, ast.Constant) and type(n.value).__name__ in {"float", "complex"}
            for n in nodes
        ),
        sum(isinstance(n, ast.Div) for n in nodes),
        sum(
            isinstance(n, ast.Call)
            and (
                getattr(n.func, "id", "") in {"float", "complex", "exec", "eval"}
                or getattr(n.func, "attr", "") in {"float", "complex", "exec", "eval"}
            )
            for n in nodes
        ),
    )
    check(counts == (0, 0, 0, 0), "AST violation")
    print("AST 0/0/0/0")


C = (-214, -5302, -75520, 181036)
M = 100000
H = F(23850, 100000)
GAMMA = F(50001, 100000)
GAMMA6 = F(60001, 100000)
H6 = F(241, 1000)
LOG_LOW = F(69314, 100000)
LOG_HIGH = F(69315, 100000)
PI = F(314159265358979323846, 10**20)
NODES = 256
SCALE = 10**26

# Integer coefficients of half-planes a*x+b*y <= c, tilt (a,b)/M.
PLANES = (
    (89743, 0, 64298),
    (89655, 2515, 64246),
    (89749, 5040, 64348),
    (89731, 7569, 64393),
    (89867, 10126, 64570),
    (90022, 12709, 64787),
    (90078, 15305, 64956),
    (90319, 17966, 65283),
    (90418, 20637, 65534),
    (90764, 23413, 65992),
    (90952, 26203, 66362),
    (91348, 29115, 66915),
    (91670, 32077, 67445),
    (91968, 35106, 67991),
    (92401, 38274, 68673),
    (92874, 41558, 69423),
    (93351, 44955, 70218),
    (93930, 48526, 71135),
    (94706, 52342, 72251),
    (95471, 56317, 73413),
    (96270, 60490, 74662),
    (97262, 64989, 76127),
    (98276, 69730, 77684),
    (99525, 74901, 79512),
    (100914, 80476, 81546),
    (102631, 86665, 83957),
    (104559, 93439, 86669),
    (106729, 100904, 89732),
    (109154, 109154, 93184),
    (112034, 118503, 97232),
    (115522, 129269, 102058),
    (119385, 141381, 107522),
    (123949, 155427, 113989),
    (129072, 171506, 121431),
    (134682, 189816, 129894),
    (140462, 210216, 139205),
    (145604, 231728, 148684),
    (149683, 253749, 157973),
    (151778, 274621, 166123),
    (151613, 293476, 172755),
    (149333, 310093, 177893),
    (144999, 324041, 181431),
    (139233, 336139, 183950),
    (132099, 346062, 185356),
    (124049, 354512, 186099),
    (115256, 361610, 186287),
    (105851, 367416, 185985),
    (96076, 372457, 185486),
    (85915, 376417, 184646),
    (75513, 379629, 183642),
    (64950, 382267, 182566),
    (54237, 384176, 181346),
    (43441, 385546, 180076),
    (32581, 386268, 178705),
    (21703, 386458, 177289),
    (10839, 386318, 175919),
    (0, 385459, 174414),
    (-10778, 384125, 172885),
    (-21473, 382367, 171352),
    (-32084, 380371, 169893),
    (-42567, 377789, 168351),
    (-52927, 374902, 166846),
    (-63167, 371774, 165402),
    (-73248, 368241, 163942),
    (-83207, 364552, 162573),
    (-93035, 360668, 161272),
    (-102723, 356561, 160024),
    (-112315, 352383, 158893),
    (-121821, 348145, 157881),
    (-131173, 343636, 156890),
    (-140530, 339269, 156107),
    (-149787, 334741, 155392),
    (-158954, 330072, 154753),
    (-168100, 325390, 154250),
    (-177212, 320640, 153858),
    (-186216, 315682, 153510),
    (-195268, 310767, 153331),
    (-204166, 305556, 153154),
    (-212971, 300154, 153032),
    (-221568, 294412, 152887),
    (-230095, 288530, 152821),
    (-238268, 282166, 152653),
    (-246088, 275373, 152401),
    (-253385, 268014, 151977),
    (-260230, 260230, 151447),
    (-266330, 251793, 150658),
    (-271781, 242878, 149689),
    (-276216, 233243, 148360),
    (-279855, 223177, 146813),
    (-282324, 212471, 144873),
    (-284040, 201537, 142772),
    (-284935, 190388, 140481),
    (-285006, 179081, 138006),
    (-284376, 167749, 135409),
    (-283463, 156665, 132885),
    (-282180, 145778, 130383),
    (-280621, 135140, 127937),
    (-278800, 124755, 125545),
    (-277113, 114784, 123375),
    (-275517, 105170, 121392),
    (-273881, 95835, 119528),
    (-272202, 86759, 117774),
    (-270840, 78028, 116275),
    (-269409, 69495, 114857),
    (-268239, 61224, 113655),
    (-267139, 53137, 112579),
    (-266233, 45235, 111677),
    (-265555, 37490, 110959),
    (-264851, 29842, 110314),
    (-264375, 22300, 109845),
    (-263886, 14820, 109450),
    (-263799, 7401, 109299),
    (-263796, 0, 109260),
)


def ceildiv(x, y):
    return -((-x) // y)


def elementary():
    lo = sum(F(2, (2 * j + 1) * 3 ** (2 * j + 1)) for j in range(10))
    hi = lo + F(18, 8 * 21 * 3**21)
    check(LOG_LOW < lo < hi < LOG_HIGH, "logarithm")

    def atan_bounds(n):
        s = sum(F((-1) ** j, (2 * j + 1) * n ** (2 * j + 1)) for j in range(20))
        return s, s + F(1, 41 * n**41)

    a, b = atan_bounds(5)
    c, d = atan_bounds(239)
    check(PI < 16 * a - 4 * d < 16 * b - 4 * c < PI + F(1, 10**20), "Machin")
    check(PI + F(1, 10**20) < F(22, 7), "pi upper bound")
    check(F(22, 7) ** 2 < 10, "interpolation curvature")
    check(SCALE % 10**18 == 0 and NODES % 2 == 0, "fixed point grid")
    check(F(1, 10**20) + F(1, 10**21) + F(1, SCALE) < F(1, 10**18), "coordinate error")
    check(F(6, 2**32) + F(1, SCALE) < F(1, 2), "small exponential argument")


def trig_table():
    # Arguments pi*j/n. Absolute error < 1e-18 in each coordinate.
    n = NODES
    check(F(4**39, math.factorial(39)) < F(1, 10**21), "Taylor tail")
    grid = []
    for i in range(n):
        x = PI * F(i, n)

        def series(k):
            t = x**k
            s = t
            for j in range(k + 2, 39, 2):
                t *= -x * x * F(1, j * (j - 1))
                s += t
            return s.numerator * SCALE // s.denominator

        grid.append((series(0), series(1)))
    return grid


def exp_up(v):
    # Upper bound on SCALE*exp(v/SCALE) by small steps and squaring.
    k = 32
    check(abs(v) <= 6 * SCALE, "exponential range")
    u = ceildiv(v, 2**k)
    y = SCALE + u + ceildiv(u * u, SCALE)
    for _ in range(k):
        y = ceildiv(y * y, SCALE)
    return y


def exp_down(x):
    return SCALE**2 // exp_up(ceildiv(-x.numerator * SCALE, x.denominator))


def certify_plane(plane, trig, gamma):
    a, b, c = plane
    n = NODES
    check(len(trig) == n and gamma > 0, "full transfer grid")
    check(0 < a * a + b * b <= (4 * M) ** 2 and c > 0, "normal")
    allowance = F(10 * (abs(a) + abs(b)), 8 * M * n * n)
    rho = exp_down(F(c, M) - gamma * LOG_HIGH - allowance)
    weights = []
    for j, (x, y) in enumerate(trig):
        v = a * x + b * y
        err = (abs(a) + abs(b)) * (SCALE // 10**18)
        weights.append(
            (exp_up(ceildiv(v + err, M)), exp_up(ceildiv(-v + err, M)), j // 2, (j + 1) // 2)
        )
    h = [10**35] * n

    def apply(h):
        ext = h + [h[0]]
        side = ext[n // 2 :]
        return [aa * (ext[i] + ext[j]) + bb * (side[i] + side[j]) for aa, bb, i, j in weights]

    for k in range(161):
        v = apply(h)
        if k % 8 == 0 and min(h) > 0 and all(x <= 4 * rho * y for x, y in zip(v, h)):
            return k
        h = [(x + 2 * rho * y) // (6 * rho) for x, y in zip(v, h)]
    raise RuntimeError("transfer inequality " + str(plane))


def product(z, w):
    x, y = z
    u, v = w
    return (x * u - y * v, x * v + y * u)


def polar(z1, z2, z3, coeff=C):
    # Three-variable symmetric multi-affine polar form of the cubic.
    pairs = (product(z1, z2), product(z1, z3), product(z2, z3))
    triple = product(pairs[0], z3)
    d, c, b, a = coeff
    return tuple(
        F(1, 3 * M)
        * (
            3 * a * triple[i]
            + b * sum(t[i] for t in pairs)
            + c * (z1[i] + z2[i] + z3[i])
            + 3 * d * (1 - i)
        )
        for i in (0, 1)
    )


def vertices_of_lines(planes, widen=0):
    check(
        planes[0][1] == planes[-1][1] == 0
        and planes[0][0] > 0 > planes[-1][0]
        and all(b > 0 for _, b, _ in planes[1:-1]),
        "half-plane directions",
    )
    edges = [(a, b, c + widen) for a, b, c in planes]
    edges += [(a, -b, c) for a, b, c in edges[-2:0:-1]]
    vertices = []
    for (a, b, c), (d, e, f) in zip(edges, edges[1:] + edges[:1]):
        det = a * e - b * d
        check(det > 0, "turn")
        x, y = F(c * e - b * f, det), F(a * f - d * c, det)
        if widen == 0:
            check(all(p * x + q * y <= r for p, q, r in edges), "polygon incidence")
        vertices.append((x, y))
    return vertices


def polygon(planes=PLANES, bound=H):
    vertices = vertices_of_lines(planes)
    high = F(0)
    for s, t in zip(vertices, vertices[1:] + vertices[:1]):
        for j in range(4):
            u, v = polar(*([s] * j + [t] * (3 - j)))
            high = max(high, u * u + v * v)
    check(high < bound**2, "cubic image")
    return math.isqrt((high.numerator * 10**16) // high.denominator) + 1


def quartic(pts):
    # 13/5 times the product minus 2/5 times the sum of triple products.
    check(len(pts) == 4, "quartic arguments")
    triples = [product(product(x, y), z) for x, y, z in combinations(pts, 3)]
    four = product(triples[0], pts[3])
    return tuple(F(13 * four[i] - 2 * sum(t[i] for t in triples), 5) for i in (0, 1))


def widened_polygon(widen=6932):
    check(GAMMA6 > F(3, 5) and GAMMA6 > GAMMA, "pointwise prime bound")
    check(widen >= M * (GAMMA6 - GAMMA) * LOG_HIGH, "widening")
    check(2 * F(4, 5) - GAMMA6 < 1, "exceptional integral")
    vertices = vertices_of_lines(PLANES, widen)
    high = F(0)
    for s, t in zip(vertices, vertices[1:] + vertices[:1]):
        for j in range(5):
            u, v = quartic([s] * j + [t] * (4 - j))
            high = max(high, u * u + v * v)
    check(high < F(240594, 10**6) ** 2 < H6**2, "quartic image")
    # Polynomial identity on the diagonal, degree at most four per coordinate.
    for x, y in tuples(range(5), repeat=2):
        p = (x, y)
        cube = product(product(p, p), p)
        check(quartic([p] * 4) == product(cube, (F(13 * x - 8, 5), F(13 * y, 5))), "quartic")
    print("Widened polygon quartic bound < 0.240594")


def geometry():
    elementary()
    poly = polygon()
    check(poly <= 23844543, "reported bound")
    print("Polygon upper bound in units of 1e-8:", poly)
    trig = trig_table()
    its = [certify_plane(row, trig, GAMMA) for row in PLANES]
    check(len(its) == 113 and max(its) <= 24, "transfer report")
    print("Transfer rows, nodes, maximum iterations:", len(its), NODES, max(its))


def factors(q):
    out = []
    d = 2
    while d * d <= q:
        if q % d == 0:
            q //= d
            if q % d == 0:
                return None
            out.append(d)
        d += 1
    if q > 1:
        out.append(q)
    return out


def convolve(u, v):
    # A nonnegative ordinary convolution, then fold modulo X^q-1.
    q = len(u)
    check(q == len(v) and min(u) >= 0 and min(v) >= 0, "nonnegative inputs")
    k = max(1, (7 + (sum(u) * sum(v)).bit_length()) // 8)

    def pack(row):
        return int.from_bytes(b"".join(t.to_bytes(k, "little") for t in row), "little")

    data = (pack(u) * pack(v)).to_bytes(2 * q * k, "little")
    z = [int.from_bytes(data[i : i + k], "little") for i in range(0, 2 * q * k, k)]
    return [a + b for a, b in zip(z, z[q:])]


def primitive(u, primes):
    # Circular convolution with the Ramanujan sum.
    n = len(u)
    for p in primes:
        h = n // p
        sums = [sum(u[j::h]) for j in range(h)]
        u = [p * x - sums[j % h] for j, x in enumerate(u)]
    return u


def denominator(q, six=False):
    ps = factors(q)
    check(q % 2 == 1 and ps is not None, "odd squarefree denominator")
    phi = math.prod(p - 1 for p in ps)
    u = [0] * q
    a = 1 % q
    while not u[a]:
        u[a] = 1
        a = 2 * a % q
    check(a == 1 % q, "period")
    m = sum(u)
    p2 = convolve(u, u)
    p3 = convolve(p2, u)
    p4 = convolve(p2, p2)
    p5 = convolve(p2, p3)
    check([sum(x) for x in (p2, p3, p4, p5)] == [m**j for j in range(2, 6)], "mass")
    if six:
        p6 = convolve(p3, p3)
        check(sum(p6) == m**6, "six-digit mass")
        signed = [13 * x - 8 * m * y for x, y in zip(p6, p5)]
        denom = 5 * m**6 * phi**2
    else:
        d, c, b, a = C
        signed = [
            d * m**3 * i + c * m * m * j + b * m * k + a * l for i, j, k, l in zip(p2, p3, p4, p5)
        ]
        denom = M * m**5 * phi**2
    values = primitive(signed, ps)

    def trace(z, s):
        return F(sum(x * y for x, y in zip(z, primitive(z, ps))), s * s * phi * phi)

    return values, denom, trace(u, m), trace(p3, m**3)


def ledger(limit=601, six=False):
    scores = [F(0)] * 2
    t2 = t6 = F(0)
    count = 0
    for q in range(1, limit + 1, 2):
        if q % 3 == 0 or factors(q) is None:
            continue
        count += 1
        u, d, s, t = denominator(q, six)
        v, e, w, z = denominator(3 * q, six)
        t2 += s + w
        t6 += t + z
        row = [e * u[i % q] + d * x for i, x in enumerate(v)]
        check(all(row[(2 * i) % (3 * q)] == x for i, x in enumerate(row)), "doubling permutation")
        check(min(row[1::3]) == min(row[2::3]), "symmetry")
        for j in range(2):
            scores[j] += F(min(row[j::3]), d * e)
    return scores, t2, t6, count


def sqrt_up(f):
    check(f >= 0, "nonnegative tail")
    scale = 10**10
    return F(math.isqrt(f.numerator * scale**2 // f.denominator) + 1, scale)


def basic_sieve():
    prod = F(1)
    for i in range(3, 2001, 2):
        if all(i % p for p in range(2, math.isqrt(i) + 1)):
            prod *= 1 - F(1, (i - 1) ** 2)
    check(prod < F(66021, 100000) and prod * F(194, 100) < F(1281, 1000), "Romanov product")
    old = F(40826, 10000)
    radius = F(789401, 10**6)
    eight = F(4, 1000) + old * radius**6
    seven = eight * (F(136, 10000) + old * radius**4)
    check(F(991922, 10**6) < eight < F(991923, 10**6), "eight-power comparison")
    check(F(1586042, 10**6) < seven < F(1586044, 10**6), "seven-power comparison")

    def test(energy, rad):
        return (F(136, 10000) + energy * rad**4) * (F(4, 1000) + energy * rad**6)

    check(test(F(3236444, 10**6), radius) < 1 < test(F(3236445, 10**6), radius), "energy root")
    check(test(old, F(753589, 10**6)) < 1 < test(old, F(753590, 10**6)), "radius root")
    print("Original eight-power cost < 0.991923, seven-power squared cost > 1.586042")


def shape(cut=F(3, 5)):
    d, c, b, a = [F(x, M) for x in C]
    check(a > 0 and max(d, c, b) < 0 and a + b + c + d == 1, "coefficient signs")
    check(cut > 0 and cut <= 1, "block length")
    for i in range(-50, 100):
        left = F(i, 100)
        right = F(i + 1, 100)
        r2 = F(1, 3 - 2 * right) * cut**2
        s2 = a * a * r2 + 2 * a * b * cut * left + b * b
        check(-d - c * cut + r2 * sqrt_up(s2) < F(17, 100) < H, "middle block")
    check(F(3, 5) + F(2, 5) == 1, "block split")
    # (3 - 2x) |u|^2 <= 1 implies (3 - 2tx) t^2 |u|^2 <= 1.
    # The maximum over x <= 1 of the difference of coefficients is
    # -(1-t)^2(1+2t), an identity of degree three.
    for t in map(F, range(4)):
        check(3 * t * t - 2 * t**3 - 1 == -((1 - t) ** 2) * (1 + 2 * t), "contraction")
        check(1 - (3 - 2 * t) * t * t == (1 - t) ** 2 * (1 + 2 * t), "left endpoint")
    for x, y in tuples(map(F, range(5)), repeat=2):
        r = x * x + y * y
        check((1 - r) ** 2 - r * ((1 - x) ** 2 + y * y) == 1 - (3 - 2 * x) * r, "centered square")
    # Reproduction of cubic values and the Bernstein restriction to an edge.
    # Degree <= 3 separately in each endpoint coordinate and the parameter.
    for coords in tuples(range(4), repeat=4):
        z, w = coords[:2], coords[2:]
        for lam in (F(0), F(1, 3), F(2, 3), F(1)):
            x, y = [(1 - lam) * i + lam * j for i, j in zip(z, w)]
            expected = (
                d + c * x + b * (x * x - y * y) + a * (x**3 - 3 * x * y * y),
                c * y + 2 * b * x * y + a * (3 * x * x * y - y**3),
            )
            image = [polar(*([z] * (3 - j) + [w] * j)) for j in range(4)]
            check(
                expected
                == tuple(
                    sum(
                        math.comb(3, j) * lam**j * (1 - lam) ** (3 - j) * image[j][h]
                        for j in range(4)
                    )
                    for h in (0, 1)
                ),
                "edge identity",
            )


# Affine identities are tested on the origin and a rational basis.
def exponent_checks(beta0=F(4499, 10000), gamma=GAMMA):
    half = F(1, 2)
    check(F(2, 5) <= beta0 < half < gamma, "strict measure saving")
    check(40 * beta0 < 18 and 1 + 2 * beta0 < 2, "Heath-Brown II")
    check(9 * beta0 > 4, "at most eight factors")
    check(F(9, 2) * (half - beta0) == F(22545, 100000) < 1 - F(129, 167), "Heath-Brown III")
    check(F(6, 5) - gamma < 1, "small-height principal contribution")
    check(F(5, 4) - gamma * half < 1, "restricted second moment")
    check(F(1, 5) < beta0 * half and F(6, 5) <= 2, "short factors and height")
    check(half - F(2, 5) > 0 and half - beta0 > 0, "shell interval")
    check(F(38, 167) == 1 - F(129, 167), "density cutoff")
    for beta, r, z, w in ((F(0),) * 4,) + tuple(
        tuple(F(int(i == j)) for i in range(4)) for j in range(4)
    ):
        # Independent variables beta, r, z = 3r-e, w = omega.
        D = r + (w - z) * half
        L = D * half - w * F(1, 4)
        d = half - beta
        c = beta - r
        k = (c + z) * half
        y = 1 - 2 * D
        e = 3 * r - z
        upper = D - r * half
        check(2 * D - e + r == w and 4 * L == e - r, "deficit substitution")
        check(3 - beta - w == F(5, 2) + d - w, "moment objective")
        check(F(1, 2) * (beta - r + z) == k, "short product cap")
        check(y - 2 * c == 2 * d - w + z, "four factors")
        check(y - k - 3 * c * half == 2 * d - w + z * half, "pair versus triple")
        check(D - L - r * half == w * half - z * F(1, 4), "high subset")
        check(5 * L - 2 * D == D * half - 5 * w * F(1, 4), "five factors")
        check(5 * y - 5 * c - 10 * k == 5 * (2 * d - w), "six factors matching")
        check(D - 2 * L == w * half and 4 * L - D == D - w, "six factors remainder")
        check(
            3 * (6 * y - 14 * k) + 5 * (2 * y - 7 * c) == 28 * (2 * d - w) + 7 * z,
            "seven factors, all triples low",
        )
        check(upper - L == w * half - z * F(1, 4), "triple cap")
        check(4 * (L - 3 * D * F(1, 7)) == 2 * D * F(1, 7) - w, "small triple")
        check(r + 2 * z - 4 * w == D - F(9, 2) * w + F(5, 2) * z, "fifth deficit")
        check(6 * (y - 3 * k) + (2 * y - 7 * c) == 16 * d - 8 * w - z, "seven factors partition")
        check((3 * y - 8 * k) + (y - 4 * c) == 8 * d - 4 * w, "eight factors low triples")
        check(
            8 * (D - L - 5 * r * F(1, 8)) == F(9, 2) * w - D - F(5, 2) * z,
            "eight factors complement",
        )
        check(F(1, 2) * (beta + 2 * r + 4 * D - e) == k + 2 * D, "energy cap rearrangement")
    # Exhaust size and covering counts behind the subset comparisons.
    for n, b in ((5, 2), (6, 3), (7, 3), (8, 3), (5, 4)):
        groups = list(combinations(range(n), b))
        for j in range(n):
            check(n * sum(j in g for g in groups) == b * len(groups), "incidence")
    pairs = list(combinations(range(6), 2))
    check(
        all(
            any(set(x).isdisjoint(y) for x, y in combinations(g, 2)) for g in combinations(pairs, 6)
        ),
        "six-vertex matching",
    )
    check(2 * F(9, 2) > 7 and F(9, 2) - F(1, 2) == 4, "seven-factor strict constants")
    check(16 > 8 + 2 and F(9, 2) > F(5, 2), "final comparisons")
    # Degree at most one per independent coordinate in these identities.
    for beta, r, z, w in tuples(map(F, range(2)), repeat=4):
        D = r + (w - z) * half
        check(2 - 2 * D + 4 * beta * D == 2 - 4 * (half - beta) * D, "density exponent")
        check(2 * (1 - D) + 2 * beta == 1 + 2 * beta - 2 * (D - half), "bin count")
        check(2 * (1 - D) + (3 * r - z) - r == 2 - w, "energy per representative")
        check(2 - 1 - beta + 2 - w == F(5, 2) + (half - beta) - w, "fourth moment")
    # Exponents from Gauss weights, the offset integrals and the two moment estimates.
    # Each tuple has entries u, v, log_X f, log_X V, r, e, delta.
    for i in range(-1, 7):
        u, v, f, val, r, en, delta = (F(int(j == i)) for j in range(7))
        mass = f - u + 2 * val + r
        point = f * half + val + r - u - v * half
        check(2 * point + u + v - 1 - delta == mass - 1 - delta + r, "local saving")
        fourth = 2 * f + 4 * val + en - 1 - v - 3 * u
        check(fourth == mass - 1 - u - v + 2 * val + en - r + f - u, "Gauss weights")
        check(2 * u + F(6, 5) * v == 2 * (u + v) - F(4, 5) * v, "density height")
        check(1 - 2 * u - gamma == 2 * (1 - u) - gamma - 1, "principal saving")


def projection_checks():
    # Polynomial verification of the two local Euler identities after clearing denominators.
    for p, x in tuples(range(3, 8), range(5)):
        a = p * (p - 2)
        check(a + 1 == (p - 1) ** 2, "Euler mass")
        check((p - 1 + x) * (p - x) == p * (p - 1) + x - x * x, "convolution Euler factor")
        check((p - 1) * (-1) == -(p - 1) and (p - 1) - (p - 2) == 1, "local unit averages")
    # Check the local Ramanujan average in both divisibility classes and on CRT products.
    for q in (1, 2, 3, 5, 6, 10, 15, 21, 30, 42):
        ps = factors(q)
        mu = (-1) ** len(ps)
        units = [a for a in range(q) if math.gcd(a, q) == 1]
        cq = [math.prod(p - 1 if a % p == 0 else -1 for p in ps) for a in range(q)]
        divisors = [d for d in range(1, q + 1) if q % d == 0]
        for h in range(q):
            total = sum(cq[(a + h) % q] for a in units)
            check(total == mu * cq[h], "mixed numerator average")
            check(
                cq[h] == sum(d * (-1) ** len(factors(q // d)) for d in divisors if h % d == 0),
                "Ramanujan divisors",
            )
    # Pointwise quadratic forms behind projection and subtraction, by interpolation.
    for x, y, u, v in tuples(map(F, range(3)), repeat=4):
        check(
            (x * x + y * y) * (u * u + v * v) - (x * u + y * v) ** 2 == (x * v - y * u) ** 2,
            "projection square",
        )
    for h, c, b, g in tuples(map(F, range(2)), repeat=4):
        check(
            h * (g * b + F(1, 2) - b) - (h - c) * F(1, 4) == h * (g - 1) * b + (h + c) * F(1, 4),
            "diagonal subtraction",
        )
    for j in range(6):
        check(
            sum((-1) ** (i - 1) * math.comb(5, i) * j**i for i in range(1, 6))
            == 1 - (1 - j) ** 5,
            "fivefold identity",
        )


def arithmetic_controls():
    for q in (1, 3, 5, 7, 15, 21, 35):
        ps = factors(q)
        t = [(17 * k * k + 4 * k + 1) % 11 for k in range(q)]
        v = [(3 * k + 7) % 5 for k in range(q)]
        check(
            convolve(t, v) == [sum(t[i] * v[(j - i) % q] for i in range(q)) for j in range(q)],
            "convolution cross-check",
        )
        check(
            primitive(t, ps)
            == [
                sum(
                    t[i] * math.prod(p - 1 if (j - i) % p == 0 else -1 for p in ps)
                    for i in range(q)
                )
                for j in range(q)
            ],
            "primitive projector cross-check",
        )
    a, b, c, d = denominator(1)
    check(a == [b] and c == d == 1, "central atom")
    a, b, c, d = denominator(3)
    f = sum(F(x, M) * F(-1, 2) ** i for i, x in enumerate(C))
    check(
        F(a[0], b) == f * F(1, 8)
        and F(a[1], b) == F(a[2], b) == -f * F(1, 16)
        and f < 0
        and c == F(1, 8)
        and d == F(1, 128),
        "target phase",
    )
    for k in range(1, 10):
        u = [2**j for j in range(1, k + 1)]
        check(all(i % 2 == 0 for i in u) and len(set(u)) == k, "positive exponents")
        check(len({i + j for i in u for j in u}) == k * (k + 1) // 2, "binary pairs")
        for n in range(2, 20, 2):
            check(all((i + j - n) % 2 == 0 for i in u for j in u), "half shift parity")


def budget(data, diagonal=F(1, 4), sieve=F(39171, 10000), factor=H):
    scores, t2, t6, n = data
    check(
        n == 184 and min(scores) > F(94041158, 10**8) and scores[1] > F(101100975, 10**8),
        "arithmetic main sum",
    )
    check(t2 > F(127176265, 10**8) and t6 > F(101267154, 10**8), "traces")
    s = F(1281, 1000) - t2
    t = F(10136, 10000) - t6
    check(s >= 0 and t >= 0, "trace budgets")
    u = sqrt_up(s * t)
    tail = sum(a * b for a, b in zip(map(abs, C), (s, sqrt_up(s * u), u, sqrt_up(u * t)))) * F(1, M)
    base = F(abs(C[0]), M)
    check(base < factor and 0 <= diagonal <= F(1, 4) and sieve > 1, "energy signs")
    cost = (
        factor * (sieve - 1) * F(1281, 1000)
        + (factor * (F(1, 2) - diagonal) + base * diagonal) * LOG_HIGH
    )
    check(tail < F(5493, 10**6) and cost < F(932928, 10**6), "error bounds")
    check(tail < F(549238, 10**8) and cost < F(93292793, 10**8), "reported errors")
    gap = min(scores) - tail - cost
    check(gap > F(199128, 10**8), "reported gap")
    check(F(940411 - 5493 - 932928, 10**6) > F(19, 10000), "rounded budget")
    check(gap > F(19, 10000) and 2 * F(19, 10000) > F(C[-1], 1000 * M), "weighted conclusion")
    return tail, cost, gap


def direct_six_check(q):
    # Recount all ordered tuples at the six small moduli without packed products.
    ps = factors(q)
    digits = sorted({pow(2, i, q) for i in range(1, q + 1)})
    m = len(digits)
    phi = sum(math.gcd(i, q) == 1 for i in range(q))
    cq = [math.prod(p - 1 if i % p == 0 else -1 for p in ps) for i in range(q)]
    signed = [0] * q
    tr2 = tr6 = 0
    for row in tuples(digits, repeat=6):
        s = sum(row)
        signed[s % q] += 13
        signed[(s - row[5]) % q] -= 8
        tr2 += cq[(row[0] - row[1]) % q]
        tr6 += cq[(2 * sum(row[:3]) - s) % q]
    a, b, t2, t6 = denominator(q, six=True)
    den = phi**2 * m**6
    check(t2 == F(tr2, den) and t6 == F(tr6, den), "direct trace enumeration")
    for x in range(q):
        total = sum(t * cq[(j - x) % q] for j, t in enumerate(signed))
        check(F(a[x], b) == F(total, 5 * den), "direct phase enumeration")


def shorter_arguments():
    widened_polygon()
    for q in (1, 3, 5, 7, 15, 21):
        direct_six_check(q)
    scores, t2, t6, count = ledger(7, True)
    check(count == 3 and t2 == F(233, 192) and t6 == F(12083321, 11943936), "short traces")
    check(scores == [F(743202163, 716636160), F(2787279407, 2866544640)], "short phases")
    check(min(scores) > F(972, 1000), "six-power lower bound")
    s2, s6 = F(1281, 1000) - t2, F(10136, 10000) - t6
    s5 = sqrt_up(sqrt_up(s2 * s6) * s6)
    tail = (13 * s6 + 8 * s5) * F(1, 5)
    common = F(29171, 10000) * F(1281, 1000)
    cost = H6 * (common + LOG_HIGH * F(1, 4))
    check(tail < F(13, 1000) and cost < F(943, 1000), "six-power errors")
    gap = F(972 - 13 - 943, 1000)
    check(gap == F(16, 1000) and 2 * gap > F(13, 500), "six powers")
    r = F(4, 5)
    check(r**3 * (13 * r - 8) * F(1, 5) > H6, "seventh power cutoff")
    major = 1 - F(21, 5) * F(136, 10000)
    cost7 = r * H6 * (common + LOG_HIGH * F(1, 2))
    check(major == F(94288, 100000) and cost7 < F(788, 1000), "seven-power budget")
    check(major - F(788, 1000) > F(15, 100) and 2 * F(15, 100) > F(13, 50), "seven powers")
    print("Short arguments: six-power gap > 0.016, seven-power gap > 0.15")


def rejects(test, name):
    try:
        test()
    except RuntimeError:
        return
    raise RuntimeError("negative control escaped: " + name)


def main():
    audit()
    basic_sieve()
    exponent_checks()
    shape()
    geometry()
    projection_checks()
    arithmetic_controls()
    shorter_arguments()
    data = ledger(601)
    tail, cost, gap = budget(data)
    print(
        "184 groups. Lower bounds for the two target classes, scaled by 1e8:",
        *(x.numerator * 10**8 // x.denominator for x in data[0]),
    )
    print(
        "Upper bounds for tail and energy cost, scaled by 1e8:",
        *(ceildiv(x.numerator * 10**8, x.denominator) for x in (tail, cost)),
    )
    print(
        "Lower bound for normalized gap, scaled by 1e8:",
        gap.numerator * 10**8 // gap.denominator,
    )
    rejects(lambda: exponent_checks(gamma=F(1, 2)), "no strict measure saving")
    rejects(lambda: exponent_checks(beta0=F(9, 20)), "density endpoint")
    rejects(lambda: exponent_checks(beta0=F(447, 1000)), "coarse deficit too large")
    rejects(lambda: shape(F(4, 5)), "oversized middle block")
    rejects(lambda: certify_plane((89743, 0, 54000), trig_table(), GAMMA), "false support")
    rejects(lambda: polygon(bound=F(23, 100)), "false cubic bound")
    rejects(lambda: widened_polygon(6931), "insufficient support widening")
    rejects(lambda: denominator(9), "square factor")
    rejects(lambda: budget(data, diagonal=F(0)), "missing diagonal")
    rejects(lambda: budget(data, sieve=F(4)), "weaker sieve")
    bad_scores = [data[0][0] - F(1, 10), data[0][1]]
    rejects(lambda: budget((bad_scores,) + data[1:]), "wrong phase sum")
    print("11 semantic negative controls rejected")
    print("PASS: finite checks for the five-, six- and seven-power arguments")


if __name__ == "__main__":
    main()
