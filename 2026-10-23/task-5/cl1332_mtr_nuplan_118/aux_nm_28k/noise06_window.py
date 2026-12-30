"""PC only. Project one authenticated CL1017/06 positive to the existing MTR kernels.

No path, reader, unlock, dispatch, persistence or permission decision. The
custodian must bind the returned member, chosen job, side and prediction arrays
to one verified shard and supply the independent original window identity.
Inputs to the last two functions are already projected in-memory XY. Tests
supply invented arrays. Nothing from here is a release or a complete score.
"""
from dataclasses import dataclass
import math
import numpy as np

# CL1017 C38..C45, indexed as in the selected production JOB, not by arrival.
CURRENT = {('N1', 0): .1, ('N1b', 0): .1, ('N2', 0): .01, ('N2', 1): .1}
SEARCH_SET = frozenset((m,i) for m in ('N1','N1b') for i in range(4))
KINDS = {'S0': 0, 'D': 1, 'R': 2}


def need(ok, why):
    if not ok:
        raise ValueError(why)


def missing_search_arms(accepted):
    """A per-arm row may be prepared separately. The shared batch is wider."""
    arms = tuple(accepted)
    need(len(set(arms)) == len(arms) and all(
        type(i) is int and ((m,i) in SEARCH_SET or (m == 'N2' and i in (0,1)))
        for m,i in arms), 'ARM_INVENTORY')
    return tuple(sorted(SEARCH_SET.difference(arms)))


@dataclass(frozen=True, repr=False)
class Expected:
    # info independent of side_json, from the authenticated view and layout.
    window_id: str
    rank: int
    slots: tuple
    candidates: tuple
    history_sha256: str
    shard_sha256: str


@dataclass(frozen=True, repr=False)
class Window:
    scope: object
    job_sha: str
    member: str
    identity: Expected
    arm: tuple
    keys: tuple
    projection: object
    meta: dict
    prefix: tuple


def bind_window(ledger, member, job, expected, shard_pin, side, data):
    """ledger is the bound wfledger.ledger module. member and job come from 28J.

    shard_pin is supplied by the verifier of the very same buffer decoded as
    side and data. This routine never loads a shard or recomputes its hash.
    """
    scope = member.scope
    info = job.info
    need(scope.domain == 'MTR/nuPlan/dev' and scope.seed == '06' and
         job.origin[0] == scope and member.item == job.item and
         member.source == 'noise' and member.readback is True and member.complete is True and
         job.sha == member.evidence and job.sha != scope.main_reference and
         job.task == member.item.name and member.item.amplitude == 'POS', 'PROVENANCE')
    arm = (info['method'], info['amplitude_index'])
    need(info['kind'] == 'noise' and info['purpose'] == 'production' and info['zero'] is False
         and info['seed'] == 20261006 and info['checkpoint_sha256'] == scope.weights
         and info['windows_jsonl_sha256'] == scope.inputs and info['order'] == 'natural'
         and arm[0] == member.item.family and type(arm[1]) is int and arm in CURRENT, 'JOB')
    note = side['noise']
    need(note['zero'] is False and note['method'] == arm[0] and
         type(note['amplitude_index']) is int and note['amplitude_index'] == arm[1]
         and note['amplitude_m'] == CURRENT[arm], 'ARM')
    need(shard_pin and shard_pin == expected.shard_sha256 and side['seed'] == info['seed']
         and side['checkpoint_sha256'] == scope.weights and
         side['window_id'] == expected.window_id and
         side['input_sha256'] == expected.history_sha256 and
         tuple(side['slot_ids']) == expected.slots and tuple(side['cand_ids']) == expected.candidates
         and type(note['window_ordinal']) is int and note['window_ordinal'] == expected.rank, 'VIEW')
    actions = ledger.action_rows(expected.slots, expected.candidates)
    k = sum(x is not None for x in expected.slots) - 1
    L = len(expected.candidates)
    if arm[0] == 'N2':
        keys = tuple((KINDS[a['kind']],a['slot'],a['candidate']) for a in actions)
        prefix = ()
    else:
        need(L > 0 and k == 31, 'NO_DRAWS')
        # Type 3 is a draw. It is neither a native action nor a replacement.
        keys = tuple((3,q//L+1,q%L) if arm[0]=='N1' else (3,-1,q) for q in range(k*L))
        prefix = tuple(q for q,key in enumerate(keys)
                       if L >= 32 and key[2] < (32 if arm[0]=='N1' else 992))
    n = len(keys)
    need(side['packing'] == info['packing'] == 'formal' and side['batch_size'] == info['batch'] == 128
         and side['n_actions'] == n and len(side['tensor_sha256']) == n
         and side['batches'] == [min(128,n-i) for i in range(0,n,128)], 'LAYOUT')
    for i,field in enumerate(('a_type','o_slot','i_index')):
        arr = data[field]
        need(arr.shape == (n,) and np.issubdtype(arr.dtype,np.integer) and
             np.array_equal(arr,[key[i] for key in keys]), 'KEYS')
    ledger.validate_prediction(data,n)
    pred = ledger.Prediction((data['traj'],data['probs'],data['top1']))
    pred.kept = data['kept_ids']
    meta = dict(window_id=expected.window_id, input_sha256=tuple(side['tensor_sha256']))
    if arm[0] == 'N2':
        meta['actions'] = actions
    return Window(scope,job.sha,member.item.name,expected,arm,keys,pred,meta,prefix)


def projected(window, wid, xy):
    need(wid == window.identity.window_id and isinstance(xy,np.ndarray) and
         xy.dtype == np.float64 and xy.shape == (30,2) and np.isfinite(xy).all(), 'TARGET')


def standard_n2(adapter, window, wid, xy):
    """Call the unchanged registered_scores.score_window on S0', D', R' only.

    Keep the original standard result in memory for the authorized recipient.
    No CL152 computation, persistence, transfer or access is performed.
    """
    need(window.arm[0]=='N2', 'N2_ONLY')
    projected(window,wid,xy)
    rows, best = adapter.score_window(window.meta,window.projection,xy)
    need(len(rows)==len(window.keys), 'COUNT')
    return rows,best


def search_draws(scoring, window, wid, xy, formal_scope, formal_wid, formal_native_mm):
    """Join one method's draws with the original same-window native Top-1 error.

    formal_native_mm must be from the authorized reference, never inferred
    from draw zero. The caller owns the joint, four-amplitude access.
    """
    need(window.arm[0] in ('N1','N1b'), 'SEARCH_ONLY')
    projected(window,wid,xy)
    need(formal_scope == window.scope and formal_wid == wid and
         type(formal_native_mm) is float and math.isfinite(formal_native_mm)
         and formal_native_mm >= 0, 'NATIVE')
    t,p,m = window.projection
    kept = window.projection.kept
    out = []
    for j,key in enumerate(window.keys):
        loss,_ = scoring.loss_row(t[j],p[j],xy,m[j],kept[j])
        out.append((key,loss['top1_ade_mm'],formal_native_mm-loss['top1_ade_mm']))
    return tuple(out)
