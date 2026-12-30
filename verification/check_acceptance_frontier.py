"""Enumerate the Pauli orientations remaining after monitoring."""

from collections import Counter
from fractions import Fraction
from functools import reduce
from itertools import product
from operator import xor


def labels(k):
    counts = Counter(reduce(xor, axes, 0) for axes in product((1, 2, 3), repeat=k))
    return [Fraction(counts[i], 3**k) for i in range(4)]


for k in range(9):
    actual = labels(k)
    m = (k + 1) // 2
    predicted = (1 + Fraction(1, 3**(2*m - 1))) / 4 if k else 1
    assert max(actual) == predicted
    assert actual[0 if k % 2 == 0 else 1] == predicted

assert labels(1)[0] == 0 and labels(2)[0] == Fraction(1, 3)
# No cuts. The zero-product event occurs on one quarter of attempts.
overlap = Fraction(1, 4) + Fraction(1, 4) * max(labels(1))
assert overlap / Fraction(1, 2) == Fraction(2, 3)
print("Nine orientation laws, half acceptance gives conditional fidelity 2/3. OK")
