# Documentation

This index is the entry point for the project documentation. Architecture
documents record the approved design and its implementation requirements;
development documents describe the sequence of work.

- [Decision Register 01](architecture/decisions-01.md),
  [02](architecture/decisions-02.md),
  [03](architecture/decisions-03.md),
  [04](architecture/decisions-04.md),
  [05](architecture/decisions-05.md),
  [06](architecture/decisions-06.md),
  [07](architecture/decisions-07.md), and
  [08](architecture/decisions-08.md) record accepted architectural
  decisions and their rationale.
- [Foundation Contract 01](architecture/foundation-contract-01.md) defines
  actionable implementation requirements based on those decisions.
- [Foundation Contract 02](architecture/foundation-contract-02.md) records
  the F0.3 dependency foundation and evidence.
- [Foundation Contract 03](architecture/foundation-contract-03.md) defines
  the accepted F0.4 Docker infrastructure requirements.
- [Dependency management](development/dependency-management.md) describes
  operational setup, maintenance and security.
- [Engineering instructions](../AGENTS.md) define engineering and AI
  collaboration instructions.
- [F0 roadmap](development/f0-roadmap.md) defines approved implementation
  scope and sequencing.
- [F0.4 implementation plan](development/f0.4-implementation-plan.md)
  defines Docker infrastructure milestones and acceptance gates.
- [F0.4 prerequisite evidence](development/f0.4-i1-prerequisites.md)
  records image identity checks, accepted amendments and the I5 scanner gate.
- [F0.4-I2 verification](development/f0.4-i2-verification.md) records
  application image checks and the dependency fingerprint format.
- [F0.4-I3 verification](development/f0.4-i3-verification.md) records
  Compose infrastructure checks, I3-R1 remediation and I3-R2 review evidence.
- [Docker development](development/docker-development.md) covers local setup,
  operations and data handling.
- [F0.4-I4 verification](development/f0.4-i4-verification.md) records
  lifecycle and developer workflow checks.
- [F0.4-I5 verification](development/f0.4-i5-verification.md) records
  security checks and historical blockers. [Initial trust evidence](development/f0.4-i5-initial-trust.md)
  distinguishes the accepted owner signature check from pending gates.
- [I5 suspension and resumption](development/f0.4-i5-suspension.md)
  records the owner security review and conditions for a replacement.
- [Vision](vision.md) describes long-term product direction, not a binding
  feature contract.
- [README](../README.md) and this index provide orientation and navigation.

Decision registers, architecture contracts, and applicable engineering
instructions contain binding requirements. The roadmap defines approved work;
the vision describes longer-term aspirations. If binding documents conflict,
report the conflict and request human clarification before acting.

## Foundation status

F0.1 design is approved, and F0.2 and F0.3 are completed and accepted.
F0.4 architecture is accepted. I1 documentation is closed and I2 is
accepted. I3 including R1/R2 and I4 including R1-R3 are accepted.
C14 backup exclusions, R2.1 planning and the C15-E5-B owner-operated
first signature are accepted. C18-E1-B suspends executable verification
pending a suitable official Cosign release and fresh authorization.
I5 remains blocked, six scans unknown and I6 pending.
F0.5–F0.9 are pending. Historical status statements reflect when they
were written.
