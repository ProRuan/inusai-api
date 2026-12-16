# Docker development

## Prerequisites and environment

Use Git, Docker with a Linux Engine, Compose v2 with `--wait` support, and
BuildKit. Start from the repository root. The supported application workflow
uses PowerShell (Windows PowerShell on the primary platform). POSIX shells
can use equivalent native commands for infrastructure-only operations; for
application one-offs use PowerShell where available, not an unguarded
translation to `docker compose run`. Host Python and uv are optional.

Create a new local file only if absent. This copy fails rather than overwriting
an existing file, even if it is created between the test and copy:

```powershell
if (-not (Test-Path -LiteralPath .env)) {
    [IO.File]::Copy((Join-Path $PWD '.env.example'),
                   (Join-Path $PWD '.env'), $false)
}
$envFile = '.env'
$project = 'inusai-api-dev'
$root = (Get-Location).Path
$composeArgs = @(
    '--env-file', [IO.Path]::Combine($root, $envFile),
    '-f', (Join-Path $root 'compose.dev.yml'), '-p', $project
)
function c { docker compose @composeArgs @args }
```

Paste this application one-off function into the same PowerShell session.
It needs no script execution policy change or host Python.

```powershell
function a {
    param(
        [ValidateSet('api', 'worker')][string]$Service,
        [string[]]$Command,
        [switch]$Preflight,
        [switch]$WithDependencies
    )
    if (-not $Service -or $args.Count -or
        ($Preflight -and ($Command -or $WithDependencies)) -or
        (-not $Preflight -and -not $Command)) {
        throw 'Specify an app service and either preflight or a direct command.'
    }

    $previousEncoding = $OutputEncoding
    $previousConsoleEncoding = [Console]::OutputEncoding
    try {
        $OutputEncoding = [Text.UTF8Encoding]::new($false)
        [Console]::OutputEncoding = $OutputEncoding
        $json = c --profile app config --format json 2>$null
        if ($LASTEXITCODE -ne 0) { throw 'Compose configuration failed.' }
        try {
            $model = ConvertFrom-Json -InputObject ($json -join "`n") -ErrorAction Stop
        } catch {
            throw 'Cannot read the resolved Compose model.'
        }

        $mounts = @($model.services.$Service.volumes |
            Where-Object { $_.target -ceq '/app' })
        if ($mounts.Count -ne 1 -or $mounts[0].type -cne 'bind' -or
            $mounts[0].source -isnot [string]) {
            throw 'Expected one resolved absolute bind source for /app.'
        }
        $source = $mounts[0].source
        $absolutePath = if ([IO.Path]::DirectorySeparatorChar -eq '\') {
            '^(?:[A-Za-z]:[\\/]|\\\\[^\\]+\\[^\\]+)'
        } else { '^/' }
        if ($source -notmatch $absolutePath) {
            throw 'Expected one resolved absolute bind source for /app.'
        }
        if (-not (Test-Path -LiteralPath $source -PathType Container -ErrorAction SilentlyContinue)) {
            throw 'The /app bind source must be an existing host directory.'
        }

        $runArgs = @('run', '-T', '--rm')
        if (-not $WithDependencies) { $runArgs += '--no-deps' }
        if ($Preflight) {
            $json | docker compose @composeArgs @runArgs -- $Service python scripts/check_compose_environment.py
        } else {
            docker compose @composeArgs @runArgs -- $Service @Command
        }
        if ($LASTEXITCODE -ne 0) { throw 'Application one-off failed.' }
    } finally {
        [Console]::OutputEncoding = $previousConsoleEncoding
        $OutputEncoding = $previousEncoding
    }
}
```

Choose a different project and env file for isolated work, and an unused
`API_HOST_PORT` when publishing the API port. Keep populated env files private
and ignored. Generate two independent cryptographically random values, for
example by calling the following separately in each assignment to a private
editor or local setup script (do not print the resulting variables):

```powershell
function New-LocalSecret {
    $bytes = New-Object byte[] 32
    $rng = [Security.Cryptography.RandomNumberGenerator]::Create()
    try { $rng.GetBytes($bytes) } finally { $rng.Dispose() }
    [Convert]::ToBase64String($bytes)
}
$djangoSecret = New-LocalSecret
$postgresSecret = New-LocalSecret
```

Single-quote literal dotenv values to avoid Compose interpolation, including
dollar signs. Escape a literal single quote as required by dotenv syntax.
Store the original PostgreSQL credentials in `POSTGRES_*` values; percent-encode
the username, password and database **separately** for `DATABASE_URL`
(PowerShell: `[Uri]::EscapeDataString`). Use
`postgresql://USER:PASSWORD@db:5432/DATABASE` and `redis://redis:6379/0`.
Tests use Redis DB 1; logical databases are not security
boundaries. Remove unintended shell overrides: Compose uses shell values before
the selected env file. The file supplies interpolation, not blanket container
injection. Compose maps selected variables to the app and DB only; Redis
receives none from the file. The source bind can expose ignored local files to
local one-offs. Never print resolved config or inspect unfiltered container
environments.

