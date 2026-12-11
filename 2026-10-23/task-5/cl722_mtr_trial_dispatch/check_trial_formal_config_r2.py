"""Test the diagnosed formal-config format without SSH or research data."""
import ast
import hashlib
import json
from pathlib import Path

from trial_formal_config import formal_fields


def check():
    here = Path(__file__).resolve().parent
    root = here / 'formal_config_fixture_r2_20261128'
    root.mkdir()
    payload = {'train_roots': [{'h5_dir': '/synthetic/b0001'}], 'seed': 42}
    good = root / 'wrapped.json'
    raw = json.dumps({'fields': {name: {'value': value} for name, value in payload.items()}}).encode()
    with good.open('xb') as stream:
        stream.write(raw)
    bound = hashlib.sha256(raw).hexdigest()
    actual = formal_fields(good, bound)
    print(f'FORMAL_WRAPPED expected={payload!r} observed={actual!r}')
    if actual != payload:
        raise AssertionError('wrapped formal fields did not decode')
    try:
        formal_fields(good, '0' * 64)
    except ValueError as error:
        print(f'FORMAL_BAD_HASH expected=refusal observed={error}')
    else:
        raise AssertionError('the bad official config digest passed')
    bad = root / 'unwrapped.json'
    raw = json.dumps({'fields': {'train_roots': {'not_value': payload['train_roots']}}}).encode()
    with bad.open('xb') as stream:
        stream.write(raw)
    try:
        formal_fields(bad, hashlib.sha256(raw).hexdigest())
    except KeyError as error:
        print(f'FORMAL_MISSING_VALUE expected=refusal observed={error}')
    else:
        raise AssertionError('a field without the required wrapper passed')
    for name in ('trial_formal_config.py', 'finalize_trial_bindings_r2.py', 'trial_run_r2.py'):
        ast.parse((here / name).read_text(encoding='utf-8'), filename=name)
    print('TRIAL_FORMAL_CONFIG_R2_PASS')


if __name__ == '__main__':
    check()
