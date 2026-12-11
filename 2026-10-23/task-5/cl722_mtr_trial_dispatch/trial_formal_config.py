"""Unwrap the formal Wayformer launcher configuration's recorded field values."""
from trial_guard import read_bound


def formal_fields(path, sha256):
    recorded = read_bound(path, sha256)['fields']
    return {name: field['value'] for name, field in recorded.items()}
