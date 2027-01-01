"""Get the URL of the challenge.md file for a given challenge number or date."""

import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import date
from typing import Final

SERIES_START: Final[date] = date(2025, 8, 11)
SERIES_END: Final[date] = date(2026, 8, 10)
MINIMUM_CHALLENGE_NUMBER: Final[int] = 1
MAXIMUM_CHALLENGE_NUMBER: Final[int] = 365
DATE_PATTERN: Final[re.Pattern[str]] = re.compile(r'^\d{4}-\d{2}-\d{2}$')
NUMBER_PATTERN: Final[re.Pattern[str]] = re.compile(r'^\d+$')
GITHUB_SEARCH_URL_TEMPLATE: Final[str] = (
    'https://api.github.com/search/code'
    '?q=dashedName:+challenge-{number}+repo:freeCodeCamp/freeCodeCamp'
)
GITHUB_CONTENTS_URL_TEMPLATE: Final[str] = (
    'https://api.github.com/repos/freeCodeCamp/freeCodeCamp/contents/{path}'
)

PYTHON_CHALLENGE_PATH_SEGMENT: Final[str] = 'daily-coding-challenges-python'
USAGE: Final[str] = (
    'Usage: uv run scripts/get_challenge_url.py [YYYY-MM-DD|NUMBER]\n'
    f'Date must be in the range {SERIES_START.isoformat()} to '
    f'{SERIES_END.isoformat()}.\n'
    f'Number must be in the range {MINIMUM_CHALLENGE_NUMBER} to '
    f'{MAXIMUM_CHALLENGE_NUMBER}.'
)

ARGV_LENGTH: Final[int] = 2  # script name and one argument


def _challenge_number_for_date(target_date: date) -> int:
    return (target_date - SERIES_START).days + 1


def _parse_target_number(argv: list[str]) -> int:
    if len(argv) != ARGV_LENGTH:
        raise ValueError(USAGE)

    argument = argv[1]
    target_number = None

    if DATE_PATTERN.fullmatch(argument):
        target_date = date.fromisoformat(argument)
        target_number = _challenge_number_for_date(target_date)
    elif NUMBER_PATTERN.fullmatch(argument):
        target_number = int(argument)

    if (
        not isinstance(target_number, int)
        or not MINIMUM_CHALLENGE_NUMBER <= target_number <= MAXIMUM_CHALLENGE_NUMBER
    ):
        raise ValueError(USAGE)

    return target_number


def _get_fcc_github_token() -> str:
    fcc_github_token = os.environ.get('FCC_GITHUB_TOKEN')
    if not fcc_github_token:
        msg = 'FCC_GITHUB_TOKEN is not set'
        raise ValueError(msg)
    return fcc_github_token


def _read_json_response(url: str, fcc_github_token: str) -> object:
    # The URL always starts with https://api.github.com/
    request = urllib.request.Request(  # ruff: ignore[suspicious-url-open-usage]
        url,
        headers={
            'Authorization': f'token {fcc_github_token}',
            'Accept': 'application/vnd.github+json',
        },
    )
    try:
        with urllib.request.urlopen(request) as response:  # ruff: ignore[suspicious-url-open-usage]
            return json.loads(response.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        print(f'HTTP {e.code}: {e.reason}', file=sys.stderr)
        print(f'Remaining: {e.headers.get("X-RateLimit-Remaining")}', file=sys.stderr)
        print(f'Reset: {e.headers.get("X-RateLimit-Reset")}', file=sys.stderr)
        print(f'Body: {e.read().decode("utf-8")}', file=sys.stderr)
        raise


def _extract_python_challenge_path(response_data: object) -> str:
    match response_data:
        case {'items': [*items]}:
            for item in items:
                match item:
                    case {'path': str(path)} if PYTHON_CHALLENGE_PATH_SEGMENT in path:
                        return path

    msg = 'unexpected response from GitHub search API'
    raise ValueError(msg)


def _extract_download_url(response_data: object) -> str:
    match response_data:
        case {'download_url': str(download_url)} if download_url:
            return download_url

    msg = 'unexpected response from GitHub contents API'
    raise ValueError(msg)


def _find_download_url(target_number: int, fcc_github_token: str) -> str:
    search_url = GITHUB_SEARCH_URL_TEMPLATE.format(number=target_number)
    search_response = _read_json_response(search_url, fcc_github_token)
    challenge_path = _extract_python_challenge_path(search_response)

    contents_url = GITHUB_CONTENTS_URL_TEMPLATE.format(path=challenge_path)
    contents_response = _read_json_response(contents_url, fcc_github_token)
    return _extract_download_url(contents_response)


def main(argv: list[str]) -> int:
    """Print the download URL of a challenge Markdown file on GitHub.

    The caller fetches the file itself.

    Args:
        argv: The script name and a challenge number or date.

    Returns:
        0 if successful, 1 if an error occurred.
    """
    try:
        target_number = _parse_target_number(argv)
        fcc_github_token = _get_fcc_github_token()
        download_url = _find_download_url(target_number, fcc_github_token)
    except ValueError as error:
        print(error, file=sys.stderr)
        return 1
    except OSError as error:
        print(f'Error: failed to query GitHub API: {error}', file=sys.stderr)
        return 1

    print(download_url)
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
