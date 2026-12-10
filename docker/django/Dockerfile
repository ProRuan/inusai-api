FROM ghcr.io/astral-sh/uv:0.13.11@sha256:1ea230654c80de5037be1cee4885211349a1cbae3606d4d69c9bd975783759e1 AS uv-source

FROM docker.io/library/python:3.14.10-slim-trixie@sha256:f57c4c23b985d95deea5bc5249e2f9c8a512b4cc9d5d3fd31900cbd2f5f0a604 AS base

COPY --from=uv-source /uv /uvx /usr/local/bin/

ENV UV_PYTHON_DOWNLOADS=never \
    UV_PYTHON_PREFERENCE=only-system \
    UV_PROJECT_ENVIRONMENT=/opt/venv \
    UV_CACHE_DIR=/var/cache/uv \
    VIRTUAL_ENV=/opt/venv \
    UV_LINK_MODE=copy \
    PYTHONDONTWRITEBYTECODE=1 \
    PATH="/opt/venv/bin:${PATH}"

ARG APP_UID=1000
ARG APP_GID=1000
RUN set -eu; \
    validate_id() { \
        case "$2" in \
            ''|0*|*[!0-9]*) echo "Invalid $1: expected a positive decimal ID" >&2; exit 1 ;; \
        esac; \
        if [ "${#2}" -gt 10 ] || [ "$2" -gt 4294967294 ]; then \
            echo "Invalid $1: ID out of range" >&2; exit 1; \
        fi; \
    }; \
    validate_id APP_UID "$APP_UID"; \
    validate_id APP_GID "$APP_GID"; \
    if getent passwd "$APP_UID" >/dev/null || getent group "$APP_GID" >/dev/null; then \
        echo "APP_UID or APP_GID conflicts with an existing identity" >&2; exit 1; \
    fi; \
    groupadd --gid "$APP_GID" inusai; \
    useradd --uid "$APP_UID" --gid inusai --create-home \
        --home-dir /home/inusai --shell /usr/sbin/nologin --no-log-init inusai

WORKDIR /opt/inusai
COPY pyproject.toml uv.lock .python-version README.md ./
RUN set -eu; \
    inputs="$(sha256sum pyproject.toml uv.lock .python-version)"; \
    fingerprint="$(printf '%s\n' "$inputs" | sha256sum)"; \
    printf '%s\n' "${fingerprint%% *}" > dependency-fingerprint; \
    chmod 0444 dependency-fingerprint

FROM base AS development
RUN --mount=type=cache,id=inusai-uv,target=/var/cache/uv,uid=0,gid=0,mode=0700 \
    uv sync --locked --group dev \
    && chmod -R go-w /opt/venv
RUN set -eu; \
    python_version="$(python --version)"; \
    uv_version="$(uv --version)"; \
    printf 'profile=development\npython=%s\nuv=%s\n' \
        "${python_version#Python }" "${uv_version#uv }" > dependency-profile; \
    chmod 0444 dependency-profile
WORKDIR /app
ENV HOME=/home/inusai UV_CACHE_DIR=/home/inusai/.cache/uv
USER inusai:inusai

FROM base AS runtime
RUN --mount=type=cache,id=inusai-uv,target=/var/cache/uv,uid=0,gid=0,mode=0700 \
    uv sync --locked --no-dev \
    && chmod -R go-w /opt/venv
RUN set -eu; \
    python_version="$(python --version)"; \
    uv_version="$(uv --version)"; \
    printf 'profile=runtime\npython=%s\nuv=%s\n' \
        "${python_version#Python }" "${uv_version#uv }" > dependency-profile; \
    chmod 0444 dependency-profile
WORKDIR /app
ENV HOME=/home/inusai UV_CACHE_DIR=/home/inusai/.cache/uv
USER inusai:inusai
