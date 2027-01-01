"""Extract the description from a challenge Markdown file and save it."""

import ast
import re
import sys
import tomllib
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path
from textwrap import TextWrapper
from typing import Final

SERIES_START: Final[date] = date(2025, 8, 11)
PROJECT_ROOT: Final[Path] = Path(__file__).resolve().parent.parent
PYPROJECT_TOML: Final[Path] = PROJECT_ROOT / 'pyproject.toml'
OUTPUT_DIR: Final[Path] = PROJECT_ROOT / 'descriptions'
OUTPUT_NAME_TEMPLATE: Final[str] = 'cc_{number:03d}_{title}_description.md'
USAGE: Final[str] = 'Usage: uv run scripts/process_challenge_description.py FILE'
FRONTMATTER_PATTERN: Final[re.Pattern[str]] = re.compile(
    r'\A---\n(?P<frontmatter>.*?)\n---\n(?P<body>.*)\Z',
    re.DOTALL,
)
TITLE_PATTERN: Final[re.Pattern[str]] = re.compile(
    r'^Challenge (?P<number>\d+): (?P<title>.+)$'
)

DESCRIPTION_MARKER: Final[str] = '# --description--'
HINTS_MARKER: Final[str] = '# --hints--'
COMMENT_PREFIX: Final[str] = '# '

ARGV_LENGTH: Final[int] = 2  # script name and one argument


@dataclass(frozen=True)
class ChallengeMetadata:
    """Metadata for a daily coding challenge."""

    number: int
    title: str
    challenge_date: date


def _normalize_newlines(text: str) -> str:
    return text.replace('\r\n', '\n').replace('\r', '\n')


def _challenge_date_from_number(number: int) -> date:
    return SERIES_START + timedelta(days=number - 1)


def _load_comment_line_width() -> int:
    try:
        with PYPROJECT_TOML.open('rb') as config_file:
            config = tomllib.load(config_file)
        line_length = config['tool']['ruff']['line-length']
    except OSError as error:
        msg = f'failed to read {PYPROJECT_TOML}'
        raise ValueError(msg) from error
    except tomllib.TOMLDecodeError as error:
        msg = f'{PYPROJECT_TOML} is invalid: {error}'
        raise ValueError(msg) from error
    except KeyError as error:
        msg = f'no line-length under [tool.ruff] in {PYPROJECT_TOML}'
        raise ValueError(msg) from error

    if not isinstance(line_length, int) or line_length < len(COMMENT_PREFIX):
        msg = f'line-length in {PYPROJECT_TOML} is not valid'
        raise ValueError(msg)

    return line_length


def _parse_frontmatter(contents: str) -> tuple[ChallengeMetadata, str]:
    match = FRONTMATTER_PATTERN.fullmatch(_normalize_newlines(contents))
    if match is None:
        msg = 'input is missing valid frontmatter'
        raise ValueError(msg)

    frontmatter = match.group('frontmatter')
    title_value: str | None = None

    for line in frontmatter.splitlines():
        key, separator, value = line.partition(':')
        if not separator:
            msg = f'malformed frontmatter line: {line}'
            raise ValueError(msg)
        if key.strip() == 'title':
            try:
                parsed_value = ast.literal_eval(value.strip())
            except (SyntaxError, ValueError) as error:
                msg = 'frontmatter title is not a valid quoted string'
                raise ValueError(msg) from error
            if not isinstance(parsed_value, str):
                msg = 'frontmatter title is not a string'
                raise ValueError(msg)
            title_value = parsed_value
            break

    if title_value is None:
        msg = 'frontmatter is missing title'
        raise ValueError(msg)

    title_match = TITLE_PATTERN.fullmatch(title_value)
    if title_match is None:
        msg = 'frontmatter title does not match "Challenge NNN: Title"'
        raise ValueError(msg)

    challenge_number = int(title_match.group('number'))
    challenge_title = title_match.group('title')

    return (
        ChallengeMetadata(
            number=challenge_number,
            title=challenge_title,
            challenge_date=_challenge_date_from_number(challenge_number),
        ),
        match.group('body'),
    )


def _output_path_for(metadata: ChallengeMetadata) -> Path:
    title_snake_case = re.sub(r'[^a-zA-Z0-9]+', '_', metadata.title).strip('_').lower()
    return OUTPUT_DIR / OUTPUT_NAME_TEMPLATE.format(
        number=metadata.number, title=title_snake_case
    )


