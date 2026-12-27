"""Rehearsal r2x (PLAN_AMENDMENT_02): the r2 builder, unchanged, on the 471 shard-00008 scenes other than
d4bb633f88acba2e (the native transform raises on that scene in every form, #6839; the training writer skips it).
Writes the 471-row list and its plan into p5code_r2x/, and rehearsal_241_r2x.sh with both as hex."""
import hashlib, json, pathlib
here = pathlib.Path(__file__).resolve().parent
out = here / 'p5code_r2x'; out.mkdir(exist_ok=False)
RH = '/mnt/evo/thsxw/womd_train/cl992_p5_rehearsal'
IN = RH + '/code_r2x'
def sha(b): return hashlib.sha256(b).hexdigest()
src = (here / 'p5code_r2' / 'REHEARSAL_WINDOWS_00008.jsonl').read_bytes()
rows = [l for l in src.splitlines(keepends=True) if json.loads(l)['window_id'] != 'd4bb633f88acba2e']
assert len(rows) == 471
lst = b''.join(rows)
(out / 'REHEARSAL_WINDOWS_00008_471.jsonl').write_bytes(lst)
cfg_sha = sha((here / 'p5code_r2' / 'builder_config.json').read_bytes())
plan = {'mode': 'build', 'window_list': IN + '/REHEARSAL_WINDOWS_00008_471.jsonl', 'window_list_sha256': sha(lst),
        'window_count': 471, 'converted_root': '/mnt/evo/thsxw/womd_train/converted_v2', 'converted_shard_count': 100,
        'config': RH + '/code_r2/builder_config.json', 'config_sha256': cfg_sha, 'output_dir': RH + '/cases_r2/R1x/out'}
pb = (json.dumps(plan, indent=1, sort_keys=True) + '\n').encode()
(out / 'plan_R1x.json').write_bytes(pb)
t = (here / 'rehearsal_241_r2x.template.sh').read_text(encoding='utf-8')
t = t.replace('__LIST_HEX__', lst.hex()).replace('__PLAN_HEX__', pb.hex()).replace('__SHA_LIST__', sha(lst)).replace('__SHA_R1x__', sha(pb))
with open(here / 'rehearsal_241_r2x.sh', 'w', encoding='utf-8', newline='\n') as h: h.write(t)
print('list', sha(lst), 'plan', sha(pb))
