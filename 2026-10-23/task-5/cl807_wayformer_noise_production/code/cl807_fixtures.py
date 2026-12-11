"""Synthetic positive/negative acceptance cases for the CL807 production gates."""

import argparse
from dataclasses import replace
import json
from pathlib import Path
from unittest.mock import patch

import numpy as np
import torch

from cl807_artifacts import Share, share_identity
from cl807_forward import Draws, Prepared, expanded_maps, predict_window, sort_batch
from cl807_gates import (Echo, InputWitness, VectorWitness, check_mapping, compare_group, constructed_score,
                         need, positive_input, prefix_gate, tagged_roundtrip, verify_independence, zero_input)
from cl807_gpu import compare_v_meta, compare_witness, full_rank, order_axes, rank_input, r_window
from cl807_reference import IndependentWindow, verified_fields
from run_cl807 import CPU, GPU, admit, share_plan
from wfledger.history import Window, action_key, build_action, input_sha, validate_window
from wfledger.ledger import batch_slices
from wfledger.storage import array_sha


SET_SHA = '0' * 64
FIXTURE_BINDING = dict(seed=20261006)


def fixture_window(k=31, L=6):
    def objects(x, occupied):
        data = np.zeros((len(x), 21, 39), np.float32)
        data[:, :, 0] = np.asarray(x, dtype=np.float32)[:, None]
        mask = np.ones((len(x),21), dtype=bool)
        mask[occupied:] = False
        pos = data[:, :, :3].copy()
        return dict(obj_trajs=data, obj_trajs_mask=mask, obj_trajs_pos=pos, obj_trajs_last_pos=pos[:, -1].copy())

    a = objects([0, *(i/10 for i in range(1, k+1)), *([0]*(31-k))], k+1)
    a['obj_trajs'][0, 0, 0] = np.float32(-0.)
    b = objects([k/10 + (i+1)/100 for i in range(L)], L)
    ids = ('ego', *(f'car_{i:02d}' for i in range(k)), *([None]*(31-k)))
    maps = dict(map_polylines=np.zeros((384,30,29), np.float32),
                map_polylines_mask=np.zeros((384,30), dtype=bool),
                track_index_to_predict=np.array(0, dtype=np.int64))
    key = dict(recording_id='synthetic', anchor_us=k+1, center_id='ego')
    result = Window(key, 'synthetic_day', 'original', ids, tuple(f'outer_{i:02d}' for i in range(L)), a, b, maps)
    validate_window(result)
    return result


def reject(name, fn, reason):
    try:
        fn()
    except ValueError as error:
        need(reason in str(error), f'{name}: wrong rejection {error}')
        print('CL807_FIXTURE_REJECT', name, str(error), flush=True)
    else:
        raise ValueError(f'one-field counterexample accepted: {name}')


def version_meta(window):
    map_sha = array_sha(window.maps)
    return dict(window_id=window.identity, actions=[action_key(window,a) for a in window.actions],
                input_sha256=[input_sha(window, *build_action(window,a), map_sha) for a in window.actions],
                batches=[list(x) for x in batch_slices(len(window.actions), 'formal')])


