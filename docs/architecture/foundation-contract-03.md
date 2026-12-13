# Inusai API 2.0 — Foundation Contract 03

**Date:** 2026-12-02

**Status:** I1 documentation closed; infrastructure and acceptance pending.

## 1. Purpose and authority

Think big. Start simple. Build iteratively. This contract consolidates 145
accepted F0.4 decisions in [Register 06](decisions-06.md),
[Register 07](decisions-07.md) and [Register 08](decisions-08.md).
Total accepted decisions: 337. Read alongside
[Foundation Contract 01](foundation-contract-01.md),
[Foundation Contract 02](foundation-contract-02.md) and
[the implementation plan](../development/f0.4-implementation-plan.md).
See [F0.4 prerequisite evidence](../development/f0.4-i1-prerequisites.md)
for dated verification results and open blockers.
Earlier requirements remain valid unless explicitly refined here. The
optional API host port override retains the loopback-only boundary.

## 2. Application images, dependencies and filesystem

### Infrastructure and image baseline

| Service  | Image                     | F0.4 execution       |
| -------- | ------------------------- | -------------------- |
| `api`    | Shared development image  | One-off verification |
| `worker` | Shared development image  | One-off verification |
| `db`     | Official PostgreSQL image | Operational          |
| `redis`  | Official Redis image      | Operational          |

The runtime verification target is not a fifth Compose service. Database
and Redis data use independent named volumes. Application source is supplied
by a host bind mount. Full Django and RQ startup belongs to F0.5.

| Component  | Conditional image tag          |
| ---------- | ------------------------------ |
| Python     | `python:3.14.10-slim-trixie`   |
| uv         | `ghcr.io/astral-sh/uv:0.13.11` |
| PostgreSQL | `postgres:18.7-trixie`         |
| Redis      | `redis:8.10.3-trixie`          |

