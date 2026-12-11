#!/usr/bin/env python3
"""CL447 in-shell verifier for Wayformer products.  Imports the unchanged verify_full_h5.py (v2.2, a379a0df...) and
reuses its census / compare_by_pair / signature / exact_equal functions as-is.

Differences from verify_full_h5.main, each because the model is Wayformer:
  a. the native reader instance is WayformerDataset (unpatched base_dataset c190bd89) under the Wayformer CONFIG
     (wf_native.make_config), not AutoBotDataset under W.CONFIG;
  b. the dtype/shape reference record is record 0 of the Wayformer fixed-sample-gate H5 (AutoBot's reference was the
     batch-6 AutoBot sample record 0); its agent and map dimensions are asserted (32 agents; 384 x 30 map);
  c. the sample comparison (§1.1) runs only for batch 0001, where the gate H5 holds a subset of the batch
     (each gate record must equal the full record with the same pair); every other batch records NOT_APPLICABLE,
     exactly as verify v2.1 does for compare=false.  There is no retained run-1 product.
Writes only verification.json.  Exit 0 = PASS, 1 = FAIL, 2 = error."""
import collections
import hashlib
import importlib.util
import json
import os
import pickle
import sys
import types
from pathlib import Path

sys.dont_write_bytecode = True
VERSION = 'cl447-wf-v1 (functions from verify_full_h5 v2.2)'
BASE_SHA = 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def load_bound(binding, name):
    if sha_file(binding['path']) != binding['sha256']:
        raise ValueError(name + ' SHA mismatch')
    spec = importlib.util.spec_from_file_location(name, binding['path'])
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def native_dataset(root, config):
    """Unpatched bound base_dataset under the same package stubs W.native_write uses; WayformerDataset."""
    if sha_file(root / 'unitraj/datasets/base_dataset.py') != BASE_SHA:
        raise ValueError('native reader must be the bound base_dataset c190bd89')
    sys.path.insert(0, str(root))
    for name, path in (('unitraj', root / 'unitraj'), ('unitraj.datasets', root / 'unitraj/datasets')):
        module = types.ModuleType(name)
        module.__path__, module.__package__ = [str(path)], name
        sys.modules[name] = module
    from unitraj.datasets.wayformer_dataset import WayformerDataset
    from omegaconf import OmegaConf

    def make(file_list):
        ds = WayformerDataset.__new__(WayformerDataset)
        ds.config, ds.is_validation, ds.starting_frame = OmegaConf.create(config), True, 0
        ds.data_loaded, ds.data_loaded_keys, ds.file_cache = file_list, list(file_list), {}
        return ds
    return make


def bound(binding, label):
    if sha_file(binding['path']) != binding['sha256']:
        raise ValueError(label + ' SHA mismatch')
    return Path(binding['path'])


def wf_shape_facts(ref):
    """Agent and map dimensions of the reference signature (key -> [dtype, shape])."""
    facts = {k: ref[k][1] for k in ('obj_trajs', 'obj_trajs_mask', 'map_polylines', 'map_polylines_mask') if k in ref}
    ok = (facts.get('obj_trajs', [None])[0] == 32 and facts.get('map_polylines', [None, None])[:2] == [384, 30])
    return facts, ok


