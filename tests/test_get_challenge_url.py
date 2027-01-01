"""Tests for looking up the download URL of a challenge."""

import io
import json
import urllib.request
from email.message import Message
from typing import TYPE_CHECKING
from urllib.error import HTTPError

import pytest

import get_challenge_url as script

if TYPE_CHECKING:
    from collections.abc import Callable

    type FakeGitHub = Callable[[object, object], list[str]]

PATH = 'blocks/daily-coding-challenges-python/abc.md'
JAVASCRIPT_PATH = 'blocks/daily-coding-challenges-javascript/abc.md'
DOWNLOAD_URL = 'https://raw.githubusercontent.com/abc.md'
SEARCH_RESULT = {'items': [{'path': JAVASCRIPT_PATH}, {'path': PATH}]}
CONTENTS = {'download_url': DOWNLOAD_URL}

# For every test in this file.
pytestmark = pytest.mark.usefixtures('_no_network')


@pytest.fixture
def _no_network(monkeypatch: pytest.MonkeyPatch) -> None:
    def refuse(request: urllib.request.Request) -> io.BytesIO:
        pytest.fail(f'unexpected request: {request.full_url}')

    monkeypatch.setattr(urllib.request, 'urlopen', refuse)
    monkeypatch.setenv('FCC_GITHUB_TOKEN', 'token')


@pytest.fixture
def fake_github(monkeypatch: pytest.MonkeyPatch) -> FakeGitHub:
    """Return a function that sets GitHub's answers and returns the requested URLs."""

    def install(search_result: object, contents: object) -> list[str]:
        urls: list[str] = []

        def urlopen(request: urllib.request.Request) -> io.BytesIO:
            urls.append(request.full_url)
            is_search = '/search/code' in request.full_url
            answer = search_result if is_search else contents
            return io.BytesIO(json.dumps(answer).encode())

        monkeypatch.setattr(urllib.request, 'urlopen', urlopen)
        return urls

    return install


@pytest.mark.parametrize(
    ('argument', 'number'),
    [
        ('1', 1),
        ('365', 365),
        ('2025-08-11', 1),
        ('2025-12-31', 143),
        ('2026-08-10', 365),
    ],
)
def test_prints_the_download_url(
    capsys: pytest.CaptureFixture[str],
    fake_github: FakeGitHub,
    argument: str,
    number: int,
) -> None:
    """A number and a date both lead to the Python version of the challenge."""
    urls = fake_github(SEARCH_RESULT, CONTENTS)
    assert script.main(['script', argument]) == 0
    assert capsys.readouterr().out == f'{DOWNLOAD_URL}\n'
    search_url, contents_url = urls
    assert f'challenge-{number}+' in search_url
    assert contents_url.endswith(f'/contents/{PATH}')


@pytest.mark.parametrize(
    'arguments',
    [[], ['1', '2'], ['0'], ['366'], ['2025-08-10'], ['2026-08-11'], ['abc']],
)
def test_invalid_arguments_show_the_usage(
    capsys: pytest.CaptureFixture[str], arguments: list[str]
) -> None:
    """Nothing is requested, and stdout stays empty for the bash script."""
    assert script.main(['script', *arguments]) == 1
    captured = capsys.readouterr()
    assert not captured.out
    assert captured.err.startswith('Usage')


@pytest.mark.parametrize('token', [None, ''])
def test_missing_token_is_reported(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    token: str | None,
) -> None:
    """An unset and an empty token are both errors."""
    if token is None:
        monkeypatch.delenv('FCC_GITHUB_TOKEN')
    else:
        monkeypatch.setenv('FCC_GITHUB_TOKEN', token)
    assert script.main(['script', '1']) == 1
    assert 'FCC_GITHUB_TOKEN is not set' in capsys.readouterr().err


@pytest.mark.parametrize(
    ('search_result', 'contents', 'api'),
    [
        ([], CONTENTS, 'search'),
        ({'items': None}, CONTENTS, 'search'),
        ({'items': []}, CONTENTS, 'search'),
        ({'items': [None, {'path': 1}]}, CONTENTS, 'search'),
        ({'items': [{'path': JAVASCRIPT_PATH}]}, CONTENTS, 'search'),
        (SEARCH_RESULT, [], 'contents'),
        (SEARCH_RESULT, {'download_url': None}, 'contents'),
        (SEARCH_RESULT, {'download_url': ''}, 'contents'),
    ],
)
def test_unexpected_response_is_reported(
    capsys: pytest.CaptureFixture[str],
    fake_github: FakeGitHub,
    search_result: object,
    contents: object,
    api: str,
) -> None:
    """The message names the API that gave the unexpected response."""
    fake_github(search_result, contents)
    assert script.main(['script', '1']) == 1
    captured = capsys.readouterr()
    assert not captured.out
    assert f'unexpected response from GitHub {api} API' in captured.err


def test_http_error_is_reported(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """The details go to stderr: the bash script takes stdout as the URL."""
    headers = Message()
    headers['X-RateLimit-Remaining'] = '0'

    def urlopen(request: urllib.request.Request) -> io.BytesIO:
        body = io.BytesIO(b'slow down')
        raise HTTPError(request.full_url, 403, 'Forbidden', headers, body)

    monkeypatch.setattr(urllib.request, 'urlopen', urlopen)
    assert script.main(['script', '1']) == 1
    captured = capsys.readouterr()
    assert not captured.out
    assert 'HTTP 403: Forbidden' in captured.err
    assert 'Remaining: 0' in captured.err
    assert 'Body: slow down' in captured.err
