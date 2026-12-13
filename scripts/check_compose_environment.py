"""Validate local settings from resolved Compose JSON on stdin."""

import json
import re
import sys
from urllib.parse import SplitResult, unquote, urlsplit

APP_FIELDS = (
    'DJANGO_SETTINGS_MODULE',
    'DJANGO_SECRET_KEY',
    'DATABASE_URL',
    'REDIS_URL',
)
DB_FIELDS = ('POSTGRES_USER', 'POSTGRES_PASSWORD', 'POSTGRES_DB')


class PreflightError(ValueError):
    """A diagnostic safe to print without revealing values."""


def required(environment: dict[str, object], name: str) -> str:
    value = environment.get(name)
    if name in environment and not isinstance(value, str):
        raise PreflightError(f'{name} must be a string.')
    if (
        not value
        or not value.strip()
        or 'REPLACE_WITH_LOCAL_' in value
    ):
        raise PreflightError(
            f'{name} is missing, empty or a placeholder.'
        )
    # Compose config escapes literal dollars for re-interpolation.
    return value.replace('$$', '$')


def split_url(value: str, name: str) -> SplitResult:
    if re.search(r'[\s\x00-\x1f\x7f]|%(?![0-9a-fA-F]{2})', value):
        raise PreflightError(f'{name} has invalid URL encoding.')
    try:
        parts = urlsplit(value)
        _ = parts.port
    except ValueError:
        raise PreflightError(f'{name} is not a valid URL.') from None
    if '?' in value or '#' in value:
        raise PreflightError(
            f'{name} must not include a query or fragment.'
        )
    return parts


def decode_component(value: str) -> str:
    if re.search(r'[^a-zA-Z0-9._~%-]', value):
        raise PreflightError('Percent-encode DATABASE_URL fields.')
    try:
        return unquote(value, errors='strict')
    except UnicodeError:
        raise PreflightError(
            'Invalid UTF-8 in DATABASE_URL.'
        ) from None


def check_database(value: str, expected: tuple[str, ...]) -> None:
    url = split_url(value, 'DATABASE_URL')
    endpoint = (url.scheme, url.hostname, url.port)
    if endpoint != ('postgresql', 'db', 5432):
        raise PreflightError('Expected PostgreSQL on db:5432.')
    userinfo, _, _ = url.netloc.rpartition('@')
    user, _, password = userinfo.partition(':')
    components = (user, password, url.path[1:])
    if tuple(map(decode_component, components)) != expected:
        raise PreflightError('DATABASE_URL and PostgreSQL differ.')


def check_app(values: tuple[str, ...], db: tuple[str, ...]) -> None:
    _, secret, database, redis = values
    if secret == db[1]:
        raise PreflightError(
            'Use independent Django and PostgreSQL secrets.'
        )
    check_database(database, db)
    if redis != 'redis://redis:6379/0':
        raise PreflightError(
            'Expected redis://redis:6379/0 in REDIS_URL.'
        )


def mapping(value: object, name: str) -> dict[str, object]:
    if not isinstance(value, dict):
        raise PreflightError(f'Expected a {name} mapping.')
    return value


def environment(
    services: dict[str, object], name: str
) -> dict[str, object]:
    service = mapping(services.get(name), f'{name} service')
    return mapping(service.get('environment'), f'{name} environment')


def check_config(config: object) -> None:
    services = mapping(
        mapping(config, 'config').get('services'), 'services'
    )
    db_env = environment(services, 'db')
    db = tuple(required(db_env, name) for name in DB_FIELDS)
    api = environment(services, 'api')
    worker = environment(services, 'worker')
    values = tuple(required(api, name) for name in APP_FIELDS)
    for name, value in zip(APP_FIELDS, values, strict=True):
        if required(worker, name) != value:
            raise PreflightError(
                f'API and worker {name} must match.'
            )
    check_app(values, db)


def load_config() -> object:
    try:
        return json.load(sys.stdin)
    except ValueError:
        raise PreflightError('Invalid Compose JSON.') from None


def main() -> int:
    try:
        check_config(load_config())
    except PreflightError as error:
        print(error, file=sys.stderr)
        return 1
    print('Local Compose environment preflight passed.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
