# Inusai API 2.0 — Foundation Contract 02

**Date:** 2026-11-28

**Status:** Approved F0.3 design; implementation and verification pending.

## 1. Purpose and authority

Think big. Start simple. Build iteratively. This contract consolidates the 75
F0.3 decisions in [Register 04](decisions-04.md) and
[Register 05](decisions-05.md). Read alongside
[Foundation Contract 01](foundation-contract-01.md) and the
[F0 roadmap](../development/f0-roadmap.md). Earlier requirements remain valid
unless explicitly revised. D7 supersedes the Django 6.0.10 candidate with
Django 6.1.3, conditionally. Total accepted decisions: 192.

## 2. Python and uv

Support `>=3.14,<3.15`; pin Python 3.14.10 in `.python-version` and align
Docker and CI. Prefer uv-managed Python locally, permit local automatic
Python downloads, disable them in Docker and provision Python explicitly in
CI. Docker is authoritative; optional host tooling uses `.venv`, while the
container uses `/opt/venv` outside the `/app` bind mount. Never share or track
virtual environments.

Pin uv 0.13.10 across environments using `[tool.uv] required-version` with an
exact version requirement. Use the official Astral standalone installer locally
and copy executables from a pinned official Astral image in F0.4. uv is not an
application dependency. Review uv updates separately from package upgrades.

## 3. Project configuration

Use a non-packaged Django application executed from source; set
`[tool.uv] package = false`, with no build-system section. Project name:
`inusai-api`; static software version: `0.0.0`, independent of product
Generation 2.0, HTTP `/api/v1/` and milestone identifiers. Description:
Backend API for Inusai, an intelligent, interactive and extensible learning
platform. Include name, version, description, readme (`README.md`),
requires-python and dependencies. Defer distribution-oriented metadata,
authors, maintainers, license, keywords, classifiers and URLs.

Order sections `[project]`, `[dependency-groups]`, `[tool.uv]`. Use one PEP 735
`dev` group. Centralize supported tooling configuration; introduce Ruff,
pytest and coverage settings in F0.6, not as placeholders. No requirements
files. TOML uses double quotes, four-space multiline array indentation,
alphabetical dependencies, one per line, trailing commas, minimal comments,
blank lines between sections, UTF-8, LF and a final newline.

## 4. Conditional version matrix

The following are approved initial targets, not verified installed versions.
The source links identify official release lookup locations for I1; they have
not been reopened in this documentation turn. Earlier D7 review was reported
on 2026-11-28; exact release evidence, support declarations, advisory results,
artifact availability and actual resolved versions must be recorded by I1/I3.

