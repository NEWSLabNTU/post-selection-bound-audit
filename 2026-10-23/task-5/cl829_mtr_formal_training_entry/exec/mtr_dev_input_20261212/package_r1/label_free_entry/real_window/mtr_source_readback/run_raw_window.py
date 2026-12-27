"""One delivered raw-history window -> bound native MTR preprocessing -> CPU ledger.

Executes selected, unchanged native AST definitions without dataset constructors,
file loaders, postprocess or optional visualization imports. Future arguments are
invalid zero placeholders created locally, never read from a source.
"""
import argparse
import ast
import copy
from collections import defaultdict
from functools import lru_cache
import hashlib
import json
import math
import os
from pathlib import Path
import sys
from types import SimpleNamespace

sys.dont_write_bytecode = True
import numpy as np
import torch
from scipy.interpolate import interp1d

HERE = Path(__file__).resolve().parent
REAL = HERE.parent
sys.path.insert(0, str(REAL.parent / 'work'))
import entry
import editor


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def save(path, value):
    Path(path).write_text(json.dumps(value, indent=2) + '\n', encoding='utf-8')


class Config(dict):
    __getattr__ = dict.__getitem__


def verify_packet():
    src = REAL / 'raw_history_route'
    h = sha(src / 'HANDOFF.md')
    if h != 'a4eac391cf374b2cf6763ff2e56365e9ad29e1da44f27240bcaa64ea2ac4da5b':
        raise ValueError('published raw handoff changed')
    receipt = (src / 'CLAIMS_HANDOFF_3.txt').read_text(encoding='utf-8')
    if not receipt.rstrip().endswith('RESULT: PASS') or 'draft sha256 after fill: ' + h not in receipt:
        raise ValueError('exact-text PASS absent')
    manifest = src / 'PACKET_MANIFEST.json'
    if sha(manifest) != '05b7773f12232f1a812192c49a66067ed27f913c7a568cb42d0b126111d2f078':
        raise ValueError('manifest differs from published handoff')
    for name, binding in read(manifest)['files'].items():
        p = (src / name).resolve()
        if src.resolve() not in p.parents or sha(p) != binding['sha256']:
            raise ValueError('packet file mismatch: ' + name)
    return src


def native_class(binding):
    root = HERE / 'bound_source'
    for s in binding['sources']:
        if sha(root / s['name']) != s['bound_sha256']:
            raise ValueError('bound source changed')
    upath = root / 'unitraj/datasets/common_utils.py'
    wanted = {'get_polyline_dir', 'interpolate_polyline', 'generate_mask',
              'rotate_points_along_z', 'check_numpy_to_torch', 'find_true_segments'}
    funcs = [n for n in ast.parse(upath.read_text(encoding='utf-8')).body
             if isinstance(n, ast.FunctionDef) and n.name in wanted]
    util = dict(np=np, torch=torch, interp1d=interp1d, math=math)
    exec(compile(ast.Module(body=funcs, type_ignores=[]), str(upath), 'exec'), util)
    # Decode the emitted strings for the six actual map types through the
    # numerical values in the bound type table. Aliases correspond to the
    # original converter's MetaDriveType.LINExxx emissions in this packet.
    type_path = root / 'unitraj/datasets/types.py'
    tables = {}
    aliases = {'ROAD_LINE_BROKEN_SINGLE_WHITE': 'LINE_BROKEN_SINGLE_WHITE',
               'ROAD_LINE_SOLID_SINGLE_WHITE': 'LINE_SOLID_SINGLE_WHITE'}
    for node in ast.parse(type_path.read_text(encoding='utf-8')).body:
        if isinstance(node, ast.Assign) and node.targets[0].id in ('object_type', 'polyline_type'):
            tables[node.targets[0].id] = {(k.attr if isinstance(k, ast.Attribute) else ast.literal_eval(k)): ast.literal_eval(v)
                                          for k, v in zip(node.value.keys, node.value.values)}
    poly = dict(tables['polyline_type'])
    for emitted, symbol in aliases.items():
        poly[emitted] = poly[symbol]
    env = dict(np=np, torch=torch, Dataset=torch.utils.data.Dataset, lru_cache=lru_cache,
               common_utils=SimpleNamespace(**{k: util[k] for k in wanted}),
               object_type=defaultdict(int, tables['object_type']), polyline_type=defaultdict(int, poly),
               MetaDriveType=SimpleNamespace(VEHICLE='VEHICLE'))
    env.update({k: util[k] for k in wanted})
    path = root / 'unitraj/datasets/base_dataset.py'
    cls = next(n for n in ast.parse(path.read_text(encoding='utf-8')).body
               if isinstance(n, ast.ClassDef) and n.name == 'BaseDataset')
    exec(compile(ast.Module(body=[cls], type_ignores=[]), str(path), 'exec'), env)
    return env['BaseDataset'], poly


