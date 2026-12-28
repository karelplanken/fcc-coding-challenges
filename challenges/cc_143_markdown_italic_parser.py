"""Daily Coding Challenge #143 (2025-12-31) - freeCodeCamp.org."""

# Markdown Italic Parser
# Given a string that may include some italic text in Markdown, return the equivalent
# HTML string.
#
# - Italic text in Markdown is any text that starts and ends with a single asterisk (*)
#   or a single underscore (_).
# - There cannot be any spaces between the text and the asterisk or underscore, but
#   there can be spaces in the text itself.
# - Convert all italic occurrences to HTML i tags and return the string.
#
# For example, given "*This is italic*", return "<i>This is italic</i>".
#
# Note: The console may not display HTML tags in strings when logging messages. Check
# the browser console to see logs with tags included.
import re

from pytest import mark

_PATTERN = re.compile(
    r"""
    (?<![*\w])    # Not preceded by *, _ or a letter/digit
    ([*_])        # Group 1: the opening delimiter, a single * or _
    (?![*_\s])    # Content does not start with *, _ or whitespace
    (.+?)         # Group 2: the content, as short as possible
    (?<![*_\s])   # Content does not end with *, _ or whitespace
    \1            # Closing delimiter: same character as group 1
    (?![*\w])     # Not followed by *, _ or a letter/digit
    """,
    re.VERBOSE,
)


def parse_italics(markdown: str) -> str:
    """Parse Markdown italic text and convert it to HTML.

    Args:
        markdown: The input text containing Markdown italic text.

    Returns:
        The text with Markdown italic text converted to HTML.
    """
    return _PATTERN.sub(r'<i>\2</i>', markdown)


tests = [
    ('*This is italic*', '<i>This is italic</i>'),
    ('_This is also italic_', '<i>This is also italic</i>'),
    ('*This is not italic *', '*This is not italic *'),
    ('_ This is also not italic_', '_ This is also not italic_'),
    (
        'The *quick* brown fox _jumps_ over the *lazy* dog.',
        'The <i>quick</i> brown fox <i>jumps</i> over the <i>lazy</i> dog.',
    ),
    ('*This is not italic_', '*This is not italic_'),
]


@mark.parametrize('markdown, expected', tests)
def test_parse_italics(markdown: str, expected: str) -> None:
    """Test parse_italics function."""
    assert parse_italics(markdown) == expected


if __name__ == '__main__':
    markdown, expected = tests[0]
    print(parse_italics(markdown))
