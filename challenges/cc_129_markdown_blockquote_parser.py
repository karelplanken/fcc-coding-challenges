"""Daily Coding Challenge #129 (2025-12-17) - freeCodeCamp.org."""

# Markdown Blockquote Parser
# Given a string that includes a blockquote in Markdown, return the equivalent HTML
# string.
#
# A blockquote in Markdown is any line that:
#
# - Starts with zero or more spaces
# - Followed by a greater-than sign (>)
# - Then, one or more spaces
# - And finally, the blockquote text.
#
# Return the blockquote text surrounded by opening and closing HTML blockquote tags.
#
# For example, given "> This is a quote", return <blockquote>This is a
# quote</blockquote>.
#
# Note: The console may not display HTML tags in strings when logging messages. Check
# the browser console to see logs with tags included.
import re

from pytest import mark

pattern = re.compile(r'^ *> +(.*)$')


def parse_blockquote(markdown: str) -> str:
    """Parses a Markdown blockquote and returns the equivalent HTML string.

    Args:
        markdown: The Markdown string containing the blockquote.

    Returns:
        The equivalent HTML string.

    Raises:
        ValueError: If the input string does not match the expected blockquote format.
    """
    match = pattern.match(markdown)
    if not match:
        msg = 'Invalid blockquote format'
        raise ValueError(msg)
    return f'<blockquote>{match.group(1)}</blockquote>'


tests = [
    ('> This is a quote', '<blockquote>This is a quote</blockquote>'),
    (' > This is also a quote', '<blockquote>This is also a quote</blockquote>'),
    ('  >    So  Is  This', '<blockquote>So  Is  This</blockquote>'),
]


@mark.parametrize('markdown, expected', tests)
def test_parse_blockquote(markdown: str, expected: str) -> None:
    """Test parse_blockquote function."""
    assert parse_blockquote(markdown) == expected


if __name__ == '__main__':
    markdwon, expected = tests[0]
    print(parse_blockquote(markdwon))
