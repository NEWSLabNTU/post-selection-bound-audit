"""CL1014-05 phase B: plan_B.json, MANIFEST.sha256 (new files and the files copied from the rehearsal code_r4b) and
launch_b_241.sh with the new code as a hex tar."""
import hashlib, io, json, pathlib, tarfile
here = pathlib.Path(__file__).resolve().parent
code = here.parent / 'code'
r4b = here.parents[1] / 'p5_phase_a_cl1014' / 'scripts' / 'p5code_r4b'
T = '/mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014'
def sha(b): return hashlib.sha256(b).hexdigest()
plan = {'mode': 'build', 'window_list': '/mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl',
        'window_list_sha256': 'cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f', 'window_count': 5858,
        'converted_root': '/mnt/evo/thsxw/womd_eval/formal_v1/converted', 'converted_shard_count': 20,
        'config': T + '/code/builder_config.json', 'config_sha256': sha((r4b / 'builder_config.json').read_bytes()),
        'output_dir': T + '/out'}
assert plan['config_sha256'] == '92b797b5eda0a185dc9159dc542ab64a5a84d4588fc4fd2d7068f777108ee03f'
pb = (json.dumps(plan, indent=1, sort_keys=True) + '\n').encode()
(code / 'plan_B.json').write_bytes(pb)
new = ['build_eval_wf_b.py', 'end_line.py', 'plan_B.json']
copied = {n: sha((r4b / n).read_bytes()) for n in ('fingerprint.py', 'scalar_argsort.py', 'readback_check.py', 'builder_config.json')}
unitraj = {  # 241 code_r2/unitraj_copy digests, REHEARSAL_241_r4b_console.txt; the first four are the builder's UNITRAJ_SHA
    'unitraj_copy/unitraj/datasets/base_dataset.py': 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3',
    'unitraj_copy/unitraj/datasets/common_utils.py': 'f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a',
    'unitraj_copy/unitraj/datasets/types.py': 'ba69838632f0068e486619a5f692c7cf04c2ae57b5d4d17261163fed2a36d850',
    'unitraj_copy/unitraj/datasets/wayformer_dataset.py': 'd2bb739f1d9f9a3cb99b9590639816bc785ce0f294eb5e41ab52c192a7a34490',
    'unitraj_copy/unitraj/utils/visualization.py': '55b79348239c39584f79ebde3be220ab4757c659ffe7ec919da517e94c97fe80'}
lines = {n: sha((code / n).read_bytes()) for n in new}
lines.update(copied); lines.update(unitraj)
manifest = ''.join('%s  %s\n' % (v, k) for k, v in sorted(lines.items()))
with open(code / 'MANIFEST.sha256', 'w', encoding='utf-8', newline='\n') as h: h.write(manifest)
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w', format=tarfile.PAX_FORMAT) as t:
    for n in new + ['MANIFEST.sha256']:
        data = (code / n).read_bytes(); info = tarfile.TarInfo(n)
        info.size, info.mtime, info.mode, info.uid, info.gid, info.uname, info.gname = len(data), 0, 0o644, 0, 0, '', ''
        t.addfile(info, io.BytesIO(data))
s = (here / 'launch_b_241.template.sh').read_text(encoding='utf-8').replace('__HEX__', buf.getvalue().hex()).replace('__SHA_B__', sha(pb))
with open(here / 'launch_b_241.sh', 'w', encoding='utf-8', newline='\n') as h: h.write(s)
print('plan_B', sha(pb)); print(manifest)
