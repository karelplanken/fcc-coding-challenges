# scripts/

Automation for the freeCodeCamp daily coding challenge review workflow.

## Purpose

Two commands take over the repetitive parts of the review:

- `fb-fcc-dcc` assembles a structured review prompt from a finished solution, so you don't have to hand-copy the description, solution, and tests into Claude every time.
- `get-fcc-dcc-desc` downloads the original description of a challenge from freeCodeCamp's GitHub repository and saves it in `descriptions/`, so that all descriptions have the same layout.

For the story of how `fb-fcc-dcc` was built, see the [top-level README](../README.md#automation-scripts).

## Files

| File | Role |
|------|------|
| `fb-fcc-dcc` | Bash command that assembles a review prompt from a finished solution and copies it to the clipboard |
| `assemble_prompt_for_feedback_on_fccdcc.py` | Python script — parses the `.py` file and prints the prompt to stdout |
| `get-fcc-dcc-desc` | Bash command that downloads the description of a challenge and saves it in `descriptions/` |
| `get_challenge_url.py` | Python script — looks up the challenge on GitHub and prints its download URL to stdout |
| `process_challenge_description.py` | Python script — extracts the description from the downloaded Markdown file and saves it |

## Daily use

**Note**: make sure you have added the `scripts/` directory to your `PATH` (see Setup below).

### Assemble a review prompt from a finished solution

```bash
fb-fcc-dcc cc_293_best_hand.py
# ✓ Prompt for "Best Hand" copied to clipboard — paste into Claude
```

You can also target a challenge by its number:

```bash
fb-fcc-dcc 293
```

Run from anywhere. The script looks for the challenge file in this repo's `challenges/` folder by default, or accepts a path directly.

### Get the description of a challenge

Give the number of the challenge (1 to 365) or its date (2025-08-11 to 2026-08-10):

```bash
get-fcc-dcc-desc 143
# ✓ Challenge #143 "Markdown Italic Parser" saved to descriptions/cc_143_markdown_italic_parser_description.md

get-fcc-dcc-desc 2025-12-31    # the same challenge
```

Run from anywhere. If the description already exists, the command asks before it overwrites the file. It needs a GitHub token (see Setup below).

## Setup

### 1. Add `scripts/` to your PATH

Run this once from your terminal to add the export to `.bashrc`:

```bash
echo -e "\n# Custom script creating prompt for feedback on daily fCC coding challenges and put on clipboard" >> ~/.bashrc && \
    echo 'export PATH="$HOME/python-projects/fcc-coding-challenges/scripts:$PATH"' >> ~/.bashrc
```

### 2. Make the bash scripts executable

```bash
chmod 700 ~/python-projects/fcc-coding-challenges/scripts/{fb-fcc-dcc,get-fcc-dcc-desc}
```

### 3. Set `FCC_GITHUB_TOKEN` (only for `get-fcc-dcc-desc`)

GitHub's code search API doesn't accept anonymous requests. Create a [personal access token](https://github.com/settings/tokens) and export it, for example in `~/.profile`. Never commit it:

```bash
export FCC_GITHUB_TOKEN=<your token>
```

### 4. Verify

```bash
which fb-fcc-dcc get-fcc-dcc-desc
# Should print:
# /home/<you>/python-projects/fcc-coding-challenges/scripts/fb-fcc-dcc
# /home/<you>/python-projects/fcc-coding-challenges/scripts/get-fcc-dcc-desc
```

## Dependencies

- `uv` — used to run the Python scripts (`uv run`).
- `clip.exe` — used by `fb-fcc-dcc`; available by default in WSL2, no setup needed.
- `curl` — used by `get-fcc-dcc-desc` to download the challenge.
- Python standard library only — no third-party packages required.

## How `fb-fcc-dcc` works

The Python script parses your challenge `.py` file based on this fixed structure:

| Section | Boundary |
|---------|----------|
| Header | Line 1 — a module docstring: `"""Daily Coding Challenge #NNN (YYYY-MM-DD) - freeCodeCamp.org."""` |
| Description | Line 2 is blank; line 3 is `# <Challenge Name>`; the rest continues until the first `from`/`import` line |
| Solution | From first `from`/`import` until the tests |
| Tests | From the `tests` list to end of file; without a `tests` list, from the test function or its `@mark` decorator |

Before parsing, the bash wrapper validates that line 1 is a module docstring, line 2 is blank, and line 3 starts with `# ` — printing a clear error and exiting if the file doesn't match. The challenge name is always taken from line 3.

The assembled prompt is printed to stdout by the Python script; the bash script pipes it to `clip.exe`.

## How `get-fcc-dcc-desc` works

1. The bash script checks that `pyproject.toml` exists, before anything is requested from GitHub.
2. `get_challenge_url.py` searches freeCodeCamp's repository for the Python version of the challenge and prints its download URL.
3. The bash script downloads that Markdown file to a temporary file.
4. `process_challenge_description.py` takes the text between `# --description--` and `# --hints--`, removes the backticks, and turns it into `#` comment lines. The lines are wrapped at the `line-length` under `[tool.ruff]` in `pyproject.toml`.
