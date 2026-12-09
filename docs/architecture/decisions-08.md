# Inusai API 2.0 — Decision Register 08

**Date:** 2026-12-02

**Status:** Accepted foundation design (33 decisions; 337 cumulative).

**Scope:** F0.4-D11–D12.

Read alongside [Foundation Contract 03](foundation-contract-03.md).
Earlier accepted decisions remain valid unless explicitly revised.
All choices below are human-approved; implementation is pending.

## Decision register

### D11 --- Development workflow, logging and troubleshooting

| ID | Choice | Accepted decision |
| --- | --- | --- |
| F0.4-D11.1 | B | Native Docker, Compose and uv commands initially. |
| F0.4-D11.2 | B | Documented explicit setup; no automatic overwrite or reset. |
| F0.4-D11.3 | B | Reuse resources; rebuild or recreate only as necessary. |
| F0.4-D11.4 | B | Explicit change-based rebuild and recreation policy. |
| F0.4-D11.5 | B | Build-time dependency fingerprint and explicit verification. |
| F0.4-D11.6 | B | Small focused verification utilities where justified. |
| F0.4-D11.7 | B | Docker-authoritative execution; optional host Python and uv. |
| F0.4-D11.8 | B | Installed development-image tools are authoritative. |
| F0.4-D11.9 | B | Standard streams and Docker-managed logs. |
| F0.4-D11.10 | B | Explicit bounded Docker local logging. |
| F0.4-D11.11 | B | Systematic non-destructive diagnostics. |
| F0.4-D11.12 | B | Explicit project-scoped administration and selective cleanup. |
| F0.4-D11.13 | B | Portable workflows with primary-platform verification. |
| F0.4-D11.14 | B | Concise README and dedicated Docker development guide. |
| F0.4-D11.15 | B | End-to-end documented workflow verification. |

### D12 --- Security, verification, documentation and acceptance

| ID | Choice | Accepted decision |
| --- | --- | --- |
| F0.4-D12.1 | B | Development-specific defense in depth; production boundaries. |
| F0.4-D12.2 | B | Verify official origins, tags, digests and platform artifacts. |
| F0.4-D12.3 | B | One established scanner; Trivy initial candidate. |
| F0.4-D12.4 | B | Scan four upstream and two resulting application images. |
| F0.4-D12.5 | B | Severity-based image vulnerability gates and exception review. |
| F0.4-D12.6 | B | Independent native uv audits for both locked profiles. |
| F0.4-D12.7 | B | Explicit narrowly scoped time-limited exceptions. |
| F0.4-D12.8 | B | Restrictive dedicated `.dockerignore`. |
| F0.4-D12.9 | B | Verify effective accepted privilege policy. |
| F0.4-D12.10 | B | Verify secret protection across relevant boundaries. |
| F0.4-D12.11 | B | Isolated verification resources for state-affecting checks. |
| F0.4-D12.12 | B | Layered positive and negative verification. |
| F0.4-D12.13 | B | Structured reproducible redacted evidence. |
| F0.4-D12.14 | B | All mandatory checks pass or have explicit approved exceptions. |
| F0.4-D12.15 | B | Formal registers and Foundation Contract 03. |
| F0.4-D12.16 | B | Focused independently reviewed implementation milestones. |
| F0.4-D12.17 | B | Human-controlled architectural change review. |
| F0.4-D12.18 | B | Accept F0.4 before beginning F0.5. |

## Verification status

Design accepted, not implemented. See Foundation Contract 03 for detailed
requirements and the [implementation plan](../development/f0.4-implementation-plan.md)
for verification ownership. No security exception or version substitution
is authorized by this register.