def source_scene(src, supported_types):
    history = read(src / 'HISTORY_FRAMES.json')
    order = read(src / 'ORIGINAL_SOURCE_ORDER.json')['ordered_object_ids']
    tracks_meta = read(src / 'TRACK_METADATA.json')['rows']
    with np.load(src / 'SCENE_HISTORY.npz', allow_pickle=False) as z:
        allowed = {'object_ids', 'timestamps_us', 'position', 'heading', 'velocity', 'valid', 'length', 'width', 'height'}
        if set(z.files) != allowed:
            raise ValueError('unexpected raw history schema')
        a = {k: z[k] for k in z.files}
    if a['object_ids'].tolist() != order or a['timestamps_us'][-1] != 1620928605001142:
        raise ValueError('source order/anchor mismatch')
    tracks = {}
    for j, oid in enumerate(order):
        if tracks_meta[j]['object_id'] != oid:
            raise ValueError('type row mismatch')
        state = {}
        for f in allowed - {'object_ids', 'timestamps_us'}:
            value = a[f][j]
            state[f] = np.concatenate((value, np.zeros((60,) + value.shape[1:], dtype=value.dtype)), axis=0)
        tracks[oid] = {'type': tracks_meta[j]['converted_type'] or 'UNSET', 'state': state}
    mapdata = read(src / 'STATIC_MAP.json')
    if not mapdata['complete_pre_model_extraction']:
        raise ValueError('incomplete map')
    maps = {}
    for key in mapdata['feature_order']:
        v = copy.deepcopy(mapdata['features'][key])
        if v['type'] not in supported_types:
            raise ValueError('unresolved map type symbol: ' + v['type'])
        for f in ('polyline', 'polygon', 'position'):
            if f in v:
                v[f] = np.asarray(v[f], dtype=np.float64)
        maps[key] = v
    # Original converter uses nominal database_interval=.1 in metadata.ts.
    # Actual timestamps remain separately bound for sampling and ego velocity.
    metadata = {'scenario_id': 'd82968fd52805109', 'sdc_id': 'ego', 'dataset': 'nuplan',
                'ts': np.asarray([i * 0.1 for i in range(21)]),
                'tracks_to_predict': {'ego': {}}}
    # Original converter does not set metadata.map_center: preserve the bound
    # native preprocess default, rather than substituting raw frame-zero center.
    return {'tracks': tracks, 'map_features': maps, 'dynamic_map_states': {}, 'metadata': metadata}, order, history


def process_once(cls, cfg, scene):
    obj = object.__new__(cls)
    obj.config = Config(cfg, method={'model_name': 'MTR'})
    obj.starting_frame = 0
    captured = {}
    def trace(frame, event, arg):
        if frame.f_code.co_name == 'get_agent_data' and event == 'return':
            for k in ('valid_past_mask', 'topk_idxs', 'object_dist_to_center'):
                captured[k] = np.array(frame.f_locals[k], copy=True)
        return trace
    internal = obj.preprocess(copy.deepcopy(scene))
    prior_trace = sys.gettrace()
    try:
        sys.settrace(trace)
        records = obj.process(internal)
    finally:
        sys.settrace(prior_trace)
    rec, = records
    valid_ids = np.asarray(internal['track_infos']['object_id'])[captured['valid_past_mask']]
    selected = captured['topk_idxs'][0].reshape(-1)
    ids = valid_ids[selected].tolist()
    ids += [None] * (cfg['max_num_agents'] - len(ids))
    return rec, ids, captured


