"""Immutable JSON and source-binding helpers."""

import hashlib
import json
import math
from pathlib import Path
import re


class IntegrityError(ValueError):
    """An identity, evidence or stored result failed validation."""


class PendingEvidence(ValueError):
    """A required evidence item has not been issued."""


def require(condition, message):
    if not condition:
        raise IntegrityError(message)


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")


def digest(path):
    sha = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            sha.update(chunk)
    return sha.hexdigest()


def object_digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def valid_sha(value):
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value) is not None


def load(path):
    return json.loads(Path(path).read_bytes())


def write_once(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as stream:
        stream.write(canonical(value) + b"\n")
        stream.flush()
        import os

        os.fsync(stream.fileno())
    return digest(path)


def finite(value):
    return isinstance(value, (float, int)) and not isinstance(value, bool) and math.isfinite(value)
