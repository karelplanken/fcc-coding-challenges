"""Daily Coding Challenge #128 (2025-12-16) - freeCodeCamp.org."""

# Consonant Count
# Given a string and a target number, determine whether the string contains exactly the
# target number of consonants.
#
# - Consonants are all alphabetic characters except "a", "e", "i", "o", and "u" in any
#   case.
# - Ignore digits, punctuation, spaces, and other non-letter characters when counting.
import string

from pytest import mark

_VOWELS = frozenset('aeiouAEIOU')
_CONSONANTS = frozenset(string.ascii_letters) - _VOWELS  # ASCII-only by design


def has_consonant_count(text: str, target: int) -> bool:
    """Determines whether a string contains exactly the target number of consonants.

    Args:
        text: The string to check.
        target: The target number of consonants.

    Returns:
        True if the string contains exactly the target number of consonants, False
        otherwise.
    """
    return sum(char in _CONSONANTS for char in text) == target


tests = [
    ('helloworld', 7, True),
    ('eieio', 5, False),
    ('freeCodeCamp Rocks!', 11, True),
    ('Th3 Qu!ck Br0wn F0x Jump5 0ver Th3 L@zy D0g.', 24, False),
    ('Th3 Qu!ck Br0wn F0x Jump5 0ver Th3 L@zy D0g.', 23, True),
]


@mark.parametrize('text, target, expected', tests)
def test_has_consonant_count(text: str, target: int, expected: bool) -> None:
    """Test has_consonant_count function."""
    assert has_consonant_count(text, target) == expected


if __name__ == '__main__':
    text, target, expected = tests[0]
    has_consonant_count(text, target)
