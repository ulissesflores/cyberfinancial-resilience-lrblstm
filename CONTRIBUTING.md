# Contributing

**English** · [Português (Brasil)](docs/community/CONTRIBUTING.pt-BR.md) · [Español](docs/community/CONTRIBUTING.es.md) · [Italiano](docs/community/CONTRIBUTING.it.md) · [עברית](docs/community/CONTRIBUTING.he.md)

Thank you for looking. This is a research repository, so a few rules differ from an ordinary project.

## Setup

```bash
uv venv --python 3.11 .venv
uv pip install --python .venv/bin/python -r requirements.lock.txt   # the full environment; requirements.txt has only the 7 top-level pins
pip install ruff interrogate   # only for the lint step of the gate
```

## The gate

Every change must leave all of these green (they are what the CI runs):

```bash
python -m pytest -q && \
ruff format --check scripts && ruff check scripts && \
interrogate -vv -f 100 scripts && \
python -m compileall scripts
```

## Rules

1. **Add or update a test for every behaviour you change.** A change without a test that fails before it and passes after it is not ready.
2. **Never edit a frozen file.** Frozen: `runs/<RUN_ID>/`, `the published release v0.1.1`. A correction goes in a new version or a new run, never in place.
3. **No private data.** No personal paths, tokens or private e-mail addresses; the author's public metadata is the only exception.

## Welcome

A command from the documentation that fails; an integrity check that fails on an unmodified copy; a published number that does not match its output; a dependency problem; a scientific or editorial disagreement, as a public issue.

## Pull requests

Describe what changed and why in a few lines. Keep commits small; commit messages are in English, imperative, with a title of at most 50 characters. Changes reach `main` only through a pull request that passes the CI checks.

By contributing you agree that your contribution is licensed under Apache-2.0 for code and CC-BY-4.0 for text and data, as stated in `NOTICE`.

## Security

Report vulnerabilities privately; see `SECURITY.md`.

Participation is governed by the [Code of Conduct](CODE_OF_CONDUCT.md).
