# Inusai API

Backend API for Inusai, an intelligent, interactive and extensible learning
platform. Inusai 2.0 aims to provide a foundation that can evolve with the
platform and its learners.

**Think big. Start simple. Build iteratively.**

## Project status

Inusai 2.0 is in the project foundation stage. The initial architecture and
foundation contract have been approved, and repository initialization is
complete. F0.3 is completed and accepted. The F0.4 Docker infrastructure
design is accepted; infrastructure implementation remains pending.
I1 documentation is closed; controlled local implementation awaits review.
Application implementation remains planned.

## Engineering philosophy

We favor simple, explicit and composable solutions, with security, testability
and maintainability built in. We make human-led architectural decisions,
deliver small milestones and measure before optimizing.

## Planned technology

The selected stack is Python, Django and Django REST Framework, backed by
PostgreSQL, Redis and Django RQ. The architecture is an evolutionary modular
monolith. The Python dependency foundation uses uv and includes pytest. Docker
and Compose infrastructure is planned.

## Development workflow

Explore, decide and define each scoped milestone before implementation; review
and verify the result, learn from it, and then commit. Work uses purpose-based
branches, Conventional Commits and fast-forward-only integration into `main`.
See [AGENTS.md](AGENTS.md) for engineering and collaboration conventions.

For setup and maintenance, see the
[dependency-management guide](docs/development/dependency-management.md).

## Documentation

See the [documentation index](docs/index.md) for the approved architecture,
foundation contract, roadmap and product vision.
