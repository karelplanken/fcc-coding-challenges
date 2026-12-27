"""Tests for turning a solved challenge into a review prompt."""

from typing import TYPE_CHECKING

import pytest

import assemble_prompt_for_feedback_on_fccdcc as prompt

if TYPE_CHECKING:
    from pathlib import Path

HEADER = '"""Daily Coding Challenge #3 (2025-08-13) - freeCodeCamp.org."""'
SOLVED = f"""{HEADER}

# Doubling
# Return twice the number.
#
# - It is an integer.
from pytest import mark


def double(n: int) -> int:
    return 2 * n


tests = [
    (1, 2),
]
"""


def test_splits_a_solved_challenge() -> None:
    """The parts of the file end up in the right place."""
    parts = prompt.parse_challenge_file(SOLVED)
    assert parts.challenge_name == 'Doubling'
    assert parts.description == 'Return twice the number.\n\n- It is an integer.'
    assert parts.solution.startswith('from pytest')
    assert parts.solution.endswith('return 2 * n')
    assert parts.tests == 'tests = [\n    (1, 2),\n]'


@pytest.mark.parametrize(
    ('contents', 'message'),
    [
        ('', 'empty challenge file'),
        ('# something else', 'invalid challenge header'),
        (HEADER, 'section boundaries'),
        (f'{HEADER}\n\nimport re\ntests = []', 'invalid challenge name line'),
    ],
)
def test_malformed_file_is_reported(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    contents: str,
    message: str,
) -> None:
    """Each problem has its own message, on stderr."""
    path = tmp_path / 'cc.py'
    path.write_text(contents, encoding='utf-8')
    assert prompt.main(['prompt', str(path)]) == 1
    captured = capsys.readouterr()
    assert not captured.out
    assert message in captured.err


def test_prints_the_prompt(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """The bash script takes the prompt from stdout."""
    path = tmp_path / 'cc.py'
    path.write_text(SOLVED, encoding='utf-8')
    assert prompt.main(['prompt', str(path)]) == 0
    output = capsys.readouterr().out
    assert 'Doubling' in output
    assert 'return 2 * n' in output


@pytest.mark.parametrize('arguments', [[], ['missing.py']])
def test_missing_file_is_reported(
    capsys: pytest.CaptureFixture[str], arguments: list[str]
) -> None:
    """No argument and no such file are both errors."""
    assert prompt.main(['prompt', *arguments]) == 1
    assert capsys.readouterr().err.startswith('Error')