## Build, preflight and start

Pull only the pinned infrastructure images and build the shared app image
once. The worker reuses the API image. These commands do not start Django or
RQ; normal app startup belongs to F0.5.

```powershell
c --profile app config --quiet 2>$null
if ($LASTEXITCODE -ne 0) { throw 'Compose configuration failed.' }
c pull db redis
if ($LASTEXITCODE -ne 0) { throw 'Pinned infrastructure pull failed.' }
c --profile app build api
if ($LASTEXITCODE -ne 0) { throw 'Development image build failed.' }

a -Service api -Preflight

c up --wait --wait-timeout 120 db redis
if ($LASTEXITCODE -ne 0) { throw 'Infrastructure did not become ready.' }
c ps
if ($LASTEXITCODE -ne 0) { throw 'Infrastructure status check failed.' }
c logs --tail 30 db redis
```

The explicit preflight checks required strings, independent secrets,
matching API and worker settings module, secret and backend URLs, decoded
PostgreSQL initialization values and the development Redis endpoint. It
never echoes values. Compose presence checks alone are not semantic checks.
PostgreSQL
initialization variables only apply to an empty data directory; passing
preflight does not verify existing credentials or authenticate to the DB.
Health probes indicate readiness, not successful app authentication. Compose
does not continuously supervise dependencies, and unhealthy status does not
automatically restart these services. Diagnose and recover explicitly.

```powershell
a -Service api -Command @('python', '--version')
a -Service api -Command @(
    'python', 'scripts/check_dependency_fingerprint.py'
)
a -Service worker -WithDependencies -Command @('python', '--version')
```

The last command honors healthy dependencies; start infrastructure with the
bounded `up` command first. Run installed tools directly, without startup sync
or migrations. The fingerprint compares raw bytes from `/app` with protected
image metadata. Preserve line endings (CRLF and LF differ); a mismatch requires
an explicit rebuild. The check neither verifies package integrity nor checks
the installed profile, Python or uv version; check those independently.

## Changes and lifecycle

| Change                        | Action                                |
| ----------------------------- | ------------------------------------- |
| Source or documentation       | No dependency image rebuild           |
| Dependency inputs             | Rebuild affected targets              |
| Python version                | Coordinate version review and rebuild |
| Dockerfile                    | Rebuild affected targets              |
| `APP_UID` / `APP_GID`         | Rebuild and recreate                  |
| Runtime environment           | Recreate affected containers          |
| Compose configuration         | Recreate affected containers          |
| Approved infrastructure image | Pull and recreate                     |

The writable `/app` bind provides source visibility, not process reload.
The image uses a non-root identity (1000:1000 by default), with dependencies
outside the bind in `/opt/venv`. On Linux the bind follows host numeric
ownership and mode bits; choose nonconflicting build IDs if needed. On
Windows, Docker Desktop mediates sharing through the host filesystem and
Windows ACLs; changing container UID/GID does not override them.
Use the host runner for all app one-offs, including preflight. It privately
resolves the selected service's `/app` bind via Compose, then rejects missing,
unresolved or non-directory sources before invoking `run`. It anchors the
single [Compose file](../../compose.dev.yml) and relative env file paths to
the repository selected during setup, not the later invocation directory.
Additional files,
project-directory overrides and one-off volume overrides are not supported.
Native Docker commands bypass the host check and may create a missing source
despite `create_host_path: false` on tested Docker Desktop. A path can also
change between validation and container creation; the check is not atomic.
See [I4 and I4-R1 evidence](f0.4-i4-verification.md).

