from .segment import SegmentTree


def _check_non_negative_int(value, what):
    if not isinstance(value, int) or isinstance(value, bool):
        raise TypeError(f"{what} must be an int, got {type(value).__name__}")
    if value < 0:
        raise ValueError(f"{what} must be non-negative, got {value}")


def coefficients_to_decimal(coefficients):
    """[2, 1, 1] -> 15. Digits are most significant first; the 0! digit is omitted."""
    decimal = 0
    factorial = 1
    for place, digit in enumerate(reversed(coefficients), start=1):
        _check_non_negative_int(digit, "Coefficient")
        if digit > place:
            raise ValueError(f"Coefficient {digit} is too large for the {place}! place (max {place})")
        factorial *= place
        decimal += digit * factorial
    return decimal


def decimal_to_coefficients(decimal):
    """15 -> [2, 1, 1]. 0 -> []."""
    _check_non_negative_int(decimal, "Decimal")
    coefficients = []
    base = 2
    while decimal:
        decimal, remainder = divmod(decimal, base)
        coefficients.append(remainder)
        base += 1
    coefficients.reverse()
    return coefficients


def facto_from_factoradic(coefficients):
    return Facto(coefficients_to_decimal(coefficients))


def next_permutation(perm):
    """Advance perm to the next lexicographic permutation, in place, and return it.

    Returns perm unchanged if it is already the last permutation.
    """
    i = len(perm) - 2
    while i >= 0 and perm[i] >= perm[i + 1]:
        i -= 1
    if i < 0:
        return perm
    j = len(perm) - 1
    while perm[j] <= perm[i]:
        j -= 1
    perm[i], perm[j] = perm[j], perm[i]
    perm[i + 1:] = reversed(perm[i + 1:])
    return perm


def permutation_from_coefficients(reference_list, coefficients):
    """Return the permutation of reference_list that the factoradic digits point to, in O(n log n).

    Permutations are numbered in the same order as itertools.permutations, so for a
    sorted list this is lexicographic order. reference_list is not modified.
    """
    n = len(reference_list)
    if len(coefficients) > max(n - 1, 0):
        raise ValueError(f"{len(coefficients)} digits is too many for a list of {n} items")
    coefficients_to_decimal(coefficients)  # validates every digit

    digits = [0] * (n - 1 - len(coefficients)) + list(coefficients) + [0]
    available = SegmentTree(n)
    return [reference_list[available.take(d)] for d in digits[:n]]


class Facto:
    """A non-negative integer that prints in factoradic, e.g. Facto(15) -> 2:1:1."""

    def __init__(self, decimal):
        _check_non_negative_int(decimal, "Facto value")
        self.decimal = decimal

    def get_integer(self):
        return self.decimal

    def get_coefficients(self):
        return decimal_to_coefficients(self.decimal)

    def __int__(self):
        return self.decimal

    def __index__(self):
        return self.decimal

    def __eq__(self, other):
        return isinstance(other, Facto) and self.decimal == other.decimal

    def __hash__(self):
        return hash(self.decimal)

    def __add__(self, other):
        if not isinstance(other, Facto):
            return NotImplemented
        return Facto(self.decimal + other.decimal)

    def __sub__(self, other):
        if not isinstance(other, Facto):
            return NotImplemented
        return Facto(self.decimal - other.decimal)  # raises ValueError if negative

    def __mul__(self, other):
        if not isinstance(other, Facto):
            return NotImplemented
        return Facto(self.decimal * other.decimal)

    def __floordiv__(self, other):
        if not isinstance(other, Facto):
            return NotImplemented
        return Facto(self.decimal // other.decimal)  # ZeroDivisionError on 0

    def __str__(self):
        return ":".join(map(str, self.get_coefficients())) or "0"

    def __repr__(self):
        return f"Facto({self.decimal})"
