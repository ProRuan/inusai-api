# Inusai API 2.0 — Foundation Contract 02

**Date:** 2026-11-28

**Status:** F0.3 completed and accepted; uv pin amended by F0.4-C3-B and
Django constraint and lock amended by F0.4-C8-B.

## 1. Purpose and authority

Think big. Start simple. Build iteratively. This contract consolidates the 75
F0.3 decisions in [Register 04](decisions-04.md) and
[Register 05](decisions-05.md). Read alongside
[Foundation Contract 01](foundation-contract-01.md) and the
[F0 roadmap](../development/f0-roadmap.md). Earlier requirements remain valid
unless explicitly revised. D7 supersedes the Django 6.0.10 candidate with
Django 6.1.3, conditionally. Total accepted decisions: 192.

The original F0.3 resolution is historical. The active Django constraint
is `>=6.1.4,<6.2`, locked to 6.1.4 under the approved F0.4-C8-B patch
remediation. See [F0.4-I3-R1 evidence](../development/f0.4-i3-verification.md#c8-b--django-remediation)
for the replacement lock hash and verification.

## 2. Python and uv

Support `>=3.14,<3.15`; pin Python 3.14.10 in `.python-version` and align
Docker and CI. Prefer uv-managed Python locally, permit local automatic
Python downloads, disable them in Docker and provision Python explicitly in
CI. Docker is authoritative; optional host tooling uses `.venv`, while the
container uses `/opt/venv` outside the `/app` bind mount. Never share or track
virtual environments.

Pin uv 0.13.11 across environments using `[tool.uv] required-version` with an
exact version requirement. Use the official Astral standalone installer locally
and copy executables from a pinned official Astral image in F0.4. uv is not an
application dependency. Review uv updates separately from package upgrades.

The [F0.4-C3-B amendment](../development/f0.4-i1-prerequisites.md#c3--uv-patch-amendment)
supersedes the original uv 0.13.10 requirement without changing the lock.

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

The following matrix records the original F0.3-I3-R1 resolution.
Version-specific PyPI release metadata was checked on 2026-11-28; each
release existed, was not yanked and declared Python requirements permitting
3.14. Links below identify the exact releases. This is not a compatibility
guarantee.

| Runtime package         | Resolved  | Constraint          | Official source                                                     |
| ----------------------- | --------- | ------------------- | ------------------------------------------------------------------- |
| django                  | 6.1.3     | `>=6.1.3,<6.2`      | [PyPI](https://pypi.org/project/Django/6.1.3/)                      |
| django-environ          | 0.14.0    | `>=0.14.0,<0.15`    | [PyPI](https://pypi.org/project/django-environ/0.14.0/)             |
| django-rq               | 4.2.0     | `>=4.2.0,<5`        | [PyPI](https://pypi.org/project/django-rq/4.2.0/)                   |
| djangorestframework     | 3.18.3    | `>=3.18.3,<3.19`    | [PyPI](https://pypi.org/project/djangorestframework/3.18.3/)        |
| drf-spectacular         | 0.30.0    | `>=0.30.0,<0.31`    | [PyPI](https://pypi.org/project/drf-spectacular/0.30.0/)            |
| drf-spectacular-sidecar | 2026.10.1 | `>=2026.10.1,<2027` | [PyPI](https://pypi.org/project/drf-spectacular-sidecar/2026.10.1/) |
| psycopg[binary]         | 3.3.9     | `>=3.3.9,<4`        | [PyPI](https://pypi.org/project/psycopg/3.3.9/)                     |
| redis                   | 8.2.0     | `>=8.2.0,<9`        | [PyPI](https://pypi.org/project/redis/8.2.0/)                       |

| Development package | Resolved | Constraint       | Official source                                        |
| ------------------- | -------- | ---------------- | ------------------------------------------------------ |
| pre-commit          | 4.7.0    | `>=4.7.0,<5`     | [PyPI](https://pypi.org/project/pre-commit/4.7.0/)     |
| pytest              | 9.2.0    | `>=9.2.0,<10`    | [PyPI](https://pypi.org/project/pytest/9.2.0/)         |
| pytest-cov          | 7.1.0    | `>=7.1.0,<8`     | [PyPI](https://pypi.org/project/pytest-cov/7.1.0/)     |
| pytest-django       | 4.14.0   | `>=4.14.0,<5`    | [PyPI](https://pypi.org/project/pytest-django/4.14.0/) |
| ruff                | 0.17.6   | `>=0.17.6,<0.18` | [PyPI](https://pypi.org/project/ruff/0.17.6/)          |

Toolchain sources verified 2026-11-28: [Python 3.14.10](https://www.python.org/downloads/release/python-31410/),
[Django releases and support](https://www.djangoproject.com/download/),
[uv 0.13.10](https://github.com/astral-sh/uv/releases/tag/0.13.10).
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

F0.3-I1 and F0.3-I1-R1 found missing explicit Django 6.1 declarations for
`django-environ`, `django-rq`, `pytest-django` and the sidecar, and missing
Django 6.1 and DRF 3.18 declarations for `drf-spectacular`. These are not
confirmed incompatibilities. Practical checks remain assigned to F0.5–F0.7.

F0.3-I3-R1 provisioned managed Python 3.14.10 on Windows x64 and installed both
locked profiles in separate temporary environments. The lock contained 44
entries including the virtual project; Windows development and production
selected 43 and 24 external packages respectively, including 13 direct
requirements. These platform-specific counts are observations, not guarantees.
All direct versions matched this matrix. `uv pip check` passed for both
profiles; psycopg selected its binary implementation in both. Applicable
imports and Ruff, pytest and pre-commit executable smoke checks passed.
`django-rq` requires Django settings, so its configured import remains F0.5.
A disposable mismatched uv requirement was rejected. Lock consistency and
preservation passed, with SHA-256
`289416e93cc05863b87f09f50d428910eead598f47e603408dd1da4a8a83eceb`.

### Implementation review conclusions

The human-approved F0.3-I3 review conclusions are separate from architectural
decisions: R1 accepts the generated lockfile; R2 retains uv 0.13.10 with the
advisory discrepancy documented; R3 adopts native auditing with its
limitations and mandatory security exception enforcement before CI acceptance;
R4 accepts temporary verification environments, with host `.venv` optional.
No architectural decision or cumulative count changes.

### Historical uv 0.13.10 advisory and audit evidence

The original F0.3 acceptance used uv 0.13.10. F0.3-I1-R1 on 2026-11-29
found that upstream fix commit `ac154af` is included in
uv 0.13.10, supported by the [release notes](https://github.com/astral-sh/uv/releases/tag/0.13.10)
and [upstream comparison](https://api.github.com/repos/astral-sh/uv/compare/ac154af...0.13.10).
The [GHSA-vjvj-3m3f-fgmm advisory](https://github.com/astral-sh/uv/security/advisories/GHSA-vjvj-3m3f-fgmm)
says 0.13.10 addresses the issue, but its structured patched-version field
says `>0.13.10`. This remains part of the historical record. Package
audits do not independently establish the security of the uv executable.
No suppression or exception is introduced.

F0.3-I3-R1 native locked JSON audits returned zero findings for the 43-package
Windows development and 24-package production selections. Audit service
failure and offline mode returned nonzero. Native audit covers selected direct
and transitive dependencies, groups and extras, and can report identifiers and
available fixes; no finding was available to exercise that output. Audit and
its JSON schema are experimental. That run did not verify Linux selections.
A successful zero-finding audit is not proof of absence of vulnerabilities.
Exception approval, documentation and expiry enforcement is required before
F0.8 acceptance and is not yet implemented.

### F0.4-C3-B uv 0.13.11 verification

F0.4-I1-R2 verified the amended pin on 2026-12-09. The
[Astral release](https://github.com/astral-sh/uv/releases/tag/0.13.11)
satisfies the [structured patched range](https://api.github.com/repos/astral-sh/uv/security-advisories/GHSA-vjvj-3m3f-fgmm),
and the [tag comparison](https://api.github.com/repos/astral-sh/uv/compare/ac154af...0.13.11)
includes the fix. The Windows AMD64 archive matched its published hash,
the executable passed Authenticode validation, and both Windows locked
profiles passed the package checks and native audits. The repository
lock check passed without changing the lock bytes. See the
[R2 verification record](../development/f0.4-i1-prerequisites.md#c3--uv-patch-amendment)
for exact image digests, provenance limits and results. Those Windows checks
did not replace the original F0.3 acceptance or verify Linux execution.
Package audits still do not verify the uv executable.

### Linux AMD64 verification

[F0.4-I2](../development/f0.4-i2-verification.md) verified both locked
image profiles with uv 0.13.11 on Linux AMD64 against the original lock.
[F0.4-I3-R1](../development/f0.4-i3-verification.md#i3-r1--approved-remediation-and-verification)
reverified both profiles and audits after the C8-B Django update. The
active lock SHA-256 is
`8afc003c09e24575c3aee4fd3cd8c7674d786bc17ea2e1037a2fda0868b165e8`.
ARM64 image metadata was verified; ARM64 execution remains unverified.

## 6. Lockfile and commands

Maintain one committed uv-generated `uv.lock` for both profiles; never edit
manually. Use exact synchronization and locked execution by default.
`uv sync --locked` is exact by default; `uv run --locked` synchronizes inexactly by default.
Use `uv run --locked --exact` to enforce exactness during execution, or sync
exactly beforehand and avoid subsequent environment mutation. Frozen
mode requires justification and an independent consistency check. Do not
routinely use pip or uv pip install to mutate project environments; isolate
experiments. Production startup executes installed binaries without resolving
or downloading dependencies. Platform markers may yield different artifacts.

| Operation             | Approved command                      |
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

Use native uv auditing with the limitations above and the operational process
in the [dependency-management guide](../development/dependency-management.md).
Audit every applicable CI run; block unapproved vulnerabilities.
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

- [x] Exact Python and uv pins enforced; valid metadata, groups and constraints.
- [x] One generated lockfile; consistency passes; deviations reviewed; no unauthorized overrides.
- [x] Locked development and production installations succeed on required verification platform.
- [x] Development tools absent from production profile; applicable import and executable smoke checks pass.
- [x] Routine locked commands leave lockfile unchanged.
- [x] Release metadata, security advisories and auditing strategy verified.
- [x] Compatibility gaps documented; no unresolved blocking conflicts or unapproved vulnerabilities.
- [x] Registers 04/05 and this contract complete; README and docs index consistent.
- [x] Dependency-management guide complete with prerequisites, setup, profiles, commands, updates, verification, security and troubleshooting.
- [x] No tracked virtual environments or unrelated changes were found; a basic
  tracked-file secret-pattern scan found no matches. This is not comprehensive
  secret detection.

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