```powershell
c stop db redis
if ($LASTEXITCODE -ne 0) { throw 'Infrastructure stop failed.' }
c restart db redis
if ($LASTEXITCODE -ne 0) { throw 'Infrastructure restart failed.' }
c up --wait --wait-timeout 120 --force-recreate db redis
if ($LASTEXITCODE -ne 0) { throw 'Recreated infrastructure did not become ready.' }
c down
```

Stop and restart keep containers; restart does not apply new configuration.
Recreation replaces containers without discarding named volumes. Rebuild
replaces an image tag, not existing containers; new one-offs use the updated
image. Normal `down` removes containers and the project network but keeps
images and named volumes. All services log to stdout/stderr with the `local`
driver (10 MB per file, three files, compression); the nominal combined
budget is 120 MB, not a hard disk limit. Container removal can remove its
logs. There are no log volumes or centralized logging.

## Native administration and backups

Use the existing containers. The PostgreSQL initialization user is a local
superuser. Redis is unauthenticated on the isolated network. Neither service
publishes ports; attach only trusted local containers.

```powershell
c exec db pg_isready -h 127.0.0.1 -p 5432
c exec db sh
```

Inside that Linux shell, use the container's existing environment:

```sh
psql -U "$POSTGRES_USER" -d "$POSTGRES_DB"
# Leave psql with \q, then exit the shell when finished.
```

Back in PowerShell:

```powershell
c exec redis redis-cli -n 0 PING
c exec redis redis-cli -n 1 PING
```

For a manual logical PostgreSQL export, use an unused container path and
destination, then copy the custom-format archive with Compose `cp`. This is
binary-safe even in Windows PowerShell, unlike redirecting native stdout.
Store dumps and backups under `private/`, off the DB volume. Test restoration
before relying on a dump. Git also ignores `*.dump` and `*.bak` at any depth,
but not arbitrary SQL or compressed exports outside private storage. Ignore
rules do not protect tracked files, prevent forced adds or restrict access
through the writable source bind.

Open a DB shell with `c exec db sh`, then run:

```sh
(set -C; pg_dump -U "$POSTGRES_USER" -d "$POSTGRES_DB" -Fc > /tmp/inusai-export.dump)
```

If the export succeeds, exit the shell and copy the archive in PowerShell:

```powershell
New-Item -ItemType Directory -Force private | Out-Null
if (Test-Path -LiteralPath ./private/inusai-export.dump) { throw 'Choose a new dump path.' }
c cp db:/tmp/inusai-export.dump ./private/inusai-export.dump
```

Restore only into a new empty database in an explicitly selected isolated
project. First verify its identity and authorization; a restore writes data.
Choose unused temporary paths and database names; remove temporary copies
after validating the archive. For example, with `c` bound to the restore
project:

```powershell
c cp ./private/inusai-export.dump db:/tmp/inusai-restore.dump
if ($LASTEXITCODE -ne 0) { throw 'Copy failed.' }
c exec db sh
```

```sh
createdb -U "$POSTGRES_USER" inusai_restore &&
    pg_restore --exit-on-error --single-transaction -U "$POSTGRES_USER" \
        -d inusai_restore /tmp/inusai-restore.dump
```

Redis uses multipart AOF with every-second fsync. For a manual persistence-file
copy, stop Redis gracefully and copy the complete Redis data directory,
including the AOF manifest and every referenced file, before restarting.
A live copy may race with writes or AOF rewrites. Preserve ownership and
permissions and test recovery in isolation. Neither named volumes nor these
local procedures alone provide disaster recovery or crash-durability guarantees.

### Destructive reset (not routine cleanup)

Only after explicit human authorization and a verified backup, select the
exact project and confirm the volume name and its Compose project/volume
labels with `docker volume inspect`. Normal `down` first detaches both volumes.
Choose **one** exact named volume (examples for `inusai-api-dev` below), then
start again with bounded readiness. Removing PostgreSQL discards that cluster;
removing Redis discards all its logical databases. Never use `down -v` or prune
for a single-service reset.

```powershell
c down
# PostgreSQL only:
docker volume rm inusai-api-dev_postgres_data
# OR Redis only:
docker volume rm inusai-api-dev_redis_data
```