def run(destination):
    destination.mkdir()
    window = fixture_window()
    short = fixture_window(2, 0)
    verify_independence()
    for method in ('N1', 'N1b', 'N2'):
        zero = zero_input(window, method, 0)
        need(zero['zero_equal_rows'] > 128, 'fixture must cross a batch boundary')
        need(zero_input(short, method, 1)['zero_equal_rows'] == (3 if method == 'N2' else 0),
             'L=0 search must skip and N2 must keep only S0 and deletions')
        positive_input(window, method, 1, 0)

    batch = next(Prepared(Draws(window,'N1',0,0,zero=True)).batches('formal', 'R'))
    expected = {'obj_trajs': batch.group['obj_trajs'].copy()}
    spoiled = expected['obj_trajs'].copy()
    spoiled[0,0,0,0] = 0.
    reject('P signed zero', lambda: verified_fields({'obj_trajs':spoiled}, expected, 'P'), 'bytes differ')
    for field in ('obj_trajs_last_pos', 'map_polylines', 'obj_trajs_mask'):
        actual = {**batch.group, field: batch.group[field].copy()}
        original = actual[field].flat[0]
        actual[field].flat[0] = not original if field == 'obj_trajs_mask' else np.nextafter(np.float32(original), np.float32(1))
        witness = InputWitness({k: v for k, v in batch.group.items() if k not in window.maps}, window.maps, 'T')
        reject(f'T {field}', lambda: witness.forward(actual), 'bytes differ')

    def broken_sort(fields, identities):
        sorted_fields, ids = sort_batch(fields, identities)
        return {**sorted_fields, 'obj_trajs': fields['obj_trajs']}, ids

    with patch('cl807_forward.sort_batch', broken_sort):
        reject('T wrong stable gather', lambda: positive_input(window, 'N1b', 3, 0), 'bytes differ for obj_trajs')
    reference = IndependentWindow(window,'N1',0,0,0.1)
    wrong = Prepared(Draws(window,'N1',0,1), VectorWitness(reference))
    reject('U wrong window stream', lambda: next(wrong.batches('formal','R')), 'U vector bytes differ')
    check_mapping({'a':0,'b':1}, {'a':0,'b':1})
    reject('RECON swapped ordinals', lambda: check_mapping({'a':1,'b':0},{'a':0,'b':1}), 'ordinals differ')
    compare_group({'reordered':1}, 1)
    reject('RECON omitted reorder', lambda: compare_group({'reordered':0}, 1), 'reconciliation differs')
    prefix_gate()
    from cl807_gates import aligned_mask
    with patch('cl807_gates.aligned_mask', lambda m,k,L: np.arange(k*L)<448 if m=='N1b' else aligned_mask(m,k,L)):
        reject('K aligned selector old limit', prefix_gate, 'wrong prefix')

    full = Draws(window, 'N2', 1, 0)
    r = share_identity(FIXTURE_BINDING,'N2',1,'R',scope='fixture',windows_sha=SET_SHA)
    s = share_identity(FIXTURE_BINDING,'N2',1,'S',scope='fixture',windows_sha=SET_SHA)
    for header in (r,s):
        counts = tagged_roundtrip(full, header, destination/header['version'], fixture=True)
        need(counts['batches'] > 1 and 0 < counts['tail'] < 128, 'K fixture misses later or partial batch')
    reject('K R in S directory', lambda: Share(destination/'R', s, verify_space=False), 'share header differs')

    def broken_marker(fields, identities):
        f, ids = sort_batch(fields, identities)
        f['obj_trajs'][:, :, 0, 11] = fields['obj_trajs'][:, :, 0, 11]
        return f, ids

    with patch('cl807_forward.sort_batch', broken_marker):
        reject('K S stationary slot markers',
               lambda: tagged_roundtrip(full,s,destination/'bad_k',fixture=True), 'K N2 full-width marker differs')
    report = constructed_score(window, destination/'scorer')
    need(report['gains_mm'] == [3000,-1000], 'constructed scorer fixture differs')
    with patch('cl807_gates.score_window', lambda *_: ([dict(gains={'top1_ade_mm':0.})]*4, {})):
        reject('zero scorer', lambda: constructed_score(window,destination/'bad_scorer'), 'signed gains differ')
    with patch('cl807_gates.read_label', lambda *_: np.zeros((30,2))):
        reject('masked window wrongly scored', lambda: constructed_score(window,destination/'bad_mask'),
               'ineligible synthetic window')

    document = version_meta(window)
    n2 = Prepared(Draws(window,'N2',0,0,zero=True))
    meta, predictions = predict_window(n2,'formal','R',Echo())
    compare_v_meta(meta, document)
    bad = {**meta, 'batches': [[0,127], *meta['batches'][1:]]}
    reject('V batch offset', lambda: compare_v_meta(bad,document), 'batch slicing differ')
    bad = {**meta, 'input_sha256': ['a'*64,*meta['input_sha256'][1:]]}
    reject('V input field digest', lambda: compare_v_meta(bad,document), 'input digests')
    genuine = tuple(predictions[k] for k in ('trajectory','probability','top1'))
    ref = share_identity(FIXTURE_BINDING, 'N1',0,'R',scope='fixture',windows_sha=SET_SHA,zero=True)
    flat = np.repeat(genuine[0][:1], len(document['actions']), axis=0)
    formal = flat, genuine[1], genuine[2]
    class Repeat:
        def __init__(self, delta):
            self.delta = delta
        def forward(self, group):
            n = len(group['obj_trajs'])
            t = np.repeat(flat[:1], n, axis=0)
            t[:,0,0,0] += self.delta
            return t, np.repeat(genuine[1][:1], n, axis=0), np.zeros(n,np.int16)
    r_window(window, document, formal, 0, Repeat(0.), ref)
    reject('R greater than 1e-3 m', lambda: r_window(window,document,formal,0,Repeat(.002),ref), 'R numerical gate')
    need(full_rank(window, document)['R'] == 186, 'rank check fixture lost replacement actions')
    rank_input(short.s0, short.slot_ids)
    bad = {**short.s0, 'obj_trajs': short.s0['obj_trajs'].copy()}
    bad['obj_trajs'][1,-1,0] = 10
    reject('rank descent', lambda: rank_input(bad,short.slot_ids), 'distances descend')
    bad = {**short.s0, 'obj_trajs_mask': short.s0['obj_trajs_mask'].copy()}
    bad['obj_trajs_mask'][1,-1] = False
    reject('rank validity', lambda: rank_input(bad,short.slot_ids), 'follows invalid')
    ids = list(short.slot_ids)
    ids[2],ids[3] = ids[3],ids[2]
    reject('rank empty slot', lambda: rank_input(short.s0,ids), 'follows empty')

    _, axis = order_axes([2,1],2)
    base, shifted = {'agents_in':np.array([0,1])}, {'agents_in':np.array([1,0])}
    param = torch.arange(33).reshape(1,1,33,1)
    copy = param.index_select(2,torch.tensor(axis))
    compare_witness(base,shifted,shifted,shifted,param,copy,axis)
    reject('B10 native sync input', lambda: compare_witness(base,shifted,base,shifted,param,copy,axis),
           'forwarded input witness')
    reject('B10 native copy parameter', lambda: compare_witness(base,shifted,shifted,shifted,param,param,axis),
           'position parameter')
    receipts = {n:dict(gate=n,status='pass',binding=FIXTURE_BINDING,window_set_sha256=SET_SHA,scope='rehearsal')
                for n in CPU+GPU}
    shares = share_plan('rehearsal')
    admit(receipts,FIXTURE_BINDING,SET_SHA,'rehearsal',shares)
    reject('parent one missing gate',lambda:admit({k:v for k,v in receipts.items() if k!='P'},
           FIXTURE_BINDING,SET_SHA,'rehearsal',shares),'gate receipt')
    reject('parent one missing version',lambda:admit(receipts,FIXTURE_BINDING,SET_SHA,'rehearsal',shares[:-1]), 'R and S')
    print('CL807_FIXTURE_PASS', json.dumps(dict(expected_refusals=23, built_scorer=report)), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    run(parser.parse_args().directory)
