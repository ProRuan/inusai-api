"""Compare mounted dependency inputs with the development image."""

import hashlib
import re
import sys
from pathlib import Path

INPUTS = ('pyproject.toml', 'uv.lock', '.python-version')


def fingerprint(source: Path) -> bytes:
    """Hash the same raw-byte manifest as the image build."""
    manifest = hashlib.sha256()
    for name in INPUTS:
        try:
            digest = hashlib.sha256((source / name).read_bytes())
        except OSError:
            raise ValueError(
                f'Cannot read source input {name}.'
            ) from None
        manifest.update(
            f'{digest.hexdigest()}  {name}\n'.encode('ascii')
        )
    return manifest.hexdigest().encode('ascii') + b'\n'


def stored_fingerprint(metadata: Path) -> bytes:
    try:
        stored = metadata.read_bytes()
    except OSError:
        raise ValueError(
            'Cannot read image fingerprint metadata.'
        ) from None
    if not re.fullmatch(rb'[0-9a-f]{64}\n', stored):
        raise ValueError('Malformed image fingerprint metadata.')
    return stored


def main(source: Path, metadata: Path) -> int:
    try:
        matches = fingerprint(source) == stored_fingerprint(metadata)
    except ValueError as error:
        print(error, file=sys.stderr)
        return 1
    if not matches:
        print(
            'Image dependencies differ. Run Compose '
            '--profile app build api, then rerun this check.',
            file=sys.stderr,
        )
        return 1
    print('Dependency fingerprint matches.')
    return 0


if __name__ == '__main__':
    sys.exit(
        main(
            Path('/app'), Path('/opt/inusai/dependency-fingerprint')
        )
    )