The [I1 image evidence](../development/f0.4-i1-prerequisites.md#image-references)
records verified multi-platform index and platform digests. For the active
uv tag, use the index digest in the
[C3-B amendment](../development/f0.4-i1-prerequisites.md#c3--uv-patch-amendment),
not the historical 0.13.10 digest. Pin verified index digests and record
resolved platform digests. Do not silently substitute versions or change
dependencies. Review versions and digest freshness monthly, lifecycle
quarterly and security advisories when relevant events occur. Major
upgrades require a dedicated milestone.

### Dockerfile and dependency profiles

| Property                    | Contract                   |
| --------------------------- | -------------------------- |
| Dockerfile                  | `docker/django/Dockerfile` |
| Build context               | Repository root            |
| Context exclusions          | `.dockerignore`            |
| Shared stage                | `base`                     |
| Development target          | `development`              |
| Runtime verification target | `runtime`                  |
| Target selection            | Explicit                   |
| Custom entrypoint           | Deferred                   |

Both profile stages inherit independently from `base`, which contains no
installed application dependency profile. The runtime target never inherits
development dependency layers. The development image is shared by API and
worker. The runtime target is not a production deployment image.

| Configuration             | Value                 |
| ------------------------- | --------------------- |
| Python                    | `3.14.10`             |
| uv                        | `0.13.11`             |
| `UV_PYTHON_DOWNLOADS`     | `never`               |
| `UV_PYTHON_PREFERENCE`    | `only-system`         |
| `UV_PROJECT_ENVIRONMENT`  | `/opt/venv`           |
| `VIRTUAL_ENV`             | `/opt/venv`           |
| `UV_LINK_MODE`            | `copy`                |
| `PYTHONDONTWRITEBYTECODE` | `1`                   |
| PATH                      | `/opt/venv/bin` first |

Development synchronization:

```bash
uv sync --locked --group dev
```

Runtime synchronization:

```bash
uv sync --locked --no-dev
```

Use the approved non-packaged project and single `dev` group. Preserve
`pyproject.toml`, `uv.lock` and `.python-version` as dependency inputs.
Verify the exact behavior of the proposed uv settings against the pinned
version. BuildKit artifact caches remain outside the resulting images;
copy mode makes installed files independent of the cache.

Normal commands invoke installed binaries directly, without startup sync,
package downloads or automatic migrations. `uvx` must not replace locked
project tooling. Dependency changes require review, lockfile verification,
image rebuilding, profile verification and application container recreation.
No persistent virtual environment volume is permitted.

### Identity, filesystem and security

| Property                  | Contract             |
| ------------------------- | -------------------- |
| User and group            | `inusai`             |
| Default UID/GID           | `1000` / `1000`      |
| Build arguments           | `APP_UID`, `APP_GID` |
| Home                      | `/home/inusai`       |
| Administrative privileges | None                 |

| Path             | Access and responsibility                  |
| ---------------- | ------------------------------------------ |
| `/app`           | Host-managed read-write development source |
| `/opt/venv`      | Root-owned; application read/execute only  |
| `/usr/local/bin` | System-managed Python and uv executables   |
| `/home/inusai`   | Application-owned writable user state      |
| `/tmp`           | Standard writable temporary directory      |

Persist source on the host and database/Redis data in named volumes. Keep
installed dependencies in image layers, user home and temporary state in
the container filesystem, and artifact caches under BuildKit management.
Do not add speculative application storage directories or volumes. Logs go
to standard output and standard error.

Require non-root application execution and `no-new-privileges`. Prohibit
privileged containers, Docker socket mounts, unjustified additional Linux
capabilities, recursive host source ownership changes and globally writable
permission workarounds. Defer read-only root filesystems and custom seccomp
or AppArmor profiles. Preserve official PostgreSQL and Redis startup and
user-management mechanisms, subject to verification.

Use consistent Debian Trixie runtime image families; the binary-only uv
source is exempt. Prefer native platform selection; verify AMD64 and ARM64
artifacts and record actual primary-platform execution. Use minimal justified
OS dependencies, copy uv and uvx from the pinned official image, and avoid
proactive bytecode compilation. Reject invalid, zero or conflicting build
identities. Build-time root use is limited to necessary preparation; both
final targets declare non-root execution. Verify cold and warm BuildKit
caches, including ownership and independence of installed files.

## 3. Compose, configuration and infrastructure

### Compose organization

| Property             | Contract                                         |
| -------------------- | ------------------------------------------------ |
| File                 | `compose.dev.yml`                                |
| Default project name | `inusai-api-dev`                                 |
| Shared extension     | `x-app-common`                                   |
| Shared local image   | `inusai-api-dev:development` by default          |
| Runtime verification | Distinct `runtime` tag; outside Compose services |
| Application profile  | `app` (temporary during F0.4)                    |
| Default services     | `db`, `redis`                                    |
| One-off verification | `api`, `worker`                                  |
| Build context        | Repository root                                  |
| Dockerfile           | `docker/django/Dockerfile`                       |
| Build target         | `development`                                    |
| Build arguments      | `APP_UID`, `APP_GID`, default 1000 each          |
| Source mount         | Repository root to `/app`, read-write            |
| Volumes              | `postgres_data`, `redis_data`                    |

Derive the shared local image name from the effective project name. Use
explicit local builds and prevent external pulls of the application image.
Verify that the documented workflow builds once for both services; shared
image references alone do not prove this. Avoid deeply nested anchors and
inspect effective YAML merging. Changing project names changes resource
namespaces, including persistent volumes.

Keep the writable source bind in long syntax with
`bind.create_host_path: false`. Under
[C10-B](../development/f0.4-i1-prerequisites.md#c10-b--host-side-bind-source-validation),
the supported local application workflow also resolves the effective
`/app` source and rejects unresolved, missing or non-directory paths
on the host before container creation. Direct Docker calls bypass this
check; validation does not eliminate a check-to-use race.

The `app` profile prevents default application startup but is not an access
control boundary. Explicit targeting may activate profiled services. Use
explicit one-off commands; do not treat an inherited Python default command
as application readiness. Remove the temporary restriction in F0.5 when
normal Django and RQ startup is implemented, subject to milestone review.
No custom entrypoint, automatic dependency sync or migrations on startup.

### Configuration and secrets

| Variable                 | Consumer    | Policy                             |
| ------------------------ | ----------- | ---------------------------------- |
| `DJANGO_SETTINGS_MODULE` | API, worker | Explicit development setting       |
| `DJANGO_SECRET_KEY`      | API, worker | Required, no secret fallback       |
| `DJANGO_ALLOWED_HOSTS`   | API, worker | Safe development default permitted |
| `DJANGO_LOG_LEVEL`       | API, worker | Default `INFO`                     |
| `DATABASE_URL`           | API, worker | Required complete URL              |
| `REDIS_URL`              | API, worker | Required complete URL              |
| `POSTGRES_DB`            | PostgreSQL  | Required; template name `inusai`   |
| `POSTGRES_USER`          | PostgreSQL  | Required; template role `inusai`   |
| `POSTGRES_PASSWORD`      | PostgreSQL  | Required, no password fallback     |
| `APP_UID`                | Build       | Default `1000`                     |
| `APP_GID`                | Build       | Default `1000`                     |
| `API_HOST_PORT`          | Compose     | Default `8000`                     |

Use explicit `--env-file` selection in documented workflows. Host shell
variables can override file interpolation values. Compose may interpolate
inactive profile configuration; verify required-variable behavior. Reject
missing or empty critical values and unchanged secret placeholders through
the appropriate validation workflow. Compose checks presence, not full
application semantics. Django reads process environment only from F0.5;
DEBUG remains controlled by settings module.

Use complete database URLs with service hostname `db`, port 5432 and
percent-encoded reserved credential characters. Parse and compare decoded
credentials and database names with initialization values; verify actual
TCP authentication. Use `redis://redis:6379/0` for development and
`redis://redis:6379/1` for testing.

Exclude local environment files from Git and Docker build context; retain
the approved template in source control. Do not copy secrets into images,
pass them as ordinary build arguments or disclose them in diagnostics.
Resolved Compose output may contain secrets. Document local secret
creation and replacement of placeholders. Inject only required variables;
build-only and Compose-only variables need no runtime injection.

The repository bind mount can expose `/app/.env` to application containers.
Explicit environment injection is not filesystem secret isolation. This is
a documented trusted-development limitation, not a production policy.

Configuration changes require recreation of affected containers; build
identity changes require rebuilding as well. PostgreSQL initialization
variables do not update credentials in an existing database cluster.
Use explicit database administration for such changes; never silently
reset persistent volumes to reconcile configuration.

### Networking

| Property                | Contract                        |
| ----------------------- | ------------------------------- |
| Network                 | Project-scoped default bridge   |
| API container interface | `0.0.0.0:8000`                  |
| API host publication    | `127.0.0.1:8000` by default     |
| API host port override  | `API_HOST_PORT`                 |
| PostgreSQL              | `db:5432`, no published port    |
| Redis                   | `redis:6379`, no published port |
| Worker                  | No published port               |
| Outbound connectivity   | Standard bridge behavior        |

No fixed IP addresses, external shared networks, host networking or
redundant exposure declarations. Independent projects use different
project names and, when needed, different API host ports. No host port
publication is not a guarantee of inaccessibility to Docker hosts or
administrators. Verify loopback enforcement on the installed Engine and
primary platform. Physical mobile device access, TLS, proxies and CORS
remain deferred. Actual HTTP connectivity is an F0.5 requirement.

### PostgreSQL

| Property           | Contract                                          |
| ------------------ | ------------------------------------------------- |
| Conditional image  | `postgres:18.7-trixie` plus verified index digest |
| Volume             | `postgres_data`                                   |
| Mount destination  | `/var/lib/postgresql`                             |
| Expected PGDATA    | `/var/lib/postgresql/18/docker`                   |
| Database and role  | `inusai` (template names)                         |
| Encoding           | UTF-8                                             |
| Time zone          | UTC                                               |
| Locale             | Official baseline, verified and documented        |
| TCP authentication | Password-based; intended SCRAM-SHA-256            |

Preserve official initialization, entrypoint and storage layout. Verify
actual PGDATA, locale, collation provider and authentication rules. The
role created through POSTGRES_USER is elevated; it is not a least-privilege
production application role. Do not use trust authentication for application
TCP connections. Keep official server defaults, including durability and
autovacuum; tune only with evidence. No custom initialization scripts or
extensions without justification. Migrations remain explicit from F0.5.

### Redis

| Property                       | Contract                                         |
| ------------------------------ | ------------------------------------------------ |
| Conditional image              | `redis:8.10.3-trixie` plus verified index digest |
| Volume                         | `redis_data`                                     |
| Mount destination              | `/data`                                          |
| `appendonly`                   | `yes`                                            |
| `appendfsync`                  | `everysec`                                       |
| RDB schedule and AOF rewriting | Verified official defaults                       |
| `maxmemory-policy`             | `noeviction`                                     |
| Memory limit                   | No explicit initial project-specific limit       |
| Logical databases              | 0 development; 1 testing                         |
| Authentication                 | Not required for isolated local development      |

Use minimal explicit startup options and preserve official entrypoint.
Verify bind and protected-mode behavior; do not weaken protection as an
ad hoc connectivity workaround. Redis is accessible to containers sharing
its network. Logical databases share memory, persistence and server
lifecycle; they are not security boundaries. Guard test cleanup against
wrong database selection; no FLUSHALL in normal test cleanup. Use scoped
temporary keys for infrastructure verification. Noeviction does not prevent
memory exhaustion. AOF everysec is not a zero-loss guarantee; RDB on the
same volume is not an independent backup.

### Health and lifecycle

| Property                | API       | Worker    | PostgreSQL        | Redis             |
| ----------------------- | --------- | --------- | ----------------- | ----------------- |
| Default F0.4 activation | No        | No        | Yes               | Yes               |
| Health check            | Deferred  | Deferred  | `pg_isready` TCP  | `PING` / `PONG`   |
| Interval                | --        | --        | 5s                | 5s                |
| Timeout                 | --        | --        | 3s                | 3s                |
| Retries                 | --        | --        | 5                 | 5                 |
| Start period            | --        | --        | 30s               | 10s               |
| Healthy dependencies    | DB, Redis | DB, Redis | None              | None              |
| Restart policy          | `no`      | `no`      | `no`              | `no`              |
| Lightweight init        | Yes       | Yes       | Official behavior | Official behavior |
| Stop grace period       | 15s       | 60s       | 60s               | 30s               |

Use native Compose readiness waiting with an initial 120-second timeout.
Health timing is an accepted initial baseline, not a measured guarantee.
PostgreSQL probe targets local TCP port 5432 using configured role and
database; it does not prove authenticated SQL access. Redis probe must
actually require PONG, not merely assume process exit status proves health.
Probes must be non-destructive and must not expose credentials.

Use native `service_healthy` dependencies for both application services;
no dependency between API and worker. Dependency-independent one-off
checks must be possible without starting infrastructure. Startup health
conditions do not continuously supervise running dependencies. An unhealthy
status alone does not trigger a Docker restart policy. Diagnose failures
and recover explicitly; do not introduce indefinite retries or replay
non-idempotent operations. Application retry and job recovery semantics
remain deferred.

Preserve direct execution and official infrastructure stop signals. Use
Docker init for application services; verify actual Django and RQ signal
handling in F0.5. Stop dependent application services before infrastructure
in normal full-stack shutdown. Worker grace time is not a guarantee that
all jobs finish. Django health endpoints belong to F0.7; meaningful worker
health monitoring follows actual worker implementation.

### Persistent data and administration

Use native tools (`psql`, `pg_isready`, `pg_dump`, `pg_restore`, `redis-cli`)
through existing containers. No permanent graphical administration service.
Document manual PostgreSQL export and restore, Redis persistence-file
considerations and data protection before destructive operations. Live
volume copying is not automatically a consistent backup.

| Operation           | Containers                 | Images   | Named volumes           |
| ------------------- | -------------------------- | -------- | ----------------------- |
| Stop or restart     | Retained                   | Retained | Retained                |
| Recreate            | Replaced                   | Reused   | Retained                |
| Rebuild             | Unchanged until recreation | Rebuilt  | Retained                |
| Normal teardown     | Removed                    | Retained | Retained                |
| Explicit data reset | As required                | Retained | Selected volume removed |

Destructive resets require explicit authorization, correct project identity
and clear consequences. PostgreSQL and Redis resets must be independently
selectable. Never automatically delete persistent data to fix failures.

## 4. Development workflow and security

Use native commands, explicit environment file selection, configuration
validation, explicit image builds and bounded infrastructure readiness.
Reuse resources; stop services when appropriate. During F0.4 only db and
redis start by default; api and worker are one-off verification services.
Do not overwrite existing configuration, mutate Git or delete data during
setup. Git, Docker, Compose and BuildKit are required host tools; Python,
uv and IDE tooling are optional. Host execution is not authoritative.

| Change                           | Action                                 |
| -------------------------------- | -------------------------------------- |
| Source or documentation          | No dependency image rebuild            |
| Dependency manifests or lockfile | Rebuild affected targets               |
| Python version                   | Coordinated version review and rebuild |
| Dockerfile                       | Rebuild affected targets               |
| APP_UID / APP_GID                | Rebuild and recreate                   |
| Runtime environment              | Recreate affected containers           |
| Compose configuration            | Recreate as needed                     |
| Approved infrastructure image    | Retrieve and recreate                  |

Source visibility is not process reload. Django autoreload and RQ reload
behavior belong to F0.5. Execute installed tools directly; no startup
synchronization. Quality-tool configuration remains F0.6.

### Dependency fingerprint

| Property   | Contract                                        |
| ---------- | ----------------------------------------------- |
| Algorithm  | SHA-256                                         |
| Inputs     | `pyproject.toml`, `uv.lock`, `.python-version`  |
| Metadata   | Profile, actual Python and uv versions          |
| Storage    | Protected image filesystem outside `/app`       |
| Comparison | Explicit read-only operation; no network needed |
| Mismatch   | Nonzero exit and actionable rebuild instruction |

Use deterministic ordering and unambiguous file boundaries. Matching
fingerprints do not prove installed package integrity or current base
images. Retain independent lock and profile verification. Small focused
utilities may use the standard library, follow AGENTS.md, report clear
errors, avoid secret disclosure and receive meaningful tests. Exact path
and implementation remain to be determined. No general development CLI,
custom startup entrypoint or automatic synchronization is authorized.

### Logging and troubleshooting

All four services use stdout/stderr and the Docker `local` driver, with
`max-size` of `10m`, `max-file` of `3` and compression enabled. The nominal
combined rotation budget is 120 MB, not a strict disk-usage guarantee.
Container removal can remove logs; they are not permanent audit records.
No log volumes or centralized logging. Django logging is F0.5.

Diagnose host prerequisites, resolved configuration, images/dependencies,
container health and exits, DNS/authentication, persistent infrastructure,
then application behavior. Never use broad pruning, privileged execution,
weakened authentication or destructive resets as generic repairs. Remove
one-off containers where appropriate; selectively clean project resources
only with proper authorization. Preserve unrelated projects and volumes.

Verify Windows-hosted Linux containers on the primary platform. Design
for native Linux and macOS portability; distinguish verified platform
execution from artifact availability and intended support. Document shell,
path, line-ending and permission differences as needed.

Use a concise README and dedicated `docker-development.md` guide; retain
`dependency-management.md` as authority for dependency management. Verify
actual documentation paths before editing. Cover setup, builds, startup,
shutdown, fingerprints, logs, diagnostics, administration and data safety.

### Security contract

Verify official Python, uv, PostgreSQL and Redis images and independently
scan development and runtime targets. Pin exact tags and verified index
digests; record resolved platform digests. Inspect available publisher
provenance where practical. Digests identify content, not authenticity.
Trivy is the initial candidate; verify version, execution method, advisory
database availability and coverage. Do not add a permanent service or
application dependency. Binary-only uv scanning may have limited coverage;
review publisher advisories independently.

The [C5-B sequencing amendment](../development/f0.4-i1-prerequisites.md#c5-b--scanner-readiness-sequencing)
permits controlled local I2–I4 after I1 closure and human review. Use
synthetic data only, with no production deployment, real user data or
public exposure. Continue incremental security checks and native locked
audits. Record unavailable scanner checks as deferred; known unapproved
findings remain blocking. I5 must independently authenticate Cosign,
verify and run standalone Trivy, and establish database readiness before
scanning all four approved upstream images and both application targets.
Complete mandatory security verification before I6 acceptance.

| Image finding    | Acceptance policy                               |
| ---------------- | ----------------------------------------------- |
| Critical or high | Blocking unless resolved or explicitly approved |
| Medium           | Document review and remediation assessment      |
| Low              | Record; normally non-blocking                   |
| Unknown          | Assess before classification                    |
| Scanner failure  | Mandatory verification incomplete               |

Native uv audits remain mandatory for both locked profiles under the
existing F0.3 policy. Do not weaken that policy with image severity filters.
Retain the C3-B uv advisory verification and independently review uv
publisher advisories during later security verification.
No individual exception is approved. Exceptions require identifier,
component/version, image/profile, severity, applicability, fix availability,
justification, mitigation, expiration, review trigger and human approval.
Automated expiry enforcement belongs to F0.8.

Restrict the root build context: retain required manifests and build files;
exclude local secrets, Git metadata, host venvs, caches, coverage artifacts,
logs, diagnostic reports, dumps, backups and unnecessary IDE state. Verify
actual patterns and required inputs. Preserve the committed env template.
Verify Git, context, image layers/metadata, service-specific environment,
logs and reports using synthetic secrets where practical. The repository
bind mount can expose `.env`; do not claim filesystem secret isolation.

Verify nonzero application UID, configured GID, protected `/opt/venv`,
no privileged containers, no Docker socket mounts, no unjustified added
capabilities, application no-new-privileges and no host networking. Verify
official infrastructure entrypoint privilege transitions separately. Custom
sandbox profiles and read-only root filesystem remain deferred.

## 5. Verification and acceptance

Use temporary distinct Compose projects for state-affecting checks; isolate
source/configuration copies when needed. Project names alone do not isolate
host paths or ports. Do not overwrite developer `.env`, change the normal
lockfile or remove existing volumes. Cleanup must be authorized and scoped.

| Layer | Scope                                                 |
| ----- | ----------------------------------------------------- |
| V1    | Static configuration and architecture compliance      |
| V2    | Supply-chain identity and security                    |
| V3    | Builds, both profiles, lockfile and caches            |
| V4    | Execution, permissions, tools and fingerprints        |
| V5    | Infrastructure health, authentication and persistence |
| V6    | Lifecycle, shutdown, recreation and recovery          |
| V7    | Documented workflows and diagnostics                  |
| V8    | Evidence and final acceptance                         |

Record stable verification ID, requirement, environment, operation,
expected and actual results, status and limitations. Redact secrets; do not
commit raw logs or scanner reports by default. Failed, blocked or unexecuted
mandatory checks block acceptance unless explicitly approved as exceptions.
Deferred out-of-scope work is non-blocking. Optional ARM64 runtime execution
may remain unexecuted with artifact verification and clear limitations.

### Additional checklist

- [ ] Follow documented setup and daily workflow on primary platform.
- [ ] Verify explicit rebuild/recreate policy and direct tool execution.
- [ ] Verify fingerprint match, mismatch, missing inputs and recovery.
- [ ] Verify effective log driver, rotation and diagnostic access.
- [ ] Verify scanner version, database availability and six-image coverage.
- [ ] Review all image findings and independent locked uv audits.
- [ ] Review uv executable advisory evidence independently during I5.
- [ ] Verify build exclusions and synthetic secret leakage safeguards.
- [ ] Verify effective privilege controls and isolated resource ownership.
- [ ] Exercise positive and negative checks listed in this contract.
- [ ] Record reproducible redacted evidence and all remaining limitations.
- [ ] Obtain human acceptance before F0.5.

### Image, dependency and filesystem checks

The items below are acceptance checks, not an acceptance report. See the
prerequisite evidence for completed I1 work and the C5-B deferral.

### Images and tooling

- [ ] Verify official repositories, exact tags and index digests.
- [ ] Verify AMD64 and ARM64 artifact availability; record resolved digests.
- [ ] Verify actual Python, uv, PostgreSQL and Redis versions and distributions.
- [ ] Verify Docker Engine, Compose and BuildKit compatibility.
- [ ] Review image security and available provenance evidence.

### Dependency profiles

- [ ] Build development and runtime targets independently.
- [ ] Verify lockfile consistency and unchanged lockfile content.
- [ ] Verify exact installed Linux package sets using applicable markers.
- [ ] Verify dependency metadata, runtime imports and psycopg binary backend.
- [ ] Verify development tools are present in development and dev-only
      packages are absent from runtime.
- [ ] Execute native uv locked audits for both profiles under F0.3 policy.
- [ ] Retain the C3-B GHSA-vjvj-3m3f-fgmm evidence and review current uv
      advisories independently of native package audits.
- [ ] Verify normal execution without package registry access.

Audit commands retained from F0.3:

```bash
uv audit --locked --output-format json
uv audit --locked --no-dev --output-format json
```

Do not treat an unavailable audit or zero findings as proof of security.
Previously verified Windows package counts are not assumed for Linux.

### Build caching

- [ ] Verify genuinely cold-cache builds and warm-cache artifact reuse.
- [ ] Verify dependency layer invalidation after dependency input changes.
- [ ] Verify source-only changes do not require dependency rebuilding.
- [ ] Verify installed environments function without the build cache.

### Users, permissions and filesystem

- [ ] Verify effective non-root UID/GID and configurable ID behavior.
- [ ] Verify application execution and imports with protected dependencies.
- [ ] Verify application writes to `/opt/venv` are denied.
- [ ] Verify writable home and temporary directories.
- [ ] Verify bind-mount read, write, deletion and host accessibility.
- [ ] Verify host-side bind validation accepts existing directories and
      rejects unresolved, missing and non-directory sources before container
      creation. Retain the native Windows missing-path failure as evidence,
      not as a passing native test.
- [ ] Verify no unintended host ownership changes.
- [ ] Verify application privilege restrictions and build cache permissions.
- [ ] Verify persistence boundaries across container replacement.

### Remaining infrastructure acceptance

Networking, health, raw psycopg and Redis connectivity, persistence and
lifecycle requirements are recorded in [D6–D10](decisions-07.md) and
[D11–D12](decisions-08.md). Verify primary-platform
behavior; distinguish artifact availability from executed platform support.
Use harmless temporary verification artifacts and clean them up afterward.

### Compose, infrastructure and lifecycle checks

All checks remain pending execution and supplement the preceding checks.

### Compose and configuration

- [ ] Validate resolved default and application-profile configurations.
- [ ] Verify exactly four services, shared image, target and build arguments.
- [ ] Verify effective project names, YAML merging and one-build workflow.
- [ ] Verify application no-pull policy and approved upstream digests.
- [ ] Verify source mount, disabled path auto-creation and named volumes.
- [ ] Verify explicit environment file selection and shell precedence.
- [ ] Verify missing, empty and placeholder critical-value handling.
- [ ] Verify service-specific injection and absence of unnecessary variables.
- [ ] Verify Git/build exclusions, no image secrets and diagnostic redaction.
- [ ] Verify URL parsing, credential encoding and initialization consistency.

### Networking and infrastructure

- [ ] Verify bridge network, DNS and application network membership.
- [ ] Verify loopback-only API mapping and no other published host ports.
- [ ] Verify independent project networks and service recreation behavior.
- [ ] Verify standard outbound policy without runtime dependency downloads.
- [ ] Verify PostgreSQL version, PGDATA, volume, encoding, locale and UTC.
- [ ] Verify role privileges and correct/incorrect TCP password behavior.
- [ ] Verify SQL read/write through installed psycopg binary backend.
- [ ] Verify Redis version, data directory, AOF, RDB and memory settings.
- [ ] Verify Redis official protection behavior and Python client connectivity.
- [ ] Verify logical DB separation and guarded test cleanup behavior.
- [ ] Verify both services preserve temporary data across restart/recreation.
- [ ] Verify official entrypoint and user behavior; no unintended resets.

### Health and lifecycle

- [ ] Verify cold initialization and startup with existing volumes.
- [ ] Verify native probes, timing and bounded readiness waiting.
- [ ] Verify default startup excludes API and worker.
- [ ] Verify explicit one-off checks with and without infrastructure.
- [ ] Verify unavailable dependencies and visible readiness failures.
- [ ] Verify no automatic restart loops and successful explicit recovery.
- [ ] Verify configured init, restart and stop policies.
- [ ] Verify graceful infrastructure shutdown and normal teardown persistence.
- [ ] Verify safe cleanup of temporary records, keys and resources.

Use disposable resources for disruptive tests. Do not intentionally corrupt
existing developer data. Actual HTTP readiness, RQ job execution, full-stack
shutdown and application signal behavior require F0.5 verification; health
endpoint contracts require F0.7. Graceful restart tests do not establish
crash durability or disaster recovery guarantees.

## 6. Cross-decision consistency

The accepted conversational decisions and both prior checkpoints are
consistent with the relevant inspected foundation contract and AGENTS.md
requirements. No accepted choice requires reopening on current evidence.

- Build-only synchronization, protected dependencies and fingerprints agree.
- Digest pinning and explicit security updates agree; no silent substitutions.
- Native uv audits retain their stricter existing policy independently of
  image scanning severity thresholds.
- Bind mounts can expose local secrets despite build-context exclusions.
- Temporary project names isolate ordinary Compose resources, not host paths.
- Infrastructure health is distinct from authenticated functional readiness.
- Small verification utilities follow existing conventions without advancing
  the complete F0.6 quality configuration.
- Host dependency management and direct container execution must be clearly
  distinguished in the final documentation.
- Redis logical databases are not security boundaries; noeviction does not
  prevent memory exhaustion. PostgreSQL development role is elevated.
- Persistence and graceful restart checks do not prove disaster recovery.

## 7. Scope and implementation status

F0.4 establishes infrastructure only. F0.5 implements Django settings,
identity, migrations and RQ execution; F0.6 establishes quality tooling
and test isolation; F0.7 implements common HTTP and health endpoints;
F0.8 establishes CI and automated exception expiry; F0.9 integrates the
foundation. Production deployment, TLS, restricted production roles,
automated backups and advanced observability remain deferred.

I1 evidence records image identity and the accepted C3-B uv amendment.
Linux runtime verification and final security verification remain
pending; C5-B places scanner readiness and comprehensive scans in I5.
No individual exception, further dependency change or Git mutation is
authorized by this contract. The fingerprint resolves the earlier stale
manifest question; no automatic synchronization is permitted.
