"""Rigorous finite checks for a=1, b=+/-1/300, h=0. Standard Python only."""
from math import factorial

SCALE = 10**100
STEPS = 800
# At each step rounding costs <1. A unit input error propagates to
# at most sum_{j>=0} 50^j/j! < 3^50 in the accumulated Taylor sum.
# The omitted tail costs less than one unit, by a geometric bound.
ERROR = (STEPS + 1) * 3**50


def weight(n, k, sign):
    s = 2*k - n
    p = s*s * (900*n + sign*s)
    q = 1800*n*n
    assert 0 <= p <= 50*q
    term = total = SCALE
    for j in range(1, STEPS+1):
        term = term*p // (j*q)
        total += term
        if term == 0:  # later integer recurrence terms also vanish
            break
    return total


def certify(w, offset):
    m = (len(w) - 1 - offset)//2 + 1
    a = [[w[i+j+offset] for i in range(m)] for j in range(m)]
    # The true scaled Hankel matrix differs by operator norm <= m*ERROR.
    # Prove positive definiteness even after subtracting this margin.
    for i in range(m):
        a[i][i] -= m*ERROR
    prev = 1
    for k in range(m):
        pivot = a[k][k]  # leading principal minor of order k+1
        assert pivot > 0
        for i in range(k+1, m):
            for j in range(i, m):
                val, rem = divmod(a[i][j]*pivot-a[i][k]*a[k][j], prev)
                assert rem == 0
                a[i][j] = a[j][i] = val
        prev = pivot
    return m


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that assertions are enabled")
    assert 2*SCALE * 50**(STEPS+1) < factorial(STEPS+1)
    sizes = list(range(1, 25)) + [32, 40, 48, 64, 80, 96]
    matrices = minors = 0
    for n in sizes:
        for sign in [-1, 1]:
            w = [weight(n, k, sign) for k in range(n+1)]
            for r in [0, 1]:
                minors += certify(w, r)
                matrices += 1
    print(len(sizes), "sizes,", matrices, "matrices,", minors, "positive leading minors")
