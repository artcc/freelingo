# Contributing to FreeLingo

Thank you for your interest in contributing. **The preferred way to contribute to FreeLingo is
by reporting bugs and suggesting improvements through issues.** The repository owner generally
handles implementation. External pull requests are only welcome for issues the repository owner
has explicitly marked as `accepted`.

## Code of Conduct

This project follows the [Contributor Covenant Code of Conduct](CODE_OF_CONDUCT.md). By participating you agree to abide by its terms. Report unacceptable behavior privately to the repository owner using one of the contact methods available on their [GitHub profile](https://github.com/artcc). Do not report Code of Conduct violations through public issues.

## Development setup

Follow [DEVELOPMENT.md](DEVELOPMENT.md) and run `./scripts/bootstrap.sh` to prepare the repository-local
Python/Node toolchain before making code changes. Run the validation commands below from the repository
root through the local runner; global runtimes and package-manager installations are not used.

## How to contribute

Write all pull request and issue titles and descriptions in English, including issue-form answers.
Keep quoted application text, error messages, and logs in their original language when relevant.

### Issue approval required

**Every external pull request must link to an issue that the repository owner has approved
before the PR is opened.** This applies to bug fixes, features, and documentation changes.

1. Search existing issues for the change you want to make. If none covers it, open a new issue
   describing the problem and your proposed change.
2. Wait for the repository owner to apply the `accepted` label. If an existing issue already has
   that label and covers your change, you can use it. The automatic `bug` and `enhancement`
   labels alone do not indicate approval.
3. Keep your PR within the approved scope and link the issue in the **Approved issue** section
   of the PR description (for example, `Closes #123`).

We recommend waiting for approval before starting work. PRs submitted without prior approval
or without a link to the approved issue may be closed without review.

### Reporting bugs

Use the [bug report form](.github/ISSUE_TEMPLATE/bug_report.yml) and give the issue a clear title.
Describe the problem, steps to reproduce, expected and actual behavior, and deployment environment.
Include the FreeLingo version or commit, browser details, screenshots, and relevant logs when available.

If work on the issue has an associated branch, link that branch in the issue's GitHub Development section so the implementation can be tracked from the issue.

### Suggesting features

Use the [feature request form](.github/ISSUE_TEMPLATE/feature_request.yml) to describe the problem or
need, proposed improvement, and expected outcome. Alternatives and additional context are optional.
The repository owner will review it. Check existing issues and the relevant domain
specification first.

When opening a bug report or feature request through a CLI or API, read the corresponding form and
use its field labels as Markdown headings. Include the required information and mark unknown details
explicitly rather than guessing.

### Labeling issues and pull requests

When opening an issue or PR, apply at least one appropriate existing repository label if you have
permission:

- `bug`: a defect report or a fix for incorrect behavior.
- `enhancement`: a new feature or improvement.
- `documentation`: documentation work.

Choose labels based on the actual scope; use more than one only when each describes a substantive
part of the change. Preserve existing labels when adding others. If you cannot apply labels or no
existing label fits, note this so a maintainer can complete triage.

The GitHub bug-report and feature-request forms automatically request `bug` and `enhancement`,
respectively. For issues and PRs created through a CLI or API, explicitly supply labels during
creation or apply them immediately afterward; issue-form defaults do not apply to those requests.

### Branch workflow

FreeLingo follows the Git Flow branching model:

- **`develop`** — integration branch. All PRs target this branch. CI runs tests and lint on every PR.
- **`main`** — production branch. Merges from `develop` trigger Docker image publishing and releases.
- **`feature/<short-description>`** — feature, bug-fix, and documentation branches created from `develop` and merged back through a PR.
- **`release/<version>`** — maintainer-managed release preparation branches created from `develop` and merged into both `main` and `develop`.
- **`hotfix/<short-description>`** — maintainer-managed urgent production fixes created from `main` and merged into both `main` and `develop`.

Contributors must not open PRs directly against `main`; create branches from `develop` and target `develop` instead.

### Submitting a pull request

Pull requests that add new interface languages or new study languages are not accepted.
Adding an interface language is complex and requires coordinated changes across the entire project;
submissions have not consistently accounted for that full scope. New study languages are also
outside the accepted scope for pull requests.

1. Fork the repository and create a branch from `develop`:
   ```bash
   git checkout -b feature/short-description
   ```
2. Follow the coding standards below.
3. Add or update tests. Coverage must remain ≥ 70 %.
4. Run validation before pushing:
   ```bash
   # Auto-format backend and frontend
   ./scripts/format.sh

   # Backend tests
   ./scripts/local.sh backend python -m pytest -v

   # Frontend lint, typecheck, and tests
   ./scripts/local.sh frontend npm run lint
   ./scripts/local.sh frontend ./node_modules/.bin/tsc --noEmit
   ./scripts/local.sh frontend npm run test:run
   ```
5. Link the [approved issue](#issue-approval-required) in your PR description and open the PR
   against `develop`. CI will run backend tests and frontend lint/typecheck/tests automatically.

Use the [pull request template](.github/PULL_REQUEST_TEMPLATE.md) for every PR, including those
created through a CLI or API. Keep its headings, describe the changes and their purpose, and report
only checks actually run with their results. Identify pending checks explicitly and use `N/A` for
notes that do not apply.

## Coding standards

| Layer | Standard |
|-------|----------|
| Python | ruff (`E, W, F, I, UP, B, S, ANN`, ANN101 ignored), Black (line-length 100) |
| TypeScript | No semicolons, single quotes, 2-space indent, trailing commas (es5), `prettier-plugin-tailwindcss` |

S and ANN rules are disabled in `tests/`.

The canonical formatter entry point is `./scripts/format.sh`. It uses `backend/pyproject.toml`, `frontend/.prettierrc`, and `frontend/eslint.config.mjs`; do not run equivalent long commands from arbitrary directories.

## Running tests locally

The backend test suite uses SQLite in-memory and mocked Redis — no Docker services required.

```bash
# Backend
./scripts/local.sh backend python -m pytest -v

# Run a single backend test file
./scripts/local.sh backend python -m pytest tests/test_auth.py -v --no-cov
```

Frontend tests run locally and in CI:

```bash
./scripts/local.sh frontend npm run lint
./scripts/local.sh frontend ./node_modules/.bin/tsc --noEmit
./scripts/local.sh frontend npm run test:run
```

`package-lock.json` must be generated with the repository-local **npm 11**. Use
`./scripts/local.sh frontend npm ...` for approved dependency updates; bootstrap uses `npm ci`
to reproduce the committed lockfile.

## DB migrations

If you change a SQLAlchemy model, generate a migration. These commands must be run on the remote server where Docker is available:

```bash
docker compose exec backend alembic revision --autogenerate -m "short description"
docker compose exec backend alembic upgrade head
```

## Contributor License Agreement

By opening a pull request you accept the [Contributor License Agreement](CONTRIBUTOR_LICENSE_AGREEMENT.md). You retain any rights you hold in your contribution while granting the repository owner permission to use, modify, distribute, and relicense it. Contributing does not grant ownership, control, or decision-making rights over FreeLingo.
