"""Separate the two refusal inputs using only the committed fabricated clean history."""
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[3]
parent = root / 'cl436_womd_reader_implementation/s12/records'
r2 = parent / 'cl875_a_prep_r2'
sys.path[:0] = [str(r2), str(parent / 'cl875_a_prep')]
from a_control import inspect_root, consume_refusal

case = r2 / 'fixture_01/test_refusal_is_not_identity_availability'
for name, target, registry in [('matching', case / 'early', False),
                                ('unknown_registry', case / 'early', None),
                                ('different_root', case, False)]:
    result = consume_refusal(target, inspect_root(target), case / 'early.jsonl', registry, lambda x: None)
    print(name, result)