| Runtime package         | Target    | Constraint          | Official source                                           |
| ----------------------- | --------- | ------------------- | --------------------------------------------------------- |
| django                  | 6.1.3     | `>=6.1.3,<6.2`      | [PyPI](https://pypi.org/project/Django/)                  |
| django-environ          | 0.14.0    | `>=0.14.0,<0.15`    | [PyPI](https://pypi.org/project/django-environ/)          |
| django-rq               | 4.2.0     | `>=4.2.0,<5`        | [PyPI](https://pypi.org/project/django-rq/)               |
| djangorestframework     | 3.18.3    | `>=3.18.3,<3.19`    | [PyPI](https://pypi.org/project/djangorestframework/)     |
| drf-spectacular         | 0.30.0    | `>=0.30.0,<0.31`    | [PyPI](https://pypi.org/project/drf-spectacular/)         |
| drf-spectacular-sidecar | 2026.10.1 | `>=2026.10.1,<2027` | [PyPI](https://pypi.org/project/drf-spectacular-sidecar/) |
| psycopg[binary]         | 3.3.9     | `>=3.3.9,<4`        | [PyPI](https://pypi.org/project/psycopg/)                 |
| redis                   | 8.2.0     | `>=8.2.0,<9`        | [PyPI](https://pypi.org/project/redis/)                   |

| Development package | Target | Constraint       | Official source                                 |
| ------------------- | ------ | ---------------- | ----------------------------------------------- |
| pre-commit          | 4.7.0  | `>=4.7.0,<5`     | [PyPI](https://pypi.org/project/pre-commit/)    |
| pytest              | 9.2.0  | `>=9.2.0,<10`    | [PyPI](https://pypi.org/project/pytest/)        |
| pytest-cov          | 7.1.0  | `>=7.1.0,<8`     | [PyPI](https://pypi.org/project/pytest-cov/)    |
| pytest-django       | 4.14.0 | `>=4.14.0,<5`    | [PyPI](https://pypi.org/project/pytest-django/) |
| ruff                | 0.17.6 | `>=0.17.6,<0.18` | [PyPI](https://pypi.org/project/ruff/)          |

Toolchain sources: [Python releases](https://www.python.org/downloads/),
[Django releases and support](https://www.djangoproject.com/download/),
[uv releases](https://github.com/astral-sh/uv/releases).
Infrastructure candidates remain PostgreSQL 18.7 and Redis server 8.10.3;
verify image tags and platform artifacts in F0.4. Redis client and server
versions are independent. Consider Django 6.2 LTS after release, not automatically.

Use PyPI by default, stable releases and package-specific bounded ranges.
Minor boundaries protect framework/schema/formatting behavior and pre-1.0
packages; major boundaries apply to the remaining conventional version series.
Sidecar uses a calendar-year review boundary. These are project policies, not
upstream compatibility guarantees. Declare direct dependencies only; rq and
coverage remain transitive until directly required. Exceptions (alternative
indexes, forks, Git dependencies, prereleases, yanked releases or overrides)
require explicit approval, justification, risk and replacement/removal plan.

Infrastructure injects environment variables; Django does not read `.env`
directly. Documentation endpoints are disabled in production by default.
Ruff handles supported linting, formatting, import sorting and security rules;
manual review remains necessary for length limits. Retain meaningful annotations,
branch coverage and the combined 95% threshold from Contract 01 and AGENTS.md.
Prefer project-managed pre-commit hooks using locked Ruff; external hooks may
use separate environments and must have explicitly pinned reviewed revisions.
Host hooks require an appropriate host environment. Defer dedicated type
checkers, additional testing plugins, Knox (Users), CORS, production servers,
Pillow, django-filter and AI SDKs until justified; no Celery.

## 5. Compatibility and evidence

D7 reported explicit Python 3.14/Django 6.1 and DRF 3.18 compatibility, but
missing explicit Django 6.1 declarations for django-environ and pytest-django,
and missing Django 6.1/DRF 3.18 declarations for drf-spectacular. These are
reported findings to revalidate, not confirmed incompatibilities. Recheck all
13 releases, Python requirements, Django/DRF support, yanked status, security
advisories, uv capabilities and platform artifacts. Record source URLs, date,
observed metadata, limitations and actual resolved versions (I3). Do not
silently downgrade, replace, remove or widen requirements. Stop on conflicts
and request a decision; report newer resolutions within approved ranges for
review. No permanent exact direct pins merely to force initial resolution.

## 6. Lockfile and commands

Maintain one committed uv-generated `uv.lock` for both profiles; never edit
manually. Use exact synchronization and locked execution by default. Frozen
mode requires justification and an independent consistency check. Do not
routinely use pip or uv pip install to mutate project environments; isolate
experiments. Production startup executes installed binaries without resolving
or downloading dependencies. Platform markers may yield different artifacts.

| Operation             | Approved command (verify in I1/I3)    |
| --------------------- | ------------------------------------- |
| Generate/reconcile    | `uv lock`                             |
| Consistency           | `uv lock --check`                     |
| Development           | `uv sync --locked --group dev`        |
| Production            | `uv sync --locked --no-dev`           |
| Development execution | `uv run --locked <command>`           |
| Inspect graph         | `uv tree --locked`                    |
| Targeted upgrade      | `uv lock --upgrade-package <package>` |
| Reviewed bulk upgrade | `uv lock --upgrade`                   |

Use uv add, uv add --dev and uv remove for deliberate declaration changes.
Review complete direct/transitive diffs, release information and applicable
checks before authorized commits. Require consistency checks in CI; evaluate
pre-commit integration in F0.6. Normal commands must not modify the lockfile.

## 7. Maintenance and security

Monthly dependency review, quarterly lifecycle review, event-driven security
updates and dedicated major upgrade milestones. Assess severity, exploitability,
exposure and application impact. Targets: critical immediate assessment and
mitigation as soon as possible; high within 7 days; medium within 30 days;
low next scheduled review. Active exploitation may override severity.

Prefer native uv auditing only if verified adequate for direct/transitive,
runtime/dev dependencies, known vulnerabilities, fixes, machine-readable output
and CI failure behavior. Otherwise request approval for pip-audit or another
solution. Audit every applicable CI run; block unapproved vulnerabilities.
Exceptions require explicit approval, identifier, package/version, risk,
reason, mitigation and expiration/review date; expired exceptions fail.

Enable GitHub dependency graph, security alerts and security update proposals
where supported; defer routine version proposals, disable automatic merging,
enable secret scanning and push protection where available. Verify support in
F0.8. Use trusted official sources, locked artifact hashes, verified package
identity and pinned tooling/hooks. Hashes do not prove package safety.

## 8. Implementation milestones

| Milestone | Scope and deliverable                                                                   |
| --------- | --------------------------------------------------------------------------------------- |
| F0.3-I1   | Read-only repository, release, security, artifact and tooling verification report.      |
| F0.3-I2   | Create `.python-version` and `pyproject.toml` after approval of I1.                     |
| F0.3-I3   | Generate lockfile; verify isolated dev and production installs, graph and smoke checks. |
| F0.3-I4   | Finalize documentation, repeat checks and prepare acceptance report.                    |

Review each checkpoint; use revision identifiers such as F0.3-I2-R1. Active
branch `chore/project-foundation`, permanent `main`, Conventional Commits,
explicit authorization for all Git mutations (commit, push, merge, tag, branch
changes); fast-forward integration at F0.9. I1 requires no commit.

## 9. Acceptance checklist

- [ ] Exact Python and uv pins enforced; valid metadata, groups and constraints.
- [ ] One generated lockfile; consistency passes; deviations reviewed; no unauthorized overrides.
- [ ] Locked development and production installations succeed on required verification platform.
- [ ] Development tools absent from production profile; applicable import and executable smoke checks pass.
- [ ] Routine locked commands leave lockfile unchanged.
- [ ] Release metadata, security advisories and auditing strategy verified.
- [ ] Compatibility gaps documented; no unresolved blocking conflicts or unapproved vulnerabilities.
- [ ] Registers 04/05 and this contract complete; README and docs index consistent.
- [ ] `docs/development/dependency-management.md` complete with prerequisites, setup, profiles, commands, updates, verification, security and troubleshooting.
- [ ] No tracked virtual environments, secrets or unrelated changes.

Resolution/install failures, inconsistent lockfile, unauthorized dependency
changes and unapproved known vulnerabilities are blocking. Missing upstream
support declarations may be non-blocking only with documented reason, impact
and assigned verification milestone. Never claim unexecuted checks passed.

## 10. Deferred verification and scope

F0.3 does not create Django settings, apps, migrations, Docker or CI files,
quality configuration or HTTP endpoints. F0.4 verifies images and containers;
F0.5 verifies environment parsing, database connectivity, Django and RQ worker
execution; F0.6 verifies pytest-django fixtures/database tests and quality tools;
F0.7 verifies schema generation/validation and local Swagger UI/ReDoc assets;
F0.8 verifies CI and security monitoring; F0.9 verifies full foundation.
Psycopg binary installation and applicable imports belong to F0.3; database
connectivity follows F0.5. Document future commands as planned until verified.
