"""CL v0.81 P1(g): the dev-v1 residual binding read from cl75_driver_v4\\HANDOFF.json (DRAFT_NOT_FROZEN).

HANDOFF.json (9c20b9ec...) lists dev-v1 twice:
  * batches[batch_id == dev-v1].tree_state_sha256 is null (line 248) -- the batch never committed, so the per-batch
    COMMITTED tree_state field is empty;
  * stop.close_held.residual.tree_state_sha256 (line 47) = c9257f7b... is the billed residual tree that close_held
    recorded.
Every CL v0.81 tool that needs the dev-v1 product binding reads the second.  A null in the first is never taken to
mean "nothing to bind": a missing or null residual binding is an error, not a pass."""
import hashlib
import json
from pathlib import Path

HANDOFF_SHA256 = '9c20b9ec9fb86a2ade7a9c61d95caa670ce56f8813379220066d82d240d59322'
DEV_BATCH = 'dev-v1'


class BindingError(ValueError):
    pass


def load_handoff(path, digest=HANDOFF_SHA256):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise BindingError('HANDOFF SHA mismatch')
    return json.loads(raw)


def dev_residual_binding(handoff):
    """The dev-v1 residual identity: token, output_root, residual tree_state, billed bytes, receipt SHA.  Raises on any
    missing or null field; never falls back to batches[].tree_state_sha256."""
    stop = handoff.get('stop') or {}
    if stop.get('batch_id') != DEV_BATCH:
        raise BindingError('HANDOFF stop is not the dev-v1 stop')
    close = stop.get('close_held') or {}
    residual = close.get('residual') or {}
    out = {'token': close.get('token'), 'state': close.get('state'),
           'tree_state_sha256': residual.get('tree_state_sha256'),
           'committed_residual_bytes': close.get('committed_residual_bytes'),
           'file_count': residual.get('file_count'), 'entry_count': residual.get('entry_count'),
           'output_root': (stop.get('ledger_row') or {}).get('output_root'),
           'task_id': (stop.get('ledger_row') or {}).get('task_id'),
           'receipt_sha256': stop.get('receipt_sha256'),
           'source_field': 'stop.close_held.residual.tree_state_sha256'}
    missing = [k for k, v in out.items() if v is None]
    if missing:
        raise BindingError('dev-v1 residual binding incomplete: %s' % missing)
    if out['state'] != 'CLOSED_RESIDUAL' or close.get('files_modified_or_deleted') is not False:
        raise BindingError('dev-v1 close_held is not an unmodified CLOSED_RESIDUAL')
    batch = next((b for b in handoff.get('batches', []) if b.get('batch_id') == DEV_BATCH), None)
    if batch is None or batch.get('token') != out['token']:
        raise BindingError('dev-v1 batches[] entry missing or token differs from close_held')
    out['batches_entry_tree_state_sha256'] = batch.get('tree_state_sha256')  # recorded as found (null), not used
    return out


def tree_state_matches(binding, product_tree_state):
    """product_tree_state: the C._tree_state() dict of the product as read later (read-only)."""
    if not binding or not binding.get('tree_state_sha256'):
        raise BindingError('no residual tree_state to compare against')
    return (product_tree_state or {}).get('tree_state_sha256') == binding['tree_state_sha256']
