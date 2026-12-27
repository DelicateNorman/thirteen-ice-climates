"""Independent seasonal quadrature, finite-diffusion shooting, and limiting climates."""

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import root, brentq
from itertools import product
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle


def need(x):
    if not x:
        raise ArithmeticError("diagnostic failed")


def orbital(phi):
    # First average the absolute cosine over the day at a given orbital phase.
    def fun(v):
        y = 0.8 * np.sin(v)
        a = np.cos(phi) * np.sqrt(1 - y * y)
        b = abs(np.sin(phi)) * y
        if b >= a:
            return b
        return 2 / np.pi * (np.sqrt(a * a - b * b) + b * np.arcsin(b / a))

    p = np.arcsin(min(1.0, np.cos(phi) / 0.8))
    return (
        4 / np.pi * quad(fun, 0, np.pi / 2, points=[p], epsabs=3e-13, epsrel=3e-13)[0]
    )


def wall(d):
    angles = np.cos(np.pi * (np.arange(512) + 0.5) / 512)

    def f(phi, u):
        m, y, a = u
        sunlight = (
            4
            / np.pi
            * np.sqrt(
                np.maximum(0, 1 - (0.8 * np.cos(phi) * angles - 0.6 * np.sin(phi)) ** 2)
            ).mean()
        )
        return [
            (1 - m * m) / d + np.tan(phi) * m,
            m / d,
            (sunlight - m * a) / d + np.tan(phi) * a,
        ]

    start = 1e-7
    pole = orbital(np.pi / 2)
    r = start / (2 * d)
    sol = solve_ivp(
        f,
        [-np.pi / 2 + start, 1.26],
        [r, 0, r * pole],
        dense_output=True,
        method="DOP853",
        atol=2e-13,
        rtol=2e-12,
        max_step=d,
    )
    need(sol.success)
    return sol.sol


def edges(x, bits, d, sol):
    m, y, a = sol(x)
    m_right, z, b = sol(-x)
    w = np.cos(x)
    jumps = np.diff(bits) / 2
    left = a * (1 + bits[0]) / 2
    right = b * (1 + bits[-1]) / 2
    g = 1 / (d * w * (m + m_right))
    G = np.diag(g)
    for i in range(len(x)):
        for j in range(len(x)):
            if i > j:
                left[i] += jumps[j] * (a[i] - w[j] / w[i] * np.exp(y[j] - y[i]) * a[j])
            if i < j:
                right[i] -= jumps[j] * (b[i] - w[j] / w[i] * np.exp(z[j] - z[i]) * b[j])
                G[i, j] = G[j, i] = g[j] * np.exp(y[i] - y[j])
    T = (left + right) / (m + m_right)
    slope = (m * T - left) / d
    samples = np.array([orbital(t) for t in x])
    H = np.diag(abs(slope) / (0.5 * w * samples)) - G
    return T - 0.75, slope, np.linalg.eigvalsh(H)


def solve():
    s = brentq(lambda x: orbital(x) - 1, 0.4, 0.42)
    p = brentq(lambda x: orbital(x) - 1, 1.13, 1.16)
    positions = np.array([-p, -s, s, p])
    print("limiting positions", positions)
    for angle in (0.40, 0.42, 0.6, 1.13, 1.16):
        print("season", angle, orbital(angle))
    words = [
        x
        for x in product((0, 1), repeat=5)
        if all(y >= 0 for y in np.diff(x) * np.array([-1, 1, -1, 1]))
    ]
    need(len(words) == 13)
    for d in (0.006, 0.003):
        sol = wall(d)
        for word in words:
            jumps = np.diff(word)
            initial = positions[jumps != 0]
            if not len(initial):
                continue
            bits = np.array([word[0]] + [word[j + 1] for j, k in enumerate(jumps) if k])
            res = root(lambda x: edges(x, bits, d, sol)[0], initial, tol=1e-10)
            val, slope, eigs = edges(res.x, bits, d, sol)
            need(
                np.max(abs(val)) < 1e-9
                and np.all(slope * np.diff(bits) > 0)
                and eigs.min() > 0
            )
            print(
                "shoot",
                d,
                "".join(map(str, word)),
                res.x,
                "least eigenvalue",
                round(eigs.min(), 7),
            )
    return words, positions


def plot(words, edges):
    fig, ax = plt.subplots(figsize=(12, 5.45))
    ax.set(xlim=(0, 14), ylim=(0, 6.35), aspect="equal")
    ax.axis("off")
    ink = "#132d48"
    water = "#136884"
    ice = "#cfecf3"
    fig.subplots_adjust(left=0.01, right=0.99, bottom=0.01, top=0.99)
    ax.text(
        0.25,
        6.06,
        "Thirteen climates under the same sun",
        fontsize=22,
        weight="bold",
        color=ink,
        va="center",
    )
    ax.text(
        0.27,
        5.56,
        "Limiting ice patterns as diffusion tends to zero  /  north up  /  codes read south to north",
        fontsize=12,
        color="#384d59",
    )
    words = sorted(words, key=lambda z: sum(x != y for x, y in zip(z, z[1:])))
    ys = np.sin(np.r_[-np.pi / 2, edges, np.pi / 2])
    for j, word in enumerate(words):
        x, y = (1 + 2 * j, 4.33) if j < 7 else (2 + 2 * (j - 7), 1.9)
        R = 0.81
        clip = Circle((x, y), R, transform=ax.transData)
        for i, b in enumerate(word):
            part = Rectangle(
                (x - R, y + R * ys[i] - 0.0008),
                2 * R,
                R * (ys[i + 1] - ys[i]) + 0.0016,
                color=water if b else ice,
                lw=0,
            )
            part.set_clip_path(clip)
            ax.add_patch(part)
        ax.add_patch(Circle((x, y), R, fill=False, color=ink, lw=1.1))
        ax.text(
            x,
            y - 1.12,
            "".join(map(str, word)),
            ha="center",
            color=ink,
            fontsize=15,
            family="monospace",
        )
    for x, c, label in [(5.3, ice, "0   Ice"), (7.55, water, "1   Water")]:
        ax.add_patch(Circle((x, 0.26), 0.13, facecolor=c, edgecolor=ink, lw=0.7))
        ax.text(x + 0.24, 0.26, label, fontsize=13, va="center", color=ink)
    fig.savefig("climates.png", dpi=160)


if __name__ == "__main__":
    plot(*solve())
