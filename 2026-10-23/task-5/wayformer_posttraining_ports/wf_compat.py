"""Constants and identity helpers for score-only Wayformer analysis."""
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

A = 32
A_S0, A_DEL, A_REP = 0, 1, 2
SCORE_FRAMES = 30
InvariantFailed = ValueError


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def n_valid(slots):
    if len(slots) != A or not slots[0]:
        raise ValueError('Wayformer requires 32 slots including the target')
    n = next((i for i, value in enumerate(slots) if value is None), A)
    if any(value is not None for value in slots[n:]):
        raise ValueError('occupied slots must form a prefix')
    return n


S = SimpleNamespace(n_valid=n_valid)
