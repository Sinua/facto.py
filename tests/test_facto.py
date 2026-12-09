import itertools
import math
import random

import pytest

from facto import (
    Facto,
    coefficients_to_decimal,
    decimal_to_coefficients,
    facto_from_factoradic,
    next_permutation,
    permutation_from_coefficients,
)


def test_known_values():
    assert decimal_to_coefficients(0) == []
    assert decimal_to_coefficients(15) == [2, 1, 1]
    assert decimal_to_coefficients(463) == [3, 4, 1, 0, 1]
    assert coefficients_to_decimal([2, 1, 1]) == 15


def test_round_trip():
    for k in range(5000):
        assert coefficients_to_decimal(decimal_to_coefficients(k)) == k


@pytest.mark.parametrize("bad", [[-1, 0], [3, 0], [1.0]])
def test_invalid_coefficients(bad):
    with pytest.raises((ValueError, TypeError)):
        coefficients_to_decimal(bad)


@pytest.mark.parametrize("n", range(0, 7))
@pytest.mark.parametrize("reference", ["sorted", "shuffled"])
def test_permutations_match_itertools(n, reference):
    items = list(range(n))
    if reference == "shuffled":
        random.Random(n).shuffle(items)
    expected = list(itertools.permutations(items))
    original = list(items)
    for k, perm in enumerate(expected):
        assert tuple(permutation_from_coefficients(items, decimal_to_coefficients(k))) == perm
    assert items == original  # input not mutated


def test_too_many_coefficients():
    with pytest.raises(ValueError):
        permutation_from_coefficients([1, 2, 3], [1, 0, 0])


@pytest.mark.parametrize("n", range(0, 7))
def test_next_permutation_walks_lexicographic_order(n):
    perm = list(range(n))
    seen = [tuple(perm)]
    for _ in range(math.factorial(n) - 1):
        seen.append(tuple(next_permutation(perm)))
    assert seen == list(itertools.permutations(range(n)))
    assert next_permutation(perm) == list(range(n))[::-1]  # last one stays put


def test_facto_class():
    assert str(Facto(0)) == "0"
    assert str(Facto(15)) == "2:1:1"
    assert repr(Facto(15)) == "Facto(15)"
    assert facto_from_factoradic([1, 1]) == Facto(3)
    assert Facto(3) + Facto(4) == Facto(7)
    assert Facto(7) - Facto(4) == Facto(3)
    assert Facto(3) * Facto(4) == Facto(12)
    assert Facto(7) // Facto(2) == Facto(3)
    assert int(Facto(5)) == 5


@pytest.mark.parametrize("expr, error", [
    (lambda: Facto(-1), ValueError),
    (lambda: Facto(True), TypeError),
    (lambda: Facto(1.5), TypeError),
    (lambda: Facto(1) - Facto(2), ValueError),
    (lambda: Facto(1) // Facto(0), ZeroDivisionError),
    (lambda: Facto(1) + 1, TypeError),
])
def test_facto_errors(expr, error):
    with pytest.raises(error):
        expr()
