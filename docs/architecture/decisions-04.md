# Inusai API 2.0 — Decision Register 04

**Date:** 2026-11-28

**Status:** Accepted F0.3 design, part 1 (31 decisions; 148 cumulative at this checkpoint).

Companion to Decision Registers 01–03. Covers F0.3-D1–D5: Python project
and dependency management. Existing accepted foundation decisions remain valid.

## Accepted decisions

| ID        | Choice | Accepted decision                                                                                              |
| --------- | ------ | -------------------------------------------------------------------------------------------------------------- |
| F0.3-D1.1 | B      | Support Python 3.14 through `>=3.14,<3.15`.                                                                    |
| F0.3-D1.2 | B      | Select a verified stable Python patch version; pin explicitly and update deliberately.                         |
| F0.3-D1.3 | C      | Commit `.python-version` with the exact selected patch version, aligned with Docker.                           |
| F0.3-D1.4 | B      | Prefer uv-managed Python for optional local environments.                                                      |
| F0.3-D1.5 | B      | Docker-first development with optional local tooling; separate host and container virtual environments.        |
| F0.3-D2.1 | A      | Use the official Astral standalone installer for local uv installation.                                        |
| F0.3-D2.2 | B      | Select and explicitly pin a verified stable uv version across local, Docker and CI environments.               |
| F0.3-D2.3 | B      | Enforce the exact uv version through `pyproject.toml`; uv is not an application dependency.                    |
| F0.3-D2.4 | B      | Copy uv executables from a pinned official Astral Docker image.                                                |
| F0.3-D2.5 | B      | Permit local automatic Python downloads; disable them in Docker; explicitly provision Python in CI.            |
| F0.3-D2.6 | B      | Perform dedicated, reviewed uv updates without implicit application dependency upgrades.                       |
| F0.3-D3.1 | B      | Non-packaged Django application managed by uv and executed from source.                                        |
| F0.3-D3.2 | B      | Explicitly disable project packaging through uv configuration; no build backend.                               |
| F0.3-D3.3 | A      | Python project metadata name `inusai-api`.                                                                     |
| F0.3-D3.4 | A      | Initial software version `0.0.0`, independent of product generation, HTTP API version and milestone.           |
| F0.3-D3.5 | B      | Essential metadata plus useful project information; defer distribution-oriented metadata and license metadata. |
| F0.3-D3.6 | A      | Static software version in `pyproject.toml`, updated deliberately.                                             |
| F0.3-D4.1 | A      | Centralize supported Python tooling configuration in `pyproject.toml`; extract only when justified.            |
| F0.3-D4.2 | B      | Order configuration sections logically by responsibility.                                                      |
| F0.3-D4.3 | A      | Use standardized PEP 735 dependency groups for development requirements.                                       |
| F0.3-D4.4 | A      | Maintain one development dependency group named `dev`.                                                         |
| F0.3-D4.5 | A      | Alphabetical dependency ordering and consistent TOML formatting conventions.                                   |
| F0.3-D4.6 | B      | Introduce configuration at the corresponding milestone; no speculative placeholder sections.                   |
| F0.3-D4.7 | A      | Use the default public PyPI index; justify and review any additional package sources.                          |
| F0.3-D5.1 | A      | Declare Django and Django REST Framework as direct runtime dependencies during F0.3.                           |
| F0.3-D5.2 | B      | Use `psycopg[binary]` for PostgreSQL connectivity.                                                             |
| F0.3-D5.3 | B      | Declare `django-environ` as a direct runtime dependency for environment configuration.                         |
| F0.3-D5.4 | C      | Declare `django-rq` and `redis` directly; retain `rq` as transitive until directly needed.                     |
| F0.3-D5.5 | B      | Declare `drf-spectacular` and `drf-spectacular-sidecar` as runtime dependencies.                               |
| F0.3-D5.6 | B      | Establish the complete approved F0 dependency foundation during F0.3; defer future domain dependencies.        |
| F0.3-D5.7 | B      | Declare direct requirements; let uv resolve and lock transitive dependencies; justify additional constraints.  |

## Resulting configuration contract

Local environments use `.venv`; Docker uses `/opt/venv` outside the `/app`
bind mount. Virtual environments must not be committed or shared between host
and container. Docker remains the authoritative application runtime.

The project description is: Backend API for Inusai, an intelligent,
interactive and extensible learning platform. Metadata includes name, version,
description, readme, requires-python and dependencies. The README is
`README.md`. Authors, maintainers, license, keywords, classifiers and project
URLs are deferred; distribution entry points are not required.

F0.3 introduces `[project]`, `[dependency-groups]` and `[tool.uv]` in that
order. Ruff, pytest and coverage configuration follow in F0.6. No build-system
section or separate requirements files are required.

TOML conventions: four-space indentation in multiline arrays, double quotes
by default, one dependency per line, alphabetical dependency ordering, trailing
commas in multiline arrays, minimal intention-oriented comments, one blank
line between sections, UTF-8, LF and a final newline.

## Runtime dependency inventory

| Package                   | Responsibility                    |
| ------------------------- | --------------------------------- |
| `django`                  | Application framework             |
| `django-environ`          | Environment configuration         |
| `django-rq`               | Django background job integration |
| `djangorestframework`     | HTTP API framework                |
| `drf-spectacular`         | OpenAPI schema generation         |
| `drf-spectacular-sidecar` | Local documentation assets        |
| `psycopg[binary]`         | PostgreSQL connectivity           |
| `redis`                   | Redis connectivity                |

Infrastructure supplies environment variables; Django does not read `.env`
files directly. Documentation endpoints remain disabled in production by
default. PostgreSQL and Redis servers are infrastructure services rather than
Python dependencies. Knox remains selected but deferred to the Users domain.

## Continuation and verification status

F0.3-D6–D10 are finalized in [Decision Register 05](decisions-05.md).
[Foundation Contract 02](foundation-contract-02.md) consolidates both registers.
The later D7 decisions supersede the earlier Django 6.0.10 candidate with
Django 6.1.3, conditionally. Python 3.14.10 and uv 0.13.10 are selected targets.
All 75 F0.3 decisions are accepted (192 cumulative). Implementation, release
revalidation, security review, artifact checks, resolution and installation
remain pending. No operational compatibility is asserted.
