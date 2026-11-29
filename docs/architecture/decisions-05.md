# Inusai API 2.0 — Decision Register 05

**Date:** 2026-11-28

**Status:** Accepted design (44 decisions; 192 cumulative).

Companion to [Register 04](decisions-04.md). Together they contain all 75
F0.3 decisions. F0.3 is completed and accepted.

## F0.3-D6 — Development dependencies

| ID        | Choice | Accepted decision                                                          |
| --------- | ------ | -------------------------------------------------------------------------- |
| F0.3-D6.1 | A      | Use Ruff exclusively for supported linting, formatting and import sorting. |
| F0.3-D6.2 | A      | Use pytest and pytest-django.                                              |
| F0.3-D6.3 | B      | Declare pytest-cov; keep coverage transitive unless directly required.     |
| F0.3-D6.4 | A      | Include pre-commit in the dev group.                                       |
| F0.3-D6.5 | C      | Prefer project-managed hooks; permit justified, pinned external hooks.     |
| F0.3-D6.6 | B      | Require meaningful annotations; defer dedicated static type checking.      |
| F0.3-D6.7 | B      | Add further development dependencies only for demonstrated needs.          |

## F0.3-D7 — Version constraints and compatibility

| ID         | Choice | Accepted decision                                                                  |
| ---------- | ------ | ---------------------------------------------------------------------------------- |
| F0.3-D7.1  | B      | Use bounded compatibility ranges.                                                  |
| F0.3-D7.2  | C      | Select package-specific upper boundaries.                                          |
| F0.3-D7.3  | B      | Adopt Django 6.1.3 subject to compatibility verification.                          |
| F0.3-D7.4  | B      | Select recent mutually compatible stable releases.                                 |
| F0.3-D7.5  | C      | Review each package boundary individually.                                         |
| F0.3-D7.6  | C      | Require staged verification throughout F0.3–F0.9.                                  |
| F0.3-D7.7  | B      | Use stable releases by default; require explicit approval for exceptions.          |
| F0.3-D7.8  | C      | Stop on compatibility conflicts, document them and request a decision.             |
| F0.3-D7.9  | B      | Approve the exact version matrix as a conditional implementation target.           |
| F0.3-D7.10 | B      | Document missing upstream support declarations and require practical verification. |
| F0.3-D7.11 | B      | Use a calendar-year sidecar boundary: `>=2026.10.1,<2027`.                         |
| F0.3-D7.12 | B      | Recheck versions before implementation; report necessary changes for approval.     |

## F0.3-D8 — Lockfile and reproducibility

| ID        | Choice | Accepted decision                                                  |
| --------- | ------ | ------------------------------------------------------------------ |
| F0.3-D8.1 | B      | Maintain one committed shared uv.lock.                             |
| F0.3-D8.2 | B      | Target approved initial versions and review deviations.            |
| F0.3-D8.3 | B      | Use locked synchronization by default.                             |
| F0.3-D8.4 | B      | Install environment-specific dependency profiles.                  |
| F0.3-D8.5 | B      | Prefer uv run --locked for development commands.                   |
| F0.3-D8.6 | B      | Require exact environment synchronization.                         |
| F0.3-D8.7 | C      | Require explicit lockfile checks and locked synchronization.       |
| F0.3-D8.8 | B      | Prefer targeted updates; permit explicitly reviewed bulk upgrades. |

## F0.3-D9 — Maintenance and security

| ID        | Choice | Accepted decision                                                              |
| --------- | ------ | ------------------------------------------------------------------------------ |
| F0.3-D9.1 | B      | Review dependencies monthly; address security events without waiting.          |
| F0.3-D9.2 | C      | Prioritize vulnerabilities by severity, exploitability, exposure and impact.   |
| F0.3-D9.3 | B      | Prefer native uv auditing subject to verification; seek approval for fallback. |
| F0.3-D9.4 | B      | Enable security alerts and security update proposals where supported.          |
| F0.3-D9.5 | C      | Block unapproved vulnerabilities; allow documented temporary exceptions.       |
| F0.3-D9.6 | B      | Use trusted sources, locked artifacts and reviewed exceptions.                 |
| F0.3-D9.7 | B      | Proactively manage technology lifecycles.                                      |
| F0.3-D9.8 | B      | Maintain dedicated dependency-management documentation.                        |

## F0.3-D10 — Documentation and acceptance

| ID         | Choice | Accepted decision                                                                        |
| ---------- | ------ | ---------------------------------------------------------------------------------------- |
| F0.3-D10.1 | B      | Retain Register 04 for D1–D5; create Register 05 for D6–D10.                             |
| F0.3-D10.2 | B      | Create Foundation Contract 02 for F0.3.                                                  |
| F0.3-D10.3 | B      | Create dedicated dependency-management documentation linked from README.                 |
| F0.3-D10.4 | B      | Record versions, sources, dates, compatibility evidence and limitations in the contract. |
| F0.3-D10.5 | B      | Limit F0.3 to Python project and dependency foundation.                                  |
| F0.3-D10.6 | B      | Use four focused implementation milestones I1–I4.                                        |
| F0.3-D10.7 | C      | Require complete milestone-specific acceptance and documented deferred checks.           |
| F0.3-D10.8 | B      | Accept documented non-blocking limitations; reject blocking issues.                      |
| F0.3-D10.9 | B      | Review and commit meaningful checkpoints only with explicit authorization.               |

## Resulting contract

See [Foundation Contract 02](foundation-contract-02.md) for the exact version
matrix, operational policies, evidence requirements and acceptance gates.
I3-R1 verified resolution and isolated Windows installations; integration
checks remain deferred by milestone. F0.3 is completed and accepted.
