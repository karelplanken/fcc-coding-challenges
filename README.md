# freeCodeCamp Daily Coding Challenges — Python Solutions

![CI](https://github.com/karelplanken/fcc-coding-challenges/actions/workflows/ci.yml/badge.svg?branch=main)
![GitHub last commit](https://img.shields.io/github/last-commit/karelplanken/fcc-coding-challenges?color=blue)
![GitHub repo size](https://img.shields.io/github/repo-size/karelplanken/fcc-coding-challenges?color=orange)
![License](https://img.shields.io/github/license/karelplanken/fcc-coding-challenges?color=success)
![Python](https://img.shields.io/badge/Python-3.14%2B-blue?logo=python&logoColor=white)
![Challenges](https://img.shields.io/badge/Challenges-365-brightgreen)
![freeCodeCamp](https://img.shields.io/badge/freeCodeCamp-solutions-0a0a23?logo=freecodecamp&logoColor=white&color=purple)

Personal repository of my Python solutions to the
[freeCodeCamp Daily Coding Challenges](https://www.freecodecamp.org/learn/daily-coding-challenge/archive).
The daily series ended on 2026-08-10 with challenge #365, and this repo has a
solution file for all 365 challenges. I'm now reviewing and refactoring them
month by month.

---

## About the Challenges

freeCodeCamp's Daily Coding Challenges were a series of short programming puzzles
designed to keep your skills sharp through consistent practice. Each challenge
is available in both Python and JavaScript — this repo contains Python solutions
only.

- 📅 **Series:** 365 daily challenges, completed on 2026-08-10
- 🗂️ **Archive:** browse and solve past challenges at your own pace
- 📱 **Platforms:** [freeCodeCamp website](https://www.freecodecamp.org/learn/daily-coding-challenge/archive) and mobile app (iOS / Android)

---

## How I Solve These Challenges

I treat these challenges as deliberate practice for my own problem-solving
skills, so I intentionally avoid AI assistance during the solving phase.

- I start by turning off GitHub Copilot (and similar assistants)
- I copy the challenge description from freeCodeCamp and solve it on my own
  first
- For harder problems, I sketch pseudocode and think explicitly about:
	- input and output shape
	- data structures involved
	- the transformation steps from input to output
- While implementing, I run the script repeatedly and use `print` statements to
  inspect intermediate values

Only after I have a working first solution do I use AI as a review tool, not as a solver.

- I run `fb-fcc-dcc` to assemble my solution into a reusable feedback prompt
  (the template lives in [`scripts/assemble_prompt_for_feedback_on_fccdcc.py`](scripts/assemble_prompt_for_feedback_on_fccdcc.py))
- I paste that prompt into Claude for feedback, grading, and refactoring ideas
- In most cases, only minor issues come up
- Most of the time I keep my own solution or use a hybrid of my approach and
  Claude's suggestions; only rarely do I adopt Claude's full solution

This workflow keeps the focus on becoming a better programmer, rather than
optimizing for how well an AI can solve the challenge. In practice,
AI-generated alternatives can sometimes be overengineered or miss edge cases,
and AI-based grading of hand-crafted solutions can be unreliable. This is not a
rejection of GenAI's strengths for coding, but a reminder to stay cautious with
LLM-derived solutions for real problems.

---

## Code Standards

Every solution in this repo follows the same conventions:

- **Type annotations** throughout — all function signatures are fully typed
- **pytest** — each solution includes tests and can be run with `pytest`
- **mypy --strict** — all solutions pass strict static type checking

The solutions I've reviewed so far also have docstrings and pass Ruff with nearly
all rules enabled, a cognitive complexity limit and a spell check. The rest
follow as the review progresses; [`pyproject.toml`](pyproject.toml) lists the
challenges still to do.

---

## Running the Solutions

### Prerequisites

```bash
# Clone the repo
git clone https://github.com/karelplanken/fcc-coding-challenges.git
cd fcc-coding-challenges

# Install uv (if not already installed)
curl -Ls https://astral.sh/uv/install.sh | sh

# Install just, the command runner (if not already installed)
uv tool install rust-just

# Install dependencies
just install
just install-hooks
```

### Run a solution

```bash
uv run python challenges/<name>.py
```

### Run tests

```bash
just test challenges/<name>.py   # one challenge
just test                        # all of them
```

### Type checking

```bash
just check-types challenges/<name>.py
```

---

## Automation Scripts

One small tool removes the repetitive part of the review routine — assembling a feedback prompt from a finished solution. Full usage details live in [`scripts/scripts-README.md`](scripts/scripts-README.md).

```bash
fb-fcc-dcc <challenge-file.py|number>    # assemble a review prompt, copy to clipboard
```

> A companion tool, `get-fcc-dcc`, used to fetch new challenge files automatically. It was removed once freeCodeCamp's daily series ended (2026-08-10, challenge #365) and its GitHub Code Search API dependency stopped returning usable results. It may be rebuilt as a separate, dedicated project outside this repo.

### How it was built

`fb-fcc-dcc` was built through a deliberate division of labor:

- **Claude (Sonnet 4.6)** — planning, architecture decisions, and writing the exact prompts handed to Copilot
- **GitHub Copilot (GPT-5.4)** — generating the actual code from those prompts, inside VS Code
- **Me** — the detective work, the decisions, the testing, the corrections, and the final say on every design choice

Neither tool wrote code unsupervised. Every prompt was reviewed before being run, and every generated script was tested and corrected by hand before being accepted.

It replaced a manual habit — copying the challenge description and a finished solution into Notepad, wrapping them in a fixed template, pasting into Claude. The fix split the work into a pure Python parser (reads the `.py` file, prints the assembled prompt to stdout) and a thin bash wrapper (resolves the file, calls Python, pipes the result to `clip.exe`). Build prompts: [`documentation/generate-feedback-prompt.md`](documentation/generate-feedback-prompt.md).

### Design principles followed throughout

- **Bash orchestrates, Python processes.** Bash finds the file and checks its first three lines; Python does the actual parsing and never touches the network or the shell.
- **Errors are owned by whoever detects them.** The Python script prints clear errors to stderr and exits non-zero; bash stops on failure without adding redundant commentary.
- **No hardcoded paths.** The bash script resolves its own location via `$(dirname "$0")` and finds the challenges from there.
- **Standard library first.** The Python script avoids third-party dependencies, so it runs anywhere `uv` and Python are available.

---

## Repository Structure

```
fcc-coding-challenges/
├── .github
│   └── workflows
│       └── ci.yml
├── LICENSE
├── README.md
├── challenges
│   ├── cc_001_vowel_balance.py
│   ├── cc_002_base_check.py
│   └── ...
├── descriptions
│   ├── cc_001_vowel_balance_description.md
│   ├── cc_002_base_check_description.md
│   └── ...
├── documentation
│   ├── generate-feedback-prompt.md
│   ├── git-workflow.md
│   └── hard-challenges.md
├── justfile
├── pyproject.toml
├── prek.toml
├── scripts
│   ├── assemble_prompt_for_feedback_on_fccdcc.py
│   ├── fb-fcc-dcc
│   └── scripts-README.md
├── tests
└── uv.lock
```

---

## Development

`just check` runs every check on the project. Challenges that haven't been
reviewed yet are left out of the lint, complexity and spelling checks, but they
are type-checked and their tests do run. After a review, raise the first number
to leave out: it's in `pyproject.toml` three times, in `[tool.ruff]`,
`[tool.complexipy]` and `[tool.codespell]`. To check one file earlier, name it:
`just check-no-test challenges/<name>.py`.

### Git hooks

After a fresh clone:

```bash
just install
just install-hooks            # installs prek's git hook shims (see prek.toml)
```

Once the hooks are installed, commits on `main` are blocked and all work
happens on branches.

The hooks run formatting, type checks, complexity checks, generic file
hygiene, spell checking and secret scanning before each commit; commit
messages are checked against [Conventional Commits](https://www.conventionalcommits.org/)
(commitizen) as you commit, and again for every pushed commit.

Every push also runs `just check` on the whole project, tests included,
whichever files changed, and checks the branch name:
`<type>/<kebab-description>` or
`<type>/<issue-number>-<kebab-description>`, with type one of `feat`
`fix` `docs` `style` `refactor` `perf` `test` `build` `ci` `chore`
`revert` (the commit types) or `hotfix` `release`, lowercase, digits and
hyphens only (e.g. `feat/csv-export`, `fix/12-empty-input`). `main` is
exempt.

To skip one hook for a single command, name it in `SKIP`, e.g.
`SKIP=check git push` to push unfinished work, or
`SKIP=check-branch-name git push` for an exploratory branch;
`--no-verify` skips all of them.

The hooks only check commits made in your local repository. Commits that
GitHub (or another host) creates, like a squash merge, never pass through
them: with squash merging, the **PR title becomes the commit subject on
`main`**, so PR titles must follow Conventional Commits too
(`feat: add CSV export`). To make GitHub always use the PR title, set
Settings → General → Pull Requests → **Allow squash merging** → default
commit message to **Pull request title** (or **Pull request title and
description**). With **Default message**, GitHub's default, a PR with a
single commit lands as that commit's message instead, so the title you
reviewed isn't what ends up on `main`. With the GitHub CLI, the same setting is
`gh api -X PATCH repos/OWNER/REPO -f squash_merge_commit_title=PR_TITLE -f squash_merge_commit_message=PR_BODY`.
Outside a push, `just check-commits` checks only your commits that aren't
on the remote yet (`origin/HEAD..HEAD`), so a bad commit already on
`main` doesn't fail it. To fix one, see "git and GitHub" in the template's
[tooling gotchas](https://github.com/karelplanken/python-project-templates/blob/main/docs/tooling-gotchas.md).

### Dev commands

```
just format                 # ruff check --fix + ruff format
just check-format           # ruff format --check (non-mutating)
just check-types            # mypy
just check-complexity       # complexipy
just check-spelling         # codespell
just check-secrets          # betterleaks, staged changes only — run before committing
just check-secrets-history  # betterleaks, every commit in the git history
just test                   # pytest (tests + doctests) + coverage
just check                  # format + types + complexity + spelling + test bundle
```

`check-secrets` is deliberately not part of the `just check` bundle — it
only makes sense once something's staged. Run it (or rely on the
`install-hooks` git hook) before every commit.

`codespell`, like `ruff`/`mypy`/`complexipy`, is a venv dependency — its
pre-commit hook just runs `just check-spelling`, so there's a single pin
(`pyproject.toml`) and nothing to drift. `betterleaks` isn't a Python
package, but it has a single pin too: its `rev` in `prek.toml`, which
prek builds it from. Bump it with `prek autoupdate`, and check that it
picked a release rather than a pre-release (`-rc`) tag.

---

## Workflow

The daily series is over, so I now review and refactor the solutions one month's
slice at a time. This repo follows a branch-per-month workflow to keep `main`
clean:

- A new branch `feat/rev-ref-<month>` is created at the start of each month
- Each reviewed challenge gets its own commit
- At month-end, a PR is opened and squash-merged into `main`

Full details, including the `gh` CLI commands used for branching and merging, are in [`documentation/git-workflow.md`](documentation/git-workflow.md). A running list of challenges I found particularly hard — worth revisiting later — is kept in [`documentation/hard-challenges.md`](documentation/hard-challenges.md).

---

## Links

- 🗂️ [freeCodeCamp Daily Coding Challenge archive](https://www.freecodecamp.org/learn/daily-coding-challenge/archive)
- 📰 [Announcement article](https://www.freecodecamp.org/news/introducing-freecodecamp-daily-python-and-javascript-challenges-solve-a-new-programming-puzzle-every-day/)
- 💬 [My forum post: Solve First, Then Ask AI](https://forum.freecodecamp.org/t/solve-first-then-ask-ai-how-a-year-of-daily-coding-challenges-taught-me-more-by-delaying-the-help/799240)

---

## License

This project is licensed under the [MIT License](LICENSE). Challenge
descriptions are the intellectual property of freeCodeCamp — only my personal
solution code is covered by this license.
