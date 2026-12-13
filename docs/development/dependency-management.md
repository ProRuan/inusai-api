# Dependency management

**Date:** 2026-11-29

**Status:** F0.3 completed and accepted.

## Purpose and prerequisites

Docker is the authoritative application runtime; host tooling is optional.
Use Python 3.14.10 and uv 0.13.11. Direct dependencies are declared in
`pyproject.toml`; uv resolves their transitive dependencies in the shared
`uv.lock`. See [Foundation Contract 02](../architecture/foundation-contract-02.md)
for constraints, evidence and deferred verification.

## uv installation

Use the [official Astral standalone installation instructions](https://docs.astral.sh/uv/getting-started/installation/)
and the [version-specific 0.13.11 release](https://github.com/astral-sh/uv/releases/tag/0.13.11).
On PowerShell, the version-specific installer is:

```powershell
irm https://astral.sh/uv/0.13.11/install.ps1 | iex
```

If execution policy prevents scripts, download the appropriate standalone
archive from the official release instead. Verify its checksum against the
official release checksum asset where available, extract the executables and
place them in a user-selected location on `PATH`, or invoke them by path.
Do not weaken execution policies. Verify the selected executable:

```text
uv --version
```

## Python provisioning and environments

uv can provision managed Python locally with `uv python install 3.14.10`.
The committed `.python-version` selects that exact patch; the project supports
`>=3.14,<3.15`. The range does not replace the exact environment pin.
Docker and CI must align with the pin; Docker disables automatic downloads.

A host `.venv` is optional. F0.3-I3-R1 verified both profiles in separate
temporary Windows environments; those paths are not prerequisites.
Keep environments separate and excluded from Git.

The verified container environment is `/opt/venv`, outside the `/app`
source bind mount. [F0.4-I2](f0.4-i2-verification.md) verified the image
profiles; [F0.4-I3/R1](f0.4-i3-verification.md) verified the Compose
infrastructure and rechecked the images on Linux AMD64. Use the
[Docker development guide](docker-development.md) for the developer workflow.
I5 owns the mandatory scanner gate, F0.5 configured Django and RQ startup,
and F0.8 CI.

## Installation profiles

```text
uv sync --locked --group dev
uv sync --locked --no-dev
```

These select development and production profiles from one lockfile. Production
excludes the dev group. `uv sync` removes extraneous packages by default.
Running these commands consecutively against the same environment changes its
installed profile: the production sync removes development-only packages. Use
separate environments for isolated profile verification and do not share host
and container state. Locked synchronization fails if the lockfile needs updating.

## Development commands

```text
uv run --locked <command>
uv run --locked --exact <command>
uv tree --locked
uv lock --check
```

Locked execution checks the lockfile but synchronizes inexactly by default;
extraneous packages may remain. The `--exact` variant removes them. A preceding
exact `uv sync --locked` also establishes the selected profile, provided the
environment is not subsequently mutated. The tree inspects the selected graph;
`uv lock --check` checks consistency without updating the lockfile. Frozen mode
requires justification and an independent consistency check. Avoid routine
`pip` or `uv pip install` changes to project environments.

## Dependency changes

Use `uv add <package>` for runtime, `uv add --dev <package>` for development,
and `uv remove <package>` or `uv remove --dev <package>` for direct removals.
Use approved package-specific bounded constraints, and approve new dependencies
and any exception to the source, stability or constraint policies. Run
`uv lock` to regenerate or reconcile after deliberate changes. Prefer targeted
`uv lock --upgrade-package <package>`; use `uv lock --upgrade` only for an
explicitly reviewed bulk upgrade. Review all direct and transitive lockfile
changes, release information, security and applicable checks before an
authorized commit. Never edit `uv.lock` manually: uv generates its complete
resolution, markers and artifact information.

The active Django bound is `>=6.1.4,<6.2`, with 6.1.4 locked.
[F0.4-I3-R1](f0.4-i3-verification.md#c8-b--django-remediation) records the
approved targeted update, new input hashes and locked audit results.

## Security and maintenance

Review dependencies monthly, lifecycles quarterly, and security events when
they arise. Prioritize severity, exploitability, exposure and application
impact. Assess critical issues immediately and mitigate as soon as possible;
review high within seven days, medium within 30 days, and low at the next
scheduled review. Active exploitation can change priority. Review toolchain
upgrades separately from application dependencies. Use trusted official
sources and the default PyPI index; alternative indexes, forks, Git dependencies,
prereleases, yanked releases and overrides require explicit approval, rationale,
risk and a replacement or removal plan. Hashes do not prove package safety.

The verified native audit commands are:

```text
uv audit --locked --output-format json
uv audit --locked --no-dev --output-format json
```

The first includes dependency groups and extras; the second excludes `dev`.
They inspect selected direct and transitive packages using an online service.
The interface and JSON schema are experimental; review changes when upgrading
uv. A successful zero-finding result reflects available advisory data and the
selected platform and profile. A nonzero exit, service failure, unavailable
network or incomplete output is a failed audit, not a clean result. Investigate
and rerun; do not accept an incomplete audit as passing. Package audits do not
independently assess the uv executable. See the contract for its advisory.

### Security exception process

Unapproved findings block acceptance. A proposed temporary exception must
record vulnerability identifier, affected package and version, application
exposure and risk, reason for acceptance, mitigation, explicit approval and
expiration or review date. Expired exceptions must fail. Native ignore options
alone do not enforce this process. Automated approval, documentation and expiry
enforcement and audit failure handling are mandatory F0.8 acceptance gates;
they are not implemented yet. No exception or suppression is established here.

## Troubleshooting

- Missing uv: install the approved version or invoke its selected executable
  directly. Check `uv --version`; use 0.13.11 when the requirement rejects it.
- Missing interpreter: run `uv python install 3.14.10` with network access,
  then check `uv python find 3.14.10`.
- PowerShell blocks the installer: use the manual release archive above.
- Cache or directory access denied: use an accessible isolated directory for
  `UV_CACHE_DIR`, `UV_PYTHON_INSTALL_DIR` or `UV_PROJECT_ENVIRONMENT` without
  changing persistent host configuration.
- Network denied: restore approved access to official sources; do not interpret
  an unsuccessful download or audit as success.
- Inconsistent lock: inspect intentional project changes and run `uv lock`,
  then review the resulting diff. Do not bypass consistency with frozen mode.
- Resolution conflict: inspect constraints and `uv tree`; request a decision
  before changing approved ranges or adding overrides.
- Missing Django settings in early smoke checks: configured `django-rq`
  imports require the planned F0.5 settings; an unconfigured import failure
  does not establish that integration works.
