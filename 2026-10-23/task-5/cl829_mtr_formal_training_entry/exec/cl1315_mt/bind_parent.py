"""Unissued parent adapter. In-memory only, no file, transport or execution API.

The original trusted parent supplies independent approval pins, canonical
grant bytes and (predict only) priority bytes. Return arguments for the
existing parent_entry.enter. Never derive authority from proposed bytes.
"""
import hashlib
import json
import re

SOURCE = '738866f14dc92e93fce3d9b74a67082f1f2706f16ea6076b1a602c80d458e66b'
VENV = '8f00da4f6fe7b532f8c933ce824c6e0fefd72d321bbe36f12ab08b788f9be305'
GPU = 'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
RUN = 'MT-CL1308-a02'


def need(condition):
    if not condition:
        raise ValueError('parent binding')


def record(raw, approved):
    need(type(raw) is bytes and hashlib.sha256(raw).hexdigest() == approved)
    obj = json.loads(raw)
    need(type(obj) is dict and raw == (json.dumps(
        obj, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode())
    return obj


def arguments(seed, role, approved_source, approved_release, raw, *,
              priority_bytes=None, accepted_prediction_close=None):
    need(type(seed) is int and seed in (20261006, 20261007, 20261008))
    need(role in ('predict', 'pair') and approved_source == SOURCE)
    grant = record(raw, approved_release)
    need(type(grant['seed']) is int and
         (grant['run'], grant['seed'], grant['role'], grant['source'], grant['review'])
         == (RUN, seed, role, SOURCE, 'PASS'))
    if role == 'predict':
        need(grant['prediction_close'] is None and accepted_prediction_close is None)
        need(grant['model']['pyvenv_sha256'] == VENV and grant['model']['uuid'] == GPU)
        priority = record(priority_bytes, grant['priority_sha'])
        need(type(priority['seed']) is int and
             (priority['run'], priority['seed'], priority['gpu']) == (RUN, seed, GPU))
        # No inferred availability. Site.run queues and rechecks the live lease.
    else:
        need(priority_bytes is None and grant['model'] is None)
        need(isinstance(accepted_prediction_close, str) and
             re.fullmatch('[0-9a-f]{64}', accepted_prediction_close) and
             grant['prediction_close'] == accepted_prediction_close)
    return seed, role, approved_release, approved_source
