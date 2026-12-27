"""Rehearsal inputs for 241 (CL1014 phase A): window lists, plans, violation copies of the builder."""
import hashlib, json, pathlib
here = pathlib.Path(__file__).resolve().parent
code = here / 'p5code_r2'
RH = '/mnt/evo/thsxw/womd_train/cl992_p5_rehearsal'
CODE = RH + '/code_r2'
CASES = RH + '/cases_r2'
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def write(p, text):
    with open(p, 'w', encoding='utf-8', newline='\n') as h: h.write(text)
ids = []
for line in (here.parent / 'records/S2_IDENTITY00008_console.txt').read_text(encoding='utf-8').splitlines():
    if line.startswith('ID '):
        ids.append(json.loads(line[3:])['scenario_id'])
assert len(ids) == 472
rows = lambda ks: ''.join(json.dumps({'scenario_id': k, 'window_id': k}, sort_keys=True) + '\n' for k in ks)
write(code / 'REHEARSAL_WINDOWS_00008.jsonl', rows(ids))
write(code / 'REHEARSAL_WINDOWS_00008_first3.jsonl', rows(ids[:3]))
write(code / 'V1A_one_key_removed.jsonl', rows(ids[:-1]))
write(code / 'V1B_one_key_added.jsonl', rows(ids + ['ffffffffffffffff']))
cfg_sha = sha(code / 'builder_config.json')
def plan(name, mode, wl, wl_sha, count, out=None):
    p = {'mode': mode, 'window_list': wl, 'window_list_sha256': wl_sha, 'window_count': count,
         'converted_root': '/mnt/evo/thsxw/womd_train/converted_v2', 'converted_shard_count': 100,
         'config': CODE + '/builder_config.json', 'config_sha256': cfg_sha, 'output_dir': out}
    write(code / ('plan_%s.json' % name), json.dumps(p, indent=1, sort_keys=True) + '\n')
full, f3 = sha(code / 'REHEARSAL_WINDOWS_00008.jsonl'), sha(code / 'REHEARSAL_WINDOWS_00008_first3.jsonl')
plan('R0', 'list_only', '/mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl', 'cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f', 5858)
plan('R1', 'build', CODE + '/REHEARSAL_WINDOWS_00008.jsonl', full, 472, CASES + '/R1/out')
plan('R1s', 'build', CODE + '/REHEARSAL_WINDOWS_00008_first3.jsonl', f3, 3, CASES + '/R1s/out')
plan('V1A', 'list_only', CODE + '/V1A_one_key_removed.jsonl', sha(code / 'V1A_one_key_removed.jsonl'), 472)
plan('V1B', 'list_only', CODE + '/V1B_one_key_added.jsonl', full, 472)
plan('V2', 'build', CODE + '/REHEARSAL_WINDOWS_00008_first3.jsonl', f3, 3, CASES + '/V2/out')
plan('V4', 'build', CODE + '/REHEARSAL_WINDOWS_00008_first3.jsonl', f3, 3, CASES + '/V4/out')
plan('V6', 'build', CODE + '/REHEARSAL_WINDOWS_00008_first3.jsonl', f3, 3, '/mnt/evo/thsxw/womd_train/cl992_p5_outside/V6')
src = (code / 'build_eval_wf_r2.py').read_text(encoding='utf-8')
a = '            clear_future(scene)\n'
assert src.count(a) == 1
write(code / 'build_eval_wf_r2_V2_no_clear.py', src.replace(a, '            pass  # V2: clearing removed in this copy\n'))
b = "    cfg = json.loads(Path(plan['config']).read_text(encoding='utf-8'))\n"
assert src.count(b) == 1
write(code / 'build_eval_wf_r2_V4_map_range.py', src.replace(b, b + "    cfg['map_range'] = 99  # V4: one constant changed in this copy\n"))
for f in sorted(code.rglob('*')):
    if f.is_file(): print(sha(f), f.relative_to(code).as_posix())
