"""Daily Coding Challenge #116 (2025-12-04) - freeCodeCamp.org."""

# Permutation Count
# Given a string, return the number of distinct permutations that can be formed from its
# characters.
#
# - A permutation is any reordering of the characters in the string.
# - Do not count duplicate permutations.
# - If the string contains repeated characters, repeated arrangements should only be
#   counted once.
# - The string will contain only letters (A-Z, a-z).
#
# For example, given "abb", return 3 because there's three unique ways to arrange the
# letters: "abb", "bab", and "bba".
from collections import Counter
from math import factorial, prod

from pytest import mark


def count_permutations(s: str) -> int:
    """Return the number of distinct permutations of the characters in s.

    Uses the multinomial coefficient n! / (k1! * k2! * ... * km!), where
    k_i is the multiplicity of each distinct character. Runs in O(n) time
    and O(m) space for m distinct characters; nothing is enumerated.

    Args:
        s: The input string. Matching is case-sensitive ("A" != "a").

    Returns:
        The number of distinct arrangements of the characters in s.
    """
    counts = Counter(s)
    return factorial(len(s)) // prod(factorial(k) for k in counts.values())


tests = [('abb', 3), ('abc', 6), ('racecar', 630), ('freecodecamp', 39916800)]


@mark.parametrize('s,expected', tests)
def test_count_permutations(s: str, expected: int) -> None:
    """Test count_permutations function."""
    assert count_permutations(s) == expected


if __name__ == '__main__':
    s, expected = tests[0]
    print(count_permutations(s))
