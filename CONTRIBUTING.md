# Contributing to OrionBelt Runner

Thank you for your interest in contributing. OrionBelt Runner is owned and maintained by
RALFORION d.o.o. and licensed under the [Business Source License 1.1](LICENSE).

## Contributor License Agreement

Every contribution is made under the [Contributor License Agreement](CLA.md). Submitting a pull
request, issue, patch or other contribution means you agree to it, so please read it first. In
short: you keep the copyright in your work, and you grant RALFORION d.o.o. the right to use and
relicense it, including under the Business Source License, Apache License 2.0 or a commercial
license. If your employer has rights to what you write, make sure you are allowed to contribute it.

Pull requests are also signed explicitly. The CLA Assistant bot identifies the contributors from a
pull request's commits, not only whoever opened it, and posts one comment listing those who have not
signed yet, with a link to sign. Each signs once with their GitHub account, and that signature
covers their later pull requests to all OrionBelt repositories until the CLA text changes. A pull
request can be merged only when the CLA check passes, that is, when every contributor the bot
identifies has signed. A contribution made outside a pull request, such as a patch in an issue or by
email, is taken only after you have signed through CLA Assistant or confirmed the CLA in writing.

## Before you start

For anything bigger than a small fix, open an issue first and describe what you want to change,
so the approach is agreed before you write the code.

## Development setup

```bash
uv sync --extra arrow --extra pdf --extra dev   # everything, including test tooling
uv run pytest                                   # tests
uv run ruff check src/ tests/ scripts/          # lint
uv run ruff format src/ tests/ scripts/         # format
uv run mypy src/ scripts/                       # type check (strict)
```

[AGENTS.md](AGENTS.md) covers the architecture and the design rules the code follows. For
example, the runner reaches OBSL only through its public REST API, and query results are data
that never become markup in a report.

## Pull requests

- Branch off `main` and keep one topic per pull request.
- `ruff check`, `ruff format`, `mypy` and `pytest` must pass, as must `reuse lint` and the
  third-party notices check. CI runs them on every pull request.
- Add tests for any change in behavior. Anything about how OBSL answers belongs in
  `tests/obsl_stub.py`.
- A new code file starts with the SPDX licence header; see "Licensing metadata" in AGENTS.md.
- A dependency change regenerates `THIRD_PARTY_NOTICES.md`
  (`uv run --no-sync python scripts/third_party_notices.py`). A dependency under a copyleft or
  unrecognised licence fails CI until someone has reviewed it.
- After editing a workflow, run `./scripts/check-action-pins.sh`.

## Commercial licensing

For a commercial license, contact licensing@ralforion.com.
