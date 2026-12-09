# Inusai API 2.0 — Decision Register 06

**Date:** 2026-12-02

**Status:** Accepted foundation design (46 decisions; 238 cumulative).

**Scope:** F0.4-D1–D5.

Read alongside [Foundation Contract 03](foundation-contract-03.md).
Earlier accepted decisions remain valid unless explicitly revised.
All choices below are human-approved; implementation is pending.

## Decision register

### D1 --- Docker architecture and boundaries

| ID | Choice | Accepted decision |
| --- | --- | --- |
| F0.4-D1.1 | B | Complete development infrastructure with four service definitions and a shared application image. |
| F0.4-D1.2 | B | Start infrastructure independently; verify application services through one-off containers; defer full application startup to F0.5. No placeholder processes. |
| F0.4-D1.3 | B | Development infrastructure plus isolated Linux verification of both dependency profiles. |
| F0.4-D1.4 | B | Preserve the accepted repository layout; introduce supporting files only when justified. |
| F0.4-D1.5 | B | Exactly four Compose services: `api`, `worker`, `db`, `redis`; use native diagnostic tools. |
| F0.4-D1.6 | B | Comprehensive infrastructure verification with explicit application-level deferrals. |
| F0.4-D1.7 | B | Verify the primary Windows-hosted Linux container platform; design for portability and distinguish verified from intended support. |

### D2 --- Official images and platform compatibility

| ID | Choice | Accepted decision |
| --- | --- | --- |
| F0.4-D2.1 | B | Retain approved candidate versions subject to security and compatibility verification. |
| F0.4-D2.2 | B | Consistent Debian Trixie runtime distribution policy. |
| F0.4-D2.3 | B | Official Astral binary-only image from GHCR. |
| F0.4-D2.4 | B | Pin exact version tags and SHA-256 digests. |
| F0.4-D2.5 | B | Pin multi-platform image index digests; record resolved platform-specific digests. |
| F0.4-D2.6 | B | Native platform selection by default; verify AMD64 and ARM64 artifacts; justify overrides. |
| F0.4-D2.7 | B | Minimal, justified system dependencies. |
| F0.4-D2.8 | B | Verify official origin, tags, digests, artifacts, actual versions, distribution and available security/provenance evidence. |
| F0.4-D2.9 | B | Scheduled reviews and explicit security-driven updates; no automatic merges. |

D2.2 was reopened and subsequently finalized as B, not the revised proposed
option C. The binary-only uv source is exempt from the Debian runtime policy.

### D3 --- Dockerfile architecture and build stages

| ID | Choice | Accepted decision |
| --- | --- | --- |
| F0.4-D3.1 | B | One Dockerfile with named build stages. |
| F0.4-D3.2 | B | Shared base and independent dependency profile stages. |
| F0.4-D3.3 | B | Runtime dependency verification target, not a production deployment image. |
| F0.4-D3.4 | B | Shared API and worker application image; service-specific Compose commands. |
| F0.4-D3.5 | B | Repository-root build context with restrictive `.dockerignore`. |
| F0.4-D3.6 | B | Development source bind mount; runtime dependency verification without application source. |
| F0.4-D3.7 | B | Cache-oriented layer organization; separate dependency inputs from source changes. |
| F0.4-D3.8 | B | Defer custom entrypoint scripts until justified. |
| F0.4-D3.9 | B | Explicit named build targets in project workflows. |

### D4 --- uv installation and build caching

| ID | Choice | Accepted decision |
| --- | --- | --- |
| F0.4-D4.1 | B | Copy official `uv` and `uvx` executables. |
| F0.4-D4.2 | B | Use the image-provided Python exclusively; disable automatic downloads. |
| F0.4-D4.3 | B | Explicit virtual environment configuration and PATH. |
| F0.4-D4.4 | B | Locked, exact dependency synchronization during image builds only. |
| F0.4-D4.5 | B | Docker layer caching combined with BuildKit uv cache mounts. |
| F0.4-D4.6 | B | Explicit copy link mode. |
| F0.4-D4.7 | B | No proactive bytecode compilation during F0.4. |
| F0.4-D4.8 | B | Explicit image rebuilding following dependency changes. |
| F0.4-D4.9 | B | Direct execution of installed binaries during normal container operation. |
| F0.4-D4.10 | B | Independent and comprehensive Linux dependency profile verification. |

### D5 --- Users, permissions and filesystem

| ID | Choice | Accepted decision |
| --- | --- | --- |
| F0.4-D5.1 | B | Dedicated `inusai` user and group without administrative privileges. |
| F0.4-D5.2 | B | Configurable build-time UID/GID with defaults; reject invalid or conflicting IDs. |
| F0.4-D5.3 | B | Root only where necessary during image preparation; final application targets run non-root. |
| F0.4-D5.4 | B | Root-owned virtual environment with application read and execute access, not write access. |
| F0.4-D5.5 | B | Read-write source bind mount with host-managed permissions; no recursive ownership changes. |
| F0.4-D5.6 | B | Responsibility-based filesystem layout. |
| F0.4-D5.7 | B | Prevent import-time bytecode writes; permit appropriate development-tool caches. |
| F0.4-D5.8 | B | Build cache ownership and permissions aligned with the build identity. |
| F0.4-D5.9 | B | Targeted filesystem and privilege hardening. |
| F0.4-D5.10 | B | Persist only explicitly required state. |
| F0.4-D5.11 | B | Comprehensive identity, permission and persistence verification. |

## Verification status

Design accepted, not implemented. See Foundation Contract 03 for detailed
requirements and the [implementation plan](../development/f0.4-implementation-plan.md)
for verification ownership. No security exception or version substitution
is authorized by this register.