class Capture:
    def __init__(self, adapter, out, selected):
        self.adapter, self.identity = adapter, adapter.identity
        self.out, self.selected, self.offset = out, set(selected), 0
        self.boundary = {}
        self.pending = None
        self.hook = adapter.model.context_encoder.register_forward_pre_hook(self.at_model)

    def at_model(self, module, args):
        inputs = args[0]['input_dict']
        agents, window = self.pending
        for j in range(len(agents['obj_trajs'])):
            index = self.offset + j
            if index not in self.selected:
                continue
            actual = {f: inputs[f][j].detach().cpu().numpy() for f in entry.AGENT_FIELDS}
            if not all(editor.arrays_equal(actual[f], agents[f][j]) for f in entry.AGENT_FIELDS):
                raise ValueError('adapter altered agent row')
            fixed = {f: inputs[f][j].detach().cpu().numpy() for f in entry.WINDOW_FIELDS[:3]}
            if not all(editor.arrays_equal(fixed[f], window['w_' + f]) for f in fixed):
                raise ValueError('adapter altered fixed map')
            filename = 'boundary_%d.npz' % index
            np.savez(self.out / filename, **actual, **{'map_' + f: v for f, v in fixed.items()})
            self.boundary[index] = {'file': filename, 'agent_sha256': editor.tensor_digest(actual)}

    def forward(self, agents, window, meta):
        self.pending = (agents, window)
        result = self.adapter.forward(agents, window, meta)
        self.offset += len(agents['obj_trajs'])
        self.pending = None
        return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out', required=True)
    args = p.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=False)
    src = verify_packet()
    binding = read(HERE / 'CONFIG_BINDING.json')
    cls, maptypes = native_class(binding)
    scene, source_order, history = source_scene(src, maptypes)
    cfg = binding['resolved_read_settings']
    native, native_ids, trace = process_once(cls, cfg, scene)
    allcfg = dict(cfg, max_num_agents=len(source_order))
    full, allids, _ = process_once(cls, allcfg, scene)
    pool = {oid: j for j, oid in enumerate(allids) if oid is not None}
    candidates = sorted(set(pool) - set(native_ids), key=lambda x: x.encode('utf-8'))
    arrays = {'s0_' + f: native[f] for f in entry.AGENT_FIELDS}
    arrays.update({'cand_' + f: np.stack([full[f][pool[oid]] for oid in candidates]) for f in entry.AGENT_FIELDS})
    arrays.update({'w_' + f: np.asarray(native[f]) for f in entry.WINDOW_FIELDS})
    old = read(REAL / 'source_export/CACHE_INDEX_SELECTED.json')['windows'][0]
    membership = {'native_matches_cached': native_ids == old['slot_ids'],
                  'outside_matches_cached': candidates == old['candidate_ids'],
                  'native_ids': native_ids, 'candidate_ids': candidates,
                  'source_ids': source_order, 'history_valid_source_rows': np.flatnonzero(trace['valid_past_mask']).tolist(),
                  'native_topk_filtered_indices': trace['topk_idxs'][0].reshape(-1).tolist(),
                  'filtered_anchor_distances': trace['object_dist_to_center'][0].tolist()}
    save(out / 'MEMBERSHIP.json', membership)
    if not membership['native_matches_cached'] or not membership['outside_matches_cached']:
        raise ValueError('native membership differs; inspect MEMBERSHIP before claiming same replacement')
    removed, inserted = '351ca0a1b36c533a', '02f8f8a4aaf75bcb'
    o, i = native_ids.index(removed), candidates.index(inserted)
    meta = {'window_id': old['window_id'], 'target_id': 'ego', 'slot_ids': native_ids,
            'cand_ids': candidates, 'center_objects_type': int(native['center_objects_type']),
            'dataset_name': 'nuplan', 'frame': entry.FRAME,
            'raw_source_handoff_sha256': sha(src / 'HANDOFF.md'),
            'raw_scene_center': history['scene_center'], 'raw_anchor_pose': history['anchor_pose']}
    entry.validate_window(meta, arrays)
    inp = out / 'input'
    inp.mkdir()
    np.savez(inp / 'history.npz', **arrays)
    manifest = {'version': 'mtr-history-membership-1', 'producer': 'run_raw_window.py: bound native MTR definitions on selective source packet',
                'windows': [{'file': 'history.npz', 'sha256': sha(inp / 'history.npz'), 'meta': meta}]}
    save(inp / 'INPUT.json', manifest)
    actions = editor.enumerate_actions(native_ids, candidates)
    selected = [actions.index(x) for x in [(entry.A_S0, -1, -1), (entry.A_DEL, o, -1), (entry.A_REP, o, i)]]
    adapter = Capture(entry.make_adapter(entry.ROOT, 'synthetic', 20261007), out, selected)
    try:
        readback = entry.write_ledger(inp / 'INPUT.json', sha(inp / 'INPUT.json'), out / 'prediction', adapter, 'formal')
    finally:
        adapter.hook.remove()
    row, = [json.loads(line) for line in (out / 'prediction/LEDGER.jsonl').read_text().splitlines()]
    pred, side = entry.upstream_ledger.load_shard(str(out / 'prediction'), row)
    keys = entry.prediction_view(pred, side)['action_keys']
    found, = [j for j, key in enumerate(keys) if key[1:] == (entry.A_REP, o, removed, inserted)]
    if found != selected[-1]:
        raise ValueError('named prediction key differs')
    comparisons = []
    for index in selected:
        cap = adapter.boundary[index]
        with np.load(out / cap['file'], allow_pickle=False) as z:
            actual = {f: z[f] for f in entry.AGENT_FIELDS}
            kind, outgoing, incoming = actions[index]
            checks = {}
            for f in entry.AGENT_FIELDS:
                expect = native[f].copy()
                if kind != entry.A_S0:
                    expect = np.concatenate((native[f][:outgoing], native[f][outgoing + 1:], np.zeros_like(native[f][:1])), axis=0)
                if kind == entry.A_REP:
                    expect[-1] = full[f][pool[inserted]]
                checks[f] = editor.arrays_equal(actual[f], expect)
            if not all(checks.values()) or editor.tensor_digest(actual) != side['tensor_sha256'][index]:
                raise ValueError('saved model-boundary tensor differs from source or prediction digest')
        comparisons.append(dict(action_key=keys[index], post_ids=side['post_ids'][index],
                                model_boundary=cap, source_fields_equal=checks,
                                top1=int(pred['top1'][index]), kept_ids=pred['kept_ids'][index].tolist()))
    save(out / 'READBACK.json', {'status': 'PASS_LOCAL_REAL_SOURCE_STANDIN_LEDGER', 'invocation': sys.argv,
         'source_handoff_sha256': sha(src / 'HANDOFF.md'), 'config_binding_sha256': sha(HERE / 'CONFIG_BINDING.json'),
         'code_sha256': sha(__file__), 'real_MTR_forward': False, 'labels_read': False,
         'future_arguments': 'locally constructed invalid zeros; no source future reads',
         'native_membership_matches_cache': True, 'replacement_source_row': source_order.index(inserted),
         'removed_source_row': source_order.index(removed), 'comparisons': comparisons,
         'prediction_readback': readback, 'numpy': np.__version__, 'torch': torch.__version__,
         'target_centers': 'explicit ego selection; no future-derived target discovery',
         'original_converter_loaded_code_receipt': 'unavailable, as disclosed in source handoff'})
    print(json.dumps({'status': 'PASS_LOCAL_REAL_SOURCE_STANDIN_LEDGER', 'actions': len(actions),
                      'named_replacement_index': found, 'comparisons': comparisons}, indent=2))


if __name__ == '__main__':
    main()
