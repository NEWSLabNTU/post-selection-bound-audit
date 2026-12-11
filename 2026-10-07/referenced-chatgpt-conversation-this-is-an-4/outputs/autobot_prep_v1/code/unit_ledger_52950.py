"""READ-ONLY ledger of production units on 52950 (constraint 11). Writes only into /root/autodl-tmp/autobot_prep_v1_export/.
A unit counts as complete only if: (a) CACHE_RECEIPT.json exists (written by production at the end of the unit's cache step),
(b) the cache index file_list.pkl exists, (c) cached samples == len(selected) == min(successful conversions, 500) for train,
(d) the scenario ids stored in the cache equal the selected list one by one. h5 files are opened read-only, and only for units with (a)."""
import os, sys
sys.dont_write_bytecode = True
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['HDF5_USE_FILE_LOCKING'] = 'FALSE'
import json, pickle, hashlib, time
from pathlib import Path
import h5py
O = Path('/root/autodl-tmp/autobot_prepare_v1'); X = Path('/root/autodl-tmp/autobot_prep_v1_export'); out = []
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(8 << 20), b''): h.update(b)
    return h.hexdigest()
with_hash = len(sys.argv) > 1 and sys.argv[1] == 'hash'
for phase in ['validation', 'train']:
    for d in sorted((O / 'sn' / phase).iterdir()):
        u = dict(phase=phase, unit=d.name); rc = d / 'CACHE_RECEIPT.json'; sel = d / 'selected_windows.json'; cm = d / 'conversion_manifest.json'; idx = O / 'cache' / d.name / phase / 'file_list.pkl'
        u.update(a_cache_receipt=rc.exists(), selected_exists=sel.exists(), conversion_manifest_exists=cm.exists(), b_cache_index=idx.exists())
        if sel.exists():
            s = json.loads(sel.read_text()); u.update(source_candidates=s['source_candidates'], successful_conversions=s['successful_conversions'], selected=len(s['windows']), cap_applied=s['cap_applied'])
            u['selected_rule_ok'] = len(s['windows']) == (min(s['successful_conversions'], 500) if phase == 'train' else s['successful_conversions'])
        if cm.exists(): u['conversion_failures'] = len(json.loads(cm.read_text())['failures'])
        if rc.exists() and idx.exists() and sel.exists():
            fl = pickle.loads(idx.read_bytes()); u['cache_samples'] = len(fl); u['c_count_equal'] = len(fl) == len(s['windows']); ids = []; files = {}
            for k, v in fl.items(): files.setdefault(v['h5_path'], []).append(k)
            for hp, keys in files.items():
                with h5py.File(hp, 'r') as f:
                    for k in keys: ids.append(f[k]['scenario_id'][()].decode())
            u['d_keys_equal'] = sorted(ids) == sorted(w['sn_id'] for w in s['windows']) and len(set(ids)) == len(ids)
            u['h5_files'] = sorted(files); u['cache_dir_files'] = sorted(str(p.relative_to(O)) for p in (O / 'cache' / d.name).rglob('*') if p.is_file())
            u['complete'] = bool(u['a_cache_receipt'] and u['b_cache_index'] and u['c_count_equal'] and u['selected_rule_ok'] and u['d_keys_equal'])
            if with_hash and u['complete']: u['sha256'] = {str(p.relative_to(O)): sha(p) for p in sorted((O / 'cache' / d.name).rglob('*')) if p.is_file()}; u['bytes'] = {str(p.relative_to(O)): p.stat().st_size for p in sorted((O / 'cache' / d.name).rglob('*')) if p.is_file()}
        else: u['complete'] = False
        out.append(u)
res = dict(utc=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), preparation_result_exists=(O / 'PREPARATION_RESULT.json').exists(), units=out)
(X / ('unit_ledger_hash.json' if with_hash else 'unit_ledger.json')).write_text(json.dumps(res, indent=1))
print('PREPARATION_RESULT', res['preparation_result_exists']); [print(u['phase'], u['unit'], 'complete' if u['complete'] else 'INCOMPLETE', u.get('source_candidates'), u.get('successful_conversions'), u.get('selected'), u.get('cache_samples'), u.get('conversion_failures')) for u in out]
