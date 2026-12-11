"""Item 1.2, WF current recovered cache (local WSL, CPU). Pickle caches can only be deserialised as a whole:
after provenance is verified (mini-only), each record is restored with the copied restricted unpickler.
WHOLE-OBJECT DESERIALISATION: label fields (future trajectory `labels`) and `matrix` DO enter memory.
This script accesses only instance['agents'] and instance['token']; nothing else is read, counted, printed or saved."""
import os, sys
sys.dont_write_bytecode = True
assert os.environ.get('PYTHONDONTWRITEBYTECODE') == '1' and os.environ.get('CUDA_VISIBLE_DEVICES') == ''
import io, json, hashlib, csv, zlib
from pathlib import Path
import numpy as np, torch
torch.set_num_threads(2)
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE / 'code_copies'))
import neighbor_core as nc
from _restricted_pickle import metadata_load       # copied from mini_training_assets_v1 (unchanged)

READ = {}
def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 22), b''): h.update(chunk)
    READ[str(p)] = h.hexdigest(); return READ[str(p)]

def main():
    ids = json.loads((HERE / 'id_lists.json').read_text()); sha_file(HERE / 'id_lists.json')
    mini, dev80, sealed = set(ids['official_mini52']), set(ids['dev80']), set(ids['sealed20'])
    res = {}; allrows = []
    for meta in ids['WF_files']:
        mode, path = meta['mode'], Path(meta['path']); recs = [r for r in ids['WF_records'] if r['mode'] == mode]
        # ---- provenance BEFORE any deserialisation
        got = sha_file(path); groups = {g for r in recs for g in r['recordings']}
        prov = dict(path=str(path), sha256=got, sha256_matches_recorded=(got == meta['sha256']), recorded_samples=meta['samples'], token_records=len(recs),
                    records_resolving_to_exactly_one_recording=sum(len(r['recordings']) == 1 for r in recs), recordings=len(groups),
                    recordings_in_official_mini52=len(groups & mini), recordings_not_in_mini=sorted(groups - mini), recordings_in_dev80=sorted(groups & dev80), recordings_in_sealed20=len(groups & sealed))
        ok = prov['sha256_matches_recorded'] and not prov['recordings_not_in_mini'] and not prov['recordings_in_dev80'] and prov['recordings_in_sealed20'] == 0 and len(recs) == meta['samples'] and prov['records_resolving_to_exactly_one_recording'] == len(recs)
        prov['whole_deserialisation_allowed'] = ok
        if not ok:
            res[mode] = dict(provenance=prov, stopped='provenance not verified as mini-only; file not deserialised'); continue
        discarded = set()
        with path.open('rb') as f: rows = metadata_load(f, discarded)
        assert isinstance(rows, list) and len(rows) == meta['samples']
        out = []; nonfinite = 0; keysets = set()
        for i, item in enumerate(rows):
            inst = metadata_load(io.BytesIO(zlib.decompress(item)), discarded) if isinstance(item, (bytes, bytearray)) else item
            keysets.add(tuple(sorted(inst.keys())))
            agents = np.asarray(inst['agents']); tok = inst['token']; tok = tok.decode() if isinstance(tok, bytes) else str(tok)
            assert tok == recs[i]['token'], 'cache order differs from the audited token record'
            if not np.isfinite(agents).all(): nonfinite += 1
            r = nc.analyse(agents, K=19, keep_rows=None)      # NuplanDataset.__getitem__ returns the cached instance unchanged
            r.update(index=i, mode=mode, recording=recs[i]['recordings'][0]); out.append(r)
            del inst
        res[mode] = dict(provenance=prov, record_keys=sorted({k for ks in keysets for k in ks}), discarded_native_types=sorted(discarded), samples_with_nonfinite_agents=nonfinite,
                         structure=nc.structure(out), strict_token_identity=nc.summarize(out, 'strict'), column4_surrogate_identity=nc.summarize(out, 'surrogate'))
        allrows += out
    res['access_statement'] = dict(whole_object_deserialisation=True, label_fields_entered_memory=['labels', 'matrix (map)'], fields_accessed_by_code=['agents', 'token'],
                                   label_values_accessed_counted_printed_or_saved=False)
    (HERE / 'item1_wf_counts.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
    keys = ['index', 'mode', 'recording'] + nc.STRUCT_KEYS + ['eval_candidates_le_K', 'tie_at_K_boundary', 'cached_order_nondecreasing_min_dist']
    with (HERE / 'item1_wf_samples.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(keys + ['strict_determinable', 'sur_determinable', 'sur_d_set', 'sur_sets_equal', 'sur_order_differs'])
        for r in allrows: w.writerow([r[k] for k in keys] + [r['strict']['determinable'], r['surrogate']['determinable'], r['surrogate']['d_set'], r['surrogate']['sets_equal'], r['surrogate']['order_differs']])
    with (HERE / 'files_read_item1_wf.csv').open('w', encoding='utf-8') as f:
        f.write('path,sha256\n'); [f.write(f'"{p}",{h}\n') for p, h in sorted(READ.items())]
    print(json.dumps(res, ensure_ascii=False)[:5000])
if __name__ == '__main__': main()
