"""Tests for saving the description from a challenge Markdown file."""

from typing import TYPE_CHECKING

import pytest

import process_challenge_description as script

if TYPE_CHECKING:
    from pathlib import Path

CHALLENGE = """---
id: abc
title: "Challenge 3: It's Doubling!"
---

# --description--

Given `n`, return twice the number.

- It is an integer, or a whole number.

# --hints--

Not part of the description.
"""
DESCRIPTION = """\
Description of daily coding challenge number 3 (2025-08-13) from freeCodeCamp.org

# It's Doubling!
# Given n, return twice the
# number.
#
# - It is an integer, or a
#   whole number.
"""
OUTPUT_NAME = 'descriptions/cc_003_it_s_doubling_description.md'


@pytest.fixture
def project(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Return a project folder with a line length of 30 and one challenge."""
    monkeypatch.setattr(script, 'PROJECT_ROOT', tmp_path)
    monkeypatch.setattr(script, 'PYPROJECT_TOML', tmp_path / 'pyproject.toml')
    monkeypatch.setattr(script, 'OUTPUT_DIR', tmp_path / 'descriptions')
    (tmp_path / 'descriptions').mkdir()
    (tmp_path / 'pyproject.toml').write_text(
        '[tool.ruff]\nline-length = 30\n', encoding='utf-8'
    )
    (tmp_path / 'challenge.md').write_text(CHALLENGE, encoding='utf-8')
    return tmp_path


def run(project: Path) -> int:
    """Return the exit code of the script for the challenge in the project folder."""
    return script.main(['script', str(project / 'challenge.md')])


def test_saves_the_description(
    project: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """The text is wrapped; the bash script reads the path after 'saved to'."""
    assert run(project) == 0
    assert (project / OUTPUT_NAME).read_text(encoding='utf-8') == DESCRIPTION
    assert capsys.readouterr().out.endswith(f' saved to {OUTPUT_NAME}\n')


@pytest.mark.parametrize(
    ('answer', 'exit_code', 'contents'),
    [
        ('y', 0, DESCRIPTION),
        (' YES ', 0, DESCRIPTION),
        ('n', 1, 'old'),
        ('', 1, 'old'),
    ],
)
def test_overwrites_only_after_confirmation(
    project: Path,
    monkeypatch: pytest.MonkeyPatch,
    answer: str,
    exit_code: int,
    contents: str,
) -> None:
    """Anything but yes keeps the existing file."""
    (project / OUTPUT_NAME).write_text('old', encoding='utf-8')
    monkeypatch.setattr('builtins.input', lambda: answer)
    assert run(project) == exit_code
    assert (project / OUTPUT_NAME).read_text(encoding='utf-8') == contents


def test_no_answer_keeps_the_existing_file(
    project: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Without a terminal there is no answer to read."""

    def no_input() -> str:
        raise EOFError

    (project / OUTPUT_NAME).write_text('old', encoding='utf-8')
    monkeypatch.setattr('builtins.input', no_input)
    assert run(project) == 1
    assert (project / OUTPUT_NAME).read_text(encoding='utf-8') == 'old'


@pytest.mark.parametrize(
    ('old', 'new', 'message'),
    [
        ('---\nid', 'id', 'missing valid frontmatter'),
        ('id: abc', 'id', 'malformed frontmatter line: id'),
        ('title:', 'name:', 'frontmatter is missing title'),
        ('"Challenge 3: It\'s Doubling!"', 'Doubling', 'not a valid quoted string'),
        ('"Challenge 3: It\'s Doubling!"', '3', 'title is not a string'),
        ('Challenge 3:', 'Challenge:', 'title does not match'),
        ('# --description--', '', 'missing section marker: # --description--'),
        ('# --hints--', '', 'missing section marker: # --hints--'),
    ],
)
def test_malformed_challenge_is_reported(
    project: Path,
    capsys: pytest.CaptureFixture[str],
    old: str,
    new: str,
    message: str,
) -> None:
    """Each problem has its own message, and no file is written."""
    contents = CHALLENGE.replace(old, new, 1)
    (project / 'challenge.md').write_text(contents, encoding='utf-8')
    assert run(project) == 1
    assert message in capsys.readouterr().err
    assert not list((project / 'descriptions').iterdir())


@pytest.mark.parametrize(
    ('config', 'message'),
    [
        (None, 'failed to read'),
        ('[tool', 'is invalid'),
        ('[tool.ruff]', 'no line-length'),
        ('[tool.ruff]\nline-length = "88"', 'is not valid'),
        ('[tool.ruff]\nline-length = 1', 'is not valid'),
    ],
)
def test_invalid_config_is_reported(
    project: Path,
    capsys: pytest.CaptureFixture[str],
    config: str | None,
    message: str,
) -> None:
    """The line length has to come from pyproject.toml."""
    if config is None:
        (project / 'pyproject.toml').unlink()
    else:
        (project / 'pyproject.toml').write_text(config, encoding='utf-8')
    assert run(project) == 1
    assert message in capsys.readouterr().err


def test_missing_output_folder_is_reported(
    project: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """The script doesn't create the folder itself."""
    (project / 'descriptions').rmdir()
    assert run(project) == 1
    assert 'output directory does not exist' in capsys.readouterr().err


@pytest.mark.parametrize(
    ('arguments', 'message'),
    [([], 'Usage'), (['a.md', 'b.md'], 'Usage'), (['missing.md'], 'Error: file not')],
)
def test_invalid_arguments_are_reported(
    capsys: pytest.CaptureFixture[str], arguments: list[str], message: str
) -> None:
    """The script needs exactly one argument, an existing file."""
    assert script.main(['script', *arguments]) == 1
    assert capsys.readouterr().err.startswith(message)
