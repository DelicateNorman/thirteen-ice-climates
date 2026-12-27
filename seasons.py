"""Enclose annual insolation, edge brackets and slope signs for the four-base example."""

from flint import arb as R, ctx
from itertools import product
import argparse


def need(x):
    if not x:
        raise ArithmeticError("not certified")


def rad(y):
    return R(0, y)


def data(M):
    pi = R.pi()
    s = R(4) / 5
    c = R(3) / 5
    gamma = [(pi * (2 * j + 1) / (2 * M)).cos() for j in range(M)]
    result = []
    for n, sign in [(40, -1), (42, -1), (113, 1), (116, 1)]:
        x = R(n) / 100
        u, v = x.sin(), x.cos()
        # |direction cross orbital normal| at every longitude
        minimum = (s * u - c * v).abs_lower()
        need(minimum > R(".18"))
        integral = R(0)
        slope = R(0)
        for cos in gamma:
            z = s * v * cos - c * u
            y = (1 - z * z).sqrt()
            dz = -s * u * cos - c * v
            integral += y
            slope -= z * dz / y
        S = 4 * integral / (M * pi) + rad(1 / R(M))
        dS = 4 * slope / (M * pi) + rad((1 + 1 / minimum) / M)
        need(sign * dS > R(".06"))
        need((-sign if n in (40, 113) else sign) * (S - 1) > R(".001"))
        result.append((n, S, dS))
    return result


def valid(bits):
    need(len(bits) == 5 and all(i in (0, 1) for i in bits))
    return all((v - u) * s >= 0 for u, v, s in zip(bits, bits[1:], [-1, 1, -1, 1]))


def words():
    good = [b for b in product((0, 1), repeat=5) if valid(b)]
    need(len(good) == 13)
    print("admissible words", " ".join("".join(map(str, w)) for w in good))
    print(
        "counts by number of edges",
        [
            sum(sum(u != v for u, v in zip(w, w[1:])) == k for w in good)
            for k in range(5)
        ],
    )


def constants():
    d = R("1e-6")
    r = R("1e-4")
    pi = R.pi()
    minimum = 4 / pi * R(16) / 25
    need(minimum > R(".81") and 2 / pi < R(".64"))
    need(R("1.30").cos() > R(".26"))
    need(R("1.16").cos() > R(".39"))
    need(2 * r + 4 * d + 8 * (-r / (4 * d)).exp() < R(".00021"))
    need(4 * d**2 / (1 - (r / 2).cos()) < R(".004"))
    need(R(".06") * R("1.16").cos() / R("1.13").cos() > R(".05"))
    need(R(".06") * R(".42").cos() / R(".40").cos() > R(".05"))
    need(30 * (-r / (4 * d)).exp() < R(".001"))
    need((R(".1") / d).exp() > R(10) ** 20)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--claim")
    args = parser.parse_args()
    try:
        if args.claim is not None:
            need(valid(tuple(map(int, args.claim))))
        for bits, M in [(100, 16384), (180, 32768)]:
            ctx.prec = bits
            constants()
            print(bits, M, "annual mean and derivative")
            for j, S, dS in data(M):
                print(j, S.str(12), dS.str(10))
        words()
        if args.claim:
            print("stable word in the proven small-diffusion range", args.claim)
    except (ValueError, ArithmeticError) as err:
        parser.exit(1, f"No certificate: {err}\n")
