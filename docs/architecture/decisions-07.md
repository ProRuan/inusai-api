# Inusai API 2.0 — Decision Register 07

**Date:** 2026-12-02

**Status:** Accepted foundation design (66 decisions; 304 cumulative).

**Scope:** F0.4-D6–D10.

Read alongside [Foundation Contract 03](foundation-contract-03.md).
Earlier accepted decisions remain valid unless explicitly revised.
All choices below are human-approved; implementation is pending.

## Decision register

### D6 --- Docker Compose structure and service configuration

| ID | Choice | Accepted decision |
| --- | --- | --- |
| F0.4-D6.1 | B | Single explicit `compose.dev.yml`; modern Compose Specification without obsolete `version`. |
| F0.4-D6.2 | B | Explicit default project name with standard override support. |
| F0.4-D6.3 | B | Stable service names and Compose-generated container names; no `container_name`. |
| F0.4-D6.4 | B | Shared application configuration through a YAML extension and anchor. |
| F0.4-D6.5 | B | Explicit project-scoped shared local development image; separate runtime verification tag. |
| F0.4-D6.6 | B | Shared Compose build configuration with explicit build workflow. |
| F0.4-D6.7 | B | Explicit local builds, no application registry pulls and controlled digest-pinned upstream retrieval. |
| F0.4-D6.8 | B | Temporary `app` activation profile during F0.4. |
| F0.4-D6.9 | B | Defer application commands; use explicit one-off verification commands without placeholders. |
| F0.4-D6.10 | B | Long syntax for source bind mount, no automatic host path creation; simple named-volume declarations where sufficient. |
| F0.4-D6.11 | B | Compose-managed project-scoped named volumes. |
| F0.4-D6.12 | B | Native validation and inspection of resolved Compose configuration. |

### D7 --- Environment variables, configuration and secrets

| ID | Choice | Accepted decision |
| --- | --- | --- |
| F0.4-D7.1 | B | One untracked local `.env` and one committed `.env.example`. |
| F0.4-D7.2 | B | Explicit environment file selection in documented Compose workflows. |
| F0.4-D7.3 | B | Explicit service-specific environment injection. |
| F0.4-D7.4 | B | Established component-specific variable names and project conventions. |
| F0.4-D7.5 | B | Architectural constants remain in owning configuration files. |
| F0.4-D7.6 | B | Require critical values; permit safe documented non-sensitive defaults. |
| F0.4-D7.7 | B | Complete database URL and explicit PostgreSQL initialization variables; verify consistency and encoding. |
| F0.4-D7.8 | B | Complete Redis URL with explicit logical database selection. |
| F0.4-D7.9 | B | Untracked local credentials injected through container environment. |
| F0.4-D7.10 | B | Complete documented template with safe defaults and explicit secret placeholders. |
| F0.4-D7.11 | B | Protect secrets across source control, build context, image layers and diagnostic output. |
| F0.4-D7.12 | B | Layered fail-fast validation at appropriate configuration boundaries. |
| F0.4-D7.13 | B | Explicit recreation and state-aware configuration changes. |

### D8 --- Networking, ports and service isolation

| ID | Choice | Accepted decision |
| --- | --- | --- |
| F0.4-D8.1 | B | One project-scoped default Compose network. |
| F0.4-D8.2 | B | Standard Docker bridge networking. |
| F0.4-D8.3 | B | Compose DNS and stable service names. |
| F0.4-D8.4 | B | API listens on container interfaces; publish only to host loopback. |
| F0.4-D8.5 | B | Configurable API host port with fixed container port. |
| F0.4-D8.6 | B | No PostgreSQL, Redis or worker host port publication. |
| F0.4-D8.7 | B | Standard outbound connectivity; no internal-only network. |
| F0.4-D8.8 | B | Avoid redundant `expose` declarations. |
| F0.4-D8.9 | B | Independent project-scoped networks. |
| F0.4-D8.10 | B | Defer additional mobile client access until required. |
| F0.4-D8.11 | B | Comprehensive discovery, connectivity and exposure verification. |

### D9 --- PostgreSQL and Redis configuration

| ID | Choice | Accepted decision |
| --- | --- | --- |
| F0.4-D9.1 | B | Official PostgreSQL 18 storage layout; no custom PGDATA override. |
| F0.4-D9.2 | B | Official image initialization using approved environment variables. |
| F0.4-D9.3 | B | Dedicated development database role with documented elevated privileges. |
| F0.4-D9.4 | B | Password-based PostgreSQL TCP authentication using secure official defaults. |
| F0.4-D9.5 | B | UTF-8, UTC and verified locale baseline. |
| F0.4-D9.6 | B | Official PostgreSQL defaults with justified exceptions. |
| F0.4-D9.7 | B | Explicit minimal Redis startup options in Compose. |
| F0.4-D9.8 | B | AOF every second as primary persistence; retain default RDB snapshots. |
| F0.4-D9.9 | B | `noeviction` without an arbitrary initial memory limit. |
| F0.4-D9.10 | B | Redis logical database 0 for development and 1 for testing; guarded cleanup. |
| F0.4-D9.11 | B | Private project network, no development Redis password and verified official image behavior. |
| F0.4-D9.12 | B | Native administration tools through existing containers. |
| F0.4-D9.13 | B | Preserve persistent data by default; independently selectable explicit destructive resets. |
| F0.4-D9.14 | B | Manual data protection guidance; automated backup architecture deferred. |
| F0.4-D9.15 | B | Comprehensive configuration, authentication and persistence verification. |

### D10 --- Health, startup and container lifecycle

| ID | Choice | Accepted decision |
| --- | --- | --- |
| F0.4-D10.1 | B | Native infrastructure health checks defined in Compose. |
| F0.4-D10.2 | B | PostgreSQL readiness using native `pg_isready` over TCP. |
| F0.4-D10.3 | B | Redis native `PING` health check requiring successful `PONG`. |
| F0.4-D10.4 | B | Explicit service-appropriate health-check timing. |
| F0.4-D10.5 | B | API and worker independently depend on healthy PostgreSQL and Redis. |
| F0.4-D10.6 | B | Native Compose readiness waiting with bounded timeout. |
| F0.4-D10.7 | B | No automatic restart policy for local development services. |
| F0.4-D10.8 | B | Visible failures and explicit recovery; component-appropriate retry behavior later. |
| F0.4-D10.9 | B | Direct process execution and official infrastructure entrypoint behavior. |
| F0.4-D10.10 | B | Docker lightweight init for API and worker. |
| F0.4-D10.11 | B | Explicit service-specific graceful shutdown periods. |
| F0.4-D10.12 | B | Dependency-aware shutdown; application services before infrastructure. |
| F0.4-D10.13 | B | Defer application-specific health checks until meaningful behavior exists. |
| F0.4-D10.14 | B | Explicit lifecycle operations with persistent data preservation. |
| F0.4-D10.15 | B | Comprehensive startup, health, failure, shutdown and recovery verification. |

## Verification status

Design accepted, not implemented. See Foundation Contract 03 for detailed
requirements and the [implementation plan](../development/f0.4-implementation-plan.md)
for verification ownership. No security exception or version substitution
is authorized by this register.
