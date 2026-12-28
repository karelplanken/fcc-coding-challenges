"""Daily Coding Challenge #119 (2025-12-07) - freeCodeCamp.org."""

# String Compression
# Given a string sentence, return a compressed version of the sentence where consecutive
# duplicate words are replaced by the word followed with the number of times it repeats
# in parentheses.
#
# - Only consecutive duplicates are compressed.
# - Words are separated by single spaces.
#
# For example, given "yes yes yes please", return "yes(3) please".
from collections.abc import Iterator
from itertools import groupby

from pytest import mark


def _format_group(word: str, group: Iterator[str]) -> str:
    """Format a group of consecutive duplicate words.

    Args:
        word: The word that is repeated in the group.
        group: An iterator over the consecutive duplicate words.

    Returns:
        The word followed by the count in parentheses if the count is greater than 1,
        otherwise just the word.
    """
    count = sum(1 for _ in group)
    return f'{word}({count})' if count > 1 else word


def compress_string(sentence: str) -> str:
    """Compress a sentence by replacing consecutive duplicate words.

    Only consecutive duplicates are compressed by replacing them with the word
    followed by the count in parentheses.

    Args:
        sentence: A sentence with words separated by single spaces.

    Returns:
        The compressed sentence.
    """
    if not sentence:
        return sentence

    words = sentence.split()

    return ' '.join(_format_group(word, group) for word, group in groupby(words))


tests = [
    ('yes yes yes please', 'yes(3) please'),
    ('I have have have apples', 'I have(3) apples'),
    ('one one three and to the the the the', 'one(2) three and to the(4)'),
    ('route route route route route route tee tee tee tee tee tee', 'route(6) tee(6)'),
]


@mark.parametrize('sentence,expected', tests)
def test_compress_string(sentence: str, expected: str) -> None:
    """Test compress_string function."""
    assert compress_string(sentence) == expected


if __name__ == '__main__':
    sentence, expected = tests[0]
    print(compress_string(sentence))
