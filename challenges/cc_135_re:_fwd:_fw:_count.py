"""Daily Coding Challenge #135 (2025-12-23) - freeCodeCamp.org."""

# Re: Fwd: Fw: Count
# Given a string representing the subject line of an email, determine how many times the
# email has been forwarded or replied to.
#
# For simplicity, consider an email forwarded or replied to if the string contains any
# of the following markers (case-insensitive):
#
# - "fw:"
# - "fwd:"
# - "re:"
#
# Return the total number of occurrences of these markers.
from pytest import mark

_MARKERS = ('fw:', 'fwd:', 're:')


def email_chain_count(subject: str) -> int:
    """Count the forward and reply markers in an email subject line.

    Matches "fw:", "fwd:", and "re:" case-insensitively. Markers are matched as plain
    substrings, as specified, so "Software:" counts as one because it ends in "re:".

    Args:
        subject: The subject line of the email.

    Returns:
        The total number of marker occurrences.
    """
    normalized = subject.lower()
    return sum(normalized.count(marker) for marker in _MARKERS)


tests = [
    ('Re: Meeting Notes', 1),
    ('Meeting Notes', 0),
    ('Re: re: RE: rE: Meeting Notes', 4),
    ('Re: Fwd: Re: Fw: Re: Meeting Notes', 5),
    (
        're:Ref:fw:re:review:FW:Re:fw:report:Re:FW:followup:re:summary:Fwd:Re:fw:NextStep:RE:FW:re:Project:Fwd:Re:fw:Notes:RE:re:Update:FWD:Re:fw:Summary',
        23,
    ),
]


@mark.parametrize('subject, expected', tests)
def test_email_chain_count(subject: str, expected: int) -> None:
    """Test email_chain_count function."""
    assert email_chain_count(subject) == expected


if __name__ == '__main__':
    subject, expected = tests[4]
    print(email_chain_count(subject))