def _prompt_for_overwrite(output_path: Path) -> None:
    if not output_path.exists():
        return

    relative_path = output_path.relative_to(PROJECT_ROOT)
    msg = f'output file already exists: {relative_path}'

    try:
        print(
            f'Overwrite {relative_path}? [y/N]: ',
            end='',
            file=sys.stderr,
            flush=True,
        )
        answer = input()
    except EOFError as error:
        raise ValueError(msg) from error

    if answer.strip().lower() not in {'y', 'yes'}:
        raise ValueError(msg)


def _extract_section(text: str, start_marker: str, end_marker: str) -> str:
    start_index = text.find(start_marker)
    if start_index == -1:
        msg = f'missing section marker: {start_marker}'
        raise ValueError(msg)

    content_start = start_index + len(start_marker)
    end_index = text.find(end_marker, content_start)
    if end_index == -1:
        msg = f'missing section marker: {end_marker}'
        raise ValueError(msg)

    return text[content_start:end_index].strip()


def _extract_description(body: str) -> str:
    return _extract_section(body, DESCRIPTION_MARKER, HINTS_MARKER)


def _render_description(description: str, comment_line_width: int) -> str:
    rendered_lines: list[str] = []

    for line in description.splitlines():
        if not line:
            rendered_lines.append('#')
            continue
        # Remove backticks used in the markdown description, since they are not needed
        # in the Python comment
        comment_line = line.replace('`', '')

        initial_prefix = COMMENT_PREFIX
        subsequent_prefix = COMMENT_PREFIX

        if comment_line.startswith('- '):
            initial_prefix = '# - '
            subsequent_prefix = '#   '
            comment_line = comment_line[2:]

        wrapper = TextWrapper(
            width=comment_line_width,
            initial_indent=initial_prefix,
            subsequent_indent=subsequent_prefix,
            break_long_words=False,
            break_on_hyphens=False,
        )
        rendered_lines.extend(wrapper.wrap(comment_line))

    return '\n'.join(rendered_lines)


def _render_output_file(
    metadata: ChallengeMetadata,
    description: str,
    comment_line_width: int,
) -> str:
    return (
        f'Description of daily coding challenge number {metadata.number} '
        f'({metadata.challenge_date.isoformat()}) from freeCodeCamp.org\n\n'
        f'# {metadata.title}\n'
        f'{_render_description(description, comment_line_width)}\n'
    )


def _write_output(output_path: Path, contents: str) -> None:
    if not OUTPUT_DIR.is_dir():
        msg = f'output directory does not exist: {OUTPUT_DIR}'
        raise ValueError(msg)
    output_path.write_text(contents, encoding='utf-8')


def _output_to_file(
    metadata: ChallengeMetadata, description: str, comment_line_width: int
) -> Path:
    output_path = _output_path_for(metadata)
    _prompt_for_overwrite(output_path)

    rendered_output = _render_output_file(
        metadata=metadata,
        description=description,
        comment_line_width=comment_line_width,
    )
    _write_output(output_path, rendered_output)
    return output_path.relative_to(PROJECT_ROOT)


def main(argv: list[str]) -> int:
    """Save the description from a challenge Markdown file.

    The description is written to a Markdown file in ``OUTPUT_DIR``, named after the
    challenge number and title. An existing file is only overwritten after the user
    confirms.

    Args:
        argv: The script name and the path to the challenge Markdown file.

    Returns:
        0 if successful, 1 if an error occurred.
    """
    if len(argv) != ARGV_LENGTH:
        print(USAGE, file=sys.stderr)
        return 1

    input_path = Path(argv[1])

    try:
        raw_contents = input_path.read_text(encoding='utf-8')
        metadata, body = _parse_frontmatter(raw_contents)
        description = _extract_description(body)
        comment_line_width = _load_comment_line_width()
        output_path = _output_to_file(metadata, description, comment_line_width)
    except FileNotFoundError:
        print(f'Error: file not found: {input_path}', file=sys.stderr)
        return 1
    except (OSError, ValueError) as error:
        print(f'Error: {error}', file=sys.stderr)
        return 1

    print(
        f'✓ Challenge #{metadata.number:03d} "{metadata.title}" saved to {output_path}'
    )
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
