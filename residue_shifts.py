"""Integer labels on a prime-length array: find all label-preserving multipliers."""

from math import isqrt
from typing import Sequence


def _factors(n: int) -> list[int]:
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d = 3 if d == 2 else d + 2
    if n != 1:
        out.append(n)
    return out


def _generator(p: int) -> int:
    if p < 2 or any(p % d == 0 for d in range(2, isqrt(p) + 1)):
        raise ValueError("the number of labels must be prime")
    if p == 2:
        return 1
    factors = _factors(p - 1)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in factors):
            return g
    raise ArithmeticError("no multiplicative generator")


def _period(word: list[int]) -> int:
    """Length of the shortest exactly repeating block in a nonempty word."""
    n = len(word)
    pi = [0] * n
    for i in range(1, n):
        j = pi[i - 1]
        while j and word[i] != word[j]:
            j = pi[j - 1]
        if word[i] == word[j]:
            j += 1
        pi[i] = j
    k = n - pi[-1]
    return n if n % k else k


def multipliers(labels: Sequence[int]) -> list[int]:
    """Return ascending 1 <= a < p preserving every label under i -> a*i mod p.

    p = len(labels) must be prime. The label at zero is immaterial. Labels
    are integers of any magnitude; no hash, reduction or rounding is applied.
    """
    p = len(labels)
    g = _generator(p)
    word = []
    index = 1
    for _ in range(p - 1):
        word.append(labels[index])
        index = index * g % p
    k = _period(word)
    step = pow(g, k, p)
    marked = bytearray(p)
    for _ in range((p - 1) // k):
        marked[index] = 1
        index = index * step % p
    return [i for i, flag in enumerate(marked) if flag]
