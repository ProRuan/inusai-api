"""Test preflight validation without Docker or real credentials."""

import contextlib
import io
import json
import unittest
from unittest.mock import patch

from scripts import check_compose_environment as check

DB = {
    'POSTGRES_USER': 'u@',
    'POSTGRES_PASSWORD': 'p:/?#%$$',
    'POSTGRES_DB': 'd/é',
}
APP = {
    'DJANGO_SETTINGS_MODULE': 'config.settings.development',
    'DJANGO_SECRET_KEY': 'synthetic-django',
    'DATABASE_URL': (
        'postgresql://u%40:p%3A%2F%3F%23%25%24@db:5432/d%2F%C3%A9'
    ),
    'REDIS_URL': 'redis://redis:6379/0',
}
INVALID_URLS = (
    ('postgresql', 'http'),
    ('@db', '@other'),
    ('5432', '1234'),
    ('u%40', 'wrong'),
    ('p%3A', 'private'),
    ('d%2F', 'other'),
    ('%24', '%zz'),
    ('%24', '%ff'),
    ('%3A', ':'),
    ('5432', 'private'),
    ('%24', '?private'),
)
PLACEHOLDER = 'REPLACE_WITH_LOCAL_VALUE'
INVALID_STRUCTURES = (
    ([], 'config'),
    ({}, 'services'),
    ({'services': []}, 'services'),
    ({'services': {}}, 'db service'),
    ({'services': {'db': {}}}, 'db environment'),
    ({'services': {'db': {'environment': []}}}, 'db environment'),
)


class EnvironmentTests(unittest.TestCase):
    def setUp(self) -> None:
        self.db = DB.copy()
        self.app = APP.copy()
        self.config = {
            'services': {
                'db': {'environment': self.db},
                'api': {'environment': self.app},
                'worker': {'environment': self.app.copy()},
            }
        }

    def invoke(self, raw: str | None = None) -> tuple[int, str]:
        output = io.StringIO()
        stdin = io.StringIO(
            json.dumps(self.config) if raw is None else raw
        )
        with (
            patch('sys.stdin', stdin),
            contextlib.redirect_stderr(output),
            contextlib.redirect_stdout(output),
        ):
            status = check.main()
        return status, output.getvalue()

    def test_identical_secrets_are_redacted(self) -> None:
        self.assertEqual(self.invoke()[0], 0)
        secret = self.db['POSTGRES_PASSWORD']
        for app in ('api', 'worker'):
            self.config['services'][app]['environment'][
                'DJANGO_SECRET_KEY'
            ] = secret
        self.assertEqual(
            self.invoke(),
            (1, 'Use independent Django and PostgreSQL secrets.\n'),
        )

    def test_consecutive_literal_dollars(self) -> None:
        self.db.update({'POSTGRES_PASSWORD': 'p$$$$x'})
        fields = {
            'DJANGO_SECRET_KEY': 'synthetic$$$$secret$$',
            'DATABASE_URL': (
                'postgresql://u%40:p%24%24x@db:5432/d%2F%C3%A9'
            ),
        }
        for app in ('api', 'worker'):
            environment = self.config['services'][app]['environment']
            environment.update(fields)
        self.assertEqual(self.invoke()[0], 0)

    def test_malformed_json(self) -> None:
        self.assertEqual(
            self.invoke('{"synthetic-value"'),
            (1, 'Invalid Compose JSON.\n'),
        )

    def test_invalid_structure(self) -> None:
        for config, name in INVALID_STRUCTURES:
            with self.subTest(name=name):
                self.assertEqual(
                    self.invoke(json.dumps(config)),
                    (1, f'Expected a {name} mapping.\n'),
                )

    def test_missing_app_service(self) -> None:
        del self.config['services']['worker']
        self.assertEqual(
            self.invoke(),
            (1, 'Expected a worker service mapping.\n'),
        )

    def test_invalid_required_value_types(self) -> None:
        for invalid in (None, True, 123, [], {'x': 'private'}):
            self.app['DJANGO_SECRET_KEY'] = invalid
            self.assertEqual(
                self.invoke(),
                (1, 'DJANGO_SECRET_KEY must be a string.\n'),
            )

    def test_shared_fields(self) -> None:
        worker = self.config['services']['worker']['environment']
        for name in check.APP_FIELDS:
            with self.subTest(name=name):
                worker[name] = 'synthetic-mismatch'
                self.assertEqual(
                    self.invoke(),
                    (1, f'API and worker {name} must match.\n'),
                )
                worker[name] = self.app[name]
        worker['DJANGO_LOG_LEVEL'] = 'DEBUG'
        self.assertEqual(self.invoke()[0], 0)

    def test_reserved_characters(self) -> None:
        self.assertEqual(self.invoke()[0], 0)

    def test_missing_empty_and_placeholder(self) -> None:
        for name in check.APP_FIELDS:
            original = self.app.pop(name)
            with self.subTest(name=name):
                self.assertEqual(self.invoke()[0], 1)
                for invalid in ('', ' ', PLACEHOLDER):
                    self.app[name] = invalid
                    self.assertIn(name, self.invoke()[1])
            self.app[name] = original

    def test_invalid_urls_are_redacted(self) -> None:
        original = self.app['DATABASE_URL']
        for before, after in INVALID_URLS:
            with self.subTest(before=before, after=after):
                self.app['DATABASE_URL'] = original.replace(
                    before, after
                )
                status, output = self.invoke()
                self.assertEqual(status, 1)
                self.assertNotIn('private', output)

    def test_invalid_worker_redis(self) -> None:
        worker = self.config['services']['worker']['environment']
        for url in (
            'redis://redis:6379/1',
            'redis://secret@redis:6379/0',
            'rediss://redis:6379/0',
            'redis://localhost:6379/0',
        ):
            self.app['REDIS_URL'] = worker['REDIS_URL'] = url
            status, output = self.invoke()
            self.assertEqual(status, 1)
            self.assertNotIn('secret', output)

    def test_db_placeholder(self) -> None:
        self.db['POSTGRES_PASSWORD'] = PLACEHOLDER
        self.assertIn(
            'POSTGRES_PASSWORD is missing', self.invoke()[1]
        )
