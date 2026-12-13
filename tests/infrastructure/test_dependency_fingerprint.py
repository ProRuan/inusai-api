"""Exercise the read-only image fingerprint workflow."""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import check_dependency_fingerprint as check

KNOWN = (
    b'2670aefdb4afd74bc4fc128b957e24920f62808'
    b'196ec7acfaccda867aa512282\n'
)


class FingerprintTests(unittest.TestCase):
    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.metadata = self.root / 'metadata'
        (self.root / '.python-version').write_bytes(b'c\n')
        (self.root / 'uv.lock').write_bytes(b'b\n')
        (self.root / 'pyproject.toml').write_bytes(b'a\n')
        self.metadata.write_bytes(KNOWN)

    def invoke(self) -> tuple[int, str]:
        output = io.StringIO()
        with (
            contextlib.redirect_stdout(output),
            contextlib.redirect_stderr(output),
        ):
            status = check.main(self.root, self.metadata)
        return status, output.getvalue()

    def test_known_order_and_read_only_match(self) -> None:
        before = {
            p.name: p.read_bytes() for p in self.root.iterdir()
        }
        self.assertEqual(check.fingerprint(self.root), KNOWN)
        self.assertEqual(
            self.invoke(), (0, 'Dependency fingerprint matches.\n')
        )
        after = {p.name: p.read_bytes() for p in self.root.iterdir()}
        self.assertEqual(before, after)

    def test_every_input_and_raw_line_endings(self) -> None:
        for name in check.INPUTS:
            with self.subTest(name=name):
                path = self.root / name
                original = path.read_bytes()
                changed = original.replace(b'\n', b'\r\n')
                path.write_bytes(changed)
                status, output = self.invoke()
                self.assertEqual(status, 1)
                self.assertIn('--profile app build api', output)
                self.assertEqual(path.read_bytes(), changed)
                self.assertEqual(self.metadata.read_bytes(), KNOWN)
                path.write_bytes(original)

    def test_missing_and_unreadable_source(self) -> None:
        (self.root / 'uv.lock').unlink()
        self.assertEqual(
            self.invoke(), (1, 'Cannot read source input uv.lock.\n')
        )
        with patch.object(
            Path, 'read_bytes', side_effect=PermissionError
        ):
            self.assertEqual(self.invoke()[0], 1)
            self.assertIn(
                'source input pyproject.toml', self.invoke()[1]
            )

    def test_malformed_and_missing_metadata(self) -> None:
        invalid = (KNOWN.upper(), KNOWN[:-1], KNOWN + b'\n', b'')
        for value in invalid:
            with self.subTest(value=value):
                self.metadata.write_bytes(value)
                self.assertEqual(
                    self.invoke(),
                    (1, 'Malformed image fingerprint metadata.\n'),
                )
        self.metadata.unlink()
        self.assertEqual(
            self.invoke(),
            (1, 'Cannot read image fingerprint metadata.\n'),
        )