def main(argv):
    plan_sha = os.environ['CL61_PLAN_SHA256']
    if sha_file(argv[1]) != plan_sha:
        raise ValueError('plan SHA mismatch')
    plan = json.loads(Path(argv[1]).read_text(encoding='utf-8'))['verify']
    output = Path(plan['output_root'])
    V = load_bound(plan['verify_v22'], 'verify_full_h5')
    sys.path.insert(0, plan['e_dir'])
    import run_dynamic_autobot_sample as W  # CONFIG only (wf_native derives the Wayformer CONFIG from it)
    if sha_file(Path(plan['e_dir']) / 'run_dynamic_autobot_sample.py') != plan['writer_sha256']:
        raise ValueError('E writer SHA mismatch')
    WF = load_bound(plan['wf_native'], 'wf_native')
    cfg = WF.make_config(W)
    make = native_dataset(Path(plan['unitraj_root']), cfg)
    file_list = pickle.loads((output / 'file_list.pkl').read_bytes())
    provenance = [json.loads(l) for l in (output / 'provenance.jsonl').read_text(encoding='utf-8').splitlines()]
    provenance_pairs = collections.Counter((p['scenario_id'], p['center_objects_id']) for p in provenance)

    sample_h5 = bound(plan['sample']['h5'], 'sample H5')
    sample_list = pickle.loads(bound(plan['sample']['file_list'], 'sample file_list').read_bytes())
    sample_ds = make({k: {**v, 'h5_path': str(sample_h5)} for k, v in sample_list.items()})
    sample_keys = sample_ds.data_loaded_keys
    ref = V.signature(sample_ds[0])
    facts, facts_ok = wf_shape_facts(ref)

    ds = make(file_list)
    keys = ds.data_loaded_keys
    result = {'schema': 'cl447-wf-verification-v1', 'version': VERSION, 'batch_id': plan['batch_id'],
              'native_reader_sha256': BASE_SHA, 'reader_class': 'WayformerDataset', 'reference_signature': ref,
              'reference_source': 'Wayformer fixed-sample-gate H5 record 0', 'reference_wf_shapes': facts,
              'reference_wf_shapes_ok': facts_ok, 'allowed_sets': V.ALLOWED,
              'verify_v22_sha256': plan['verify_v22']['sha256']}
    full_index = {}

    def full_records():
        for i in range(len(ds)):
            rec = ds[i]
            full_index[(rec['scenario_id'], rec['center_objects_id'])] = (keys[i], i)
            yield keys[i], rec
    result['census'] = V.census(full_records(), ref, provenance_pairs, ds.collate_fn)
    sample_pairs = collections.Counter((sample_ds[i]['scenario_id'], sample_ds[i]['center_objects_id'])
                                       for i in range(len(sample_ds)))
    sample_census = V.census(((sample_keys[i], sample_ds[i]) for i in range(len(sample_ds))), ref, sample_pairs,
                             sample_ds.collate_fn)
    result['sample_signature'] = {k: sample_census[k] for k in ('records', 'signature_allowed', 'int_form_kalman')}
    if plan['sample'].get('compare') is False:
        result['sample_comparison'] = 'NOT_APPLICABLE'
        result['section_1_1'] = 'NOT_APPLICABLE'
        checks = [result['census']['ok'], facts_ok]
    else:
        result['sample_comparison'] = V.compare_by_pair(((sample_keys[i], sample_ds[i]) for i in range(len(sample_ds))),
                                                        lambda pair: (full_index[pair][0], ds[full_index[pair][1]]),
                                                        full_index, require_all_b=False)
        result['sample_comparison']['sample_records'] = len(sample_ds)
        checks = [result['census']['ok'], facts_ok, result['sample_comparison']['ok']
                  and result['sample_comparison']['records_equal'] == len(sample_ds)]
    result['status'] = 'PASS' if all(checks) else 'FAIL'
    data = json.dumps(result, sort_keys=True, default=str).encode('utf-8')
    report = Path(plan['report_path']) if plan.get('report_path') else output / 'verification.json'
    with open(report, 'xb') as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    print(json.dumps({'status': result['status'], 'census_ok': result['census']['ok'], 'wf_shapes_ok': facts_ok,
                      'int_form_kalman': result['census']['int_form_kalman']['count']}), flush=True)
    return 0 if result['status'] == 'PASS' else 1


if __name__ == '__main__':
    try:
        raise SystemExit(main(sys.argv))
    except SystemExit:
        raise
    except BaseException as exc:
        print(json.dumps({'status': 'ERROR', 'error': '%s: %s' % (type(exc).__name__, exc)}), flush=True)
        raise SystemExit(2)
