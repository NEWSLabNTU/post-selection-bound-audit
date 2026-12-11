"""Persistence helpers that also work in the download-only environment."""
import hashlib
import json
from pathlib import Path


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


def digest_json(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                         allow_nan=False).encode()).hexdigest()


def sha256(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def write_json(path, value):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    temp = p.with_suffix(p.suffix + '.tmp')
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=2,
                              allow_nan=False), encoding='utf-8')
    temp.replace(p)


def verify_signature(value):
    if digest_json({k: v for k, v in value.items() if k != 'signature'}) != value.get('signature'):
        raise ValueError('Input manifest signature mismatch')
    return value


def signed(value):
    if 'signature' in value:
        raise ValueError('Sign only unsigned content')
    return dict(value, signature=digest_json(value))


def require(condition, message):
    if not condition:
        raise ValueError(message)
