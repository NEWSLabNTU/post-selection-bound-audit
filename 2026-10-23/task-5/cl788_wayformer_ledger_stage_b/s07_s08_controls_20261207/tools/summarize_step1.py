"""Summarize the saved step-1 output: file matches, seed 06 control root versus its saved inventories, replacement count."""
from pathlib import Path
from hashlib import sha256
import json, sys

T5 = Path(__file__).resolve().parents[3]
S06 = T5 / 'cl788_wayformer_ledger_stage_b/s06_controls_20261205'
raw = Path(sys.argv[1]).read_text(encoding='utf-8-sig').splitlines()


def row(tag):
    found = [json.loads(x.split(' ', 1)[1]) for x in raw if x.startswith(tag + ' ')]
    if len(found) != 1:
        raise ValueError('exactly one row required: ' + tag)
    return found[0]


def sha(p):
    return sha256(Path(p).read_bytes()).hexdigest()


out = {}
files = row('STEP1_FILES')
out['files'] = {k: dict(match=v['match'], exists=v['exists'], observed=v['observed']) for k, v in sorted(files.items())}
out['all_files_match'] = all(v['match'] for v in files.values())
out['mig'] = row('STEP1_MIG_MEMORY')
out['seed07_delivery'] = row('STEP1_SEED07_DELIVERY_FILES')
m07, m08 = row('STEP1_MODEL_CHECK_07'), row('STEP1_MODEL_CHECK_08')
out['model_check_checkpoint_equals_binding'] = dict(
    s07=m07['model']['checkpoint_sha256'] == files['checkpoint_07']['expected'],
    s08=m08['model']['checkpoint_sha256'] == files['checkpoint_08']['expected'])
fc = row('STEP1_FINAL_CHECKPOINT_07')
out['final_checkpoint_07_equals_binding'] = (fc['path'] == files['checkpoint_07']['path'] and fc['sha256'] == files['checkpoint_07']['expected']
                                             and fc['seed'] == 20261007 and fc['terminal_state'] == 'finished' and fc['completed_epochs'] == 150)
hdr = row('STEP1_FORMAL_HEADER_07')
out['formal_header_07'] = dict(packing=hdr.get('packing'), batch_size=hdr.get('batch_size'), K=hdr.get('K'), slots=hdr.get('slots'),
                               store=hdr.get('store'), schema=hdr.get('schema'), cache_sha256=hdr.get('cache_sha256'),
                               model_equals_model_check_07=hdr.get('model') == m07['model'])
# seed 06 control root
root = row('STEP1_S06_CONTROL_ROOT')
prefix = root['root'] + '/'
now_inv = {x['path'][len(prefix):]: x for x in root['inventory']}
read02 = {x['path'][len(prefix):]: x for x in json.loads((S06 / 'records/READ_02_INDEX.json').read_text())}
cmp02 = dict(saved=len(read02), present=sum(k in now_inv for k in read02),
             equal=sum(k in now_inv and now_inv[k]['sha256'] == v['sha256'] and now_inv[k]['bytes'] == v['bytes'] for k, v in read02.items()))
prep = {('prepare/' + p.name): sha(p) for p in sorted((S06 / 'records/prepared_01').glob('*.json'))}
cmpprep = dict(saved=len(prep), equal=sum(k in now_inv and now_inv[k]['sha256'] == h for k, h in prep.items()))
manifest = json.loads((S06 / 'PACKAGE_MANIFEST.json').read_text())
cmppkg = dict(saved=len(manifest), equal=sum(('package/' + k) in now_inv and now_inv['package/' + k]['sha256'] == h for k, h in manifest.items()))
req = dict(PREPARE_REQUEST=('PREPARE_REQUEST.json', sha(S06 / 'PREPARE_REQUEST.json')), EXECUTION_REQUEST=('EXECUTION_REQUEST.json', sha(S06 / 'EXECUTION_REQUEST.json')),
           parent=('run_controls_parent.py', sha(S06 / 'run_controls_parent.py')))
cmpreq = {k: (v[0] in now_inv and now_inv[v[0]]['sha256'] == v[1]) for k, v in req.items()}
known = set(read02) | set(prep) | {'package/' + k for k in manifest} | {v[0] for v in req.values()}
other = sorted(k for k in now_inv if k not in known)
out['s06_control_root'] = dict(files=root['files'], newest_mtime=root['newest_mtime'], read02=cmp02, prepared=cmpprep, package=cmppkg,
                               requests_and_parent=cmpreq, files_not_in_any_saved_record=[dict(path=k, bytes=now_inv[k]['bytes'], sha256=now_inv[k]['sha256'], mtime=now_inv[k]['mtime']) for k in other])
out['s06_root_unchanged_on_saved_records'] = (cmp02['equal'] == cmp02['saved'] and cmpprep['equal'] == cmpprep['saved']
                                              and cmppkg['equal'] == cmppkg['saved'] and all(cmpreq.values()))
sp = row('STEP1_SPEED_REPLACEMENTS')
out['speed'] = {k: v for k, v in sp.items() if k != 'rows'}
lw = sorted(r['L_w'] for r in sp['rows'])
out['speed']['L_w_sorted'] = lw
out['speed']['R_by_window'] = [dict(window_id=r['window_id'], L_w=r['L_w'], R=r['R'], batches=r['batches']) for r in sp['rows']]
out['speed']['ledger_actions_total'] = sum(r['S0'] + r['D'] + r['R'] for r in sp['rows'])
print(json.dumps({k: v for k, v in out.items() if k != 'speed'}, sort_keys=True, indent=1))
print('SPEED', json.dumps({k: v for k, v in out['speed'].items() if k != 'R_by_window'}, sort_keys=True))
with Path(sys.argv[2]).open('x', encoding='utf-8') as f:
    json.dump(out, f, sort_keys=True, indent=1)
    f.write('\n')
