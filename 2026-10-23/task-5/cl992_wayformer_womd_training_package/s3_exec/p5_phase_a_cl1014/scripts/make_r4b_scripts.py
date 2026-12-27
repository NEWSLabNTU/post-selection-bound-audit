"""CL1014-04: plan_R4.json, MANIFEST and rehearsal_241_r4.sh (code as hex tar); selftest_142.sh with scalar_argsort.py
and selftest_argsort.py embedded as text."""
import hashlib, io, json, pathlib, tarfile
here = pathlib.Path(__file__).resolve().parent
code = here / 'p5code_r4b'
RH = '/mnt/evo/thsxw/womd_train/cl992_p5_rehearsal'
def sha(b): return hashlib.sha256(b).hexdigest()
plan = {'mode': 'build', 'window_list': RH + '/code_r2x/REHEARSAL_WINDOWS_00008_471.jsonl',
        'window_list_sha256': sha((here / 'p5code_r2x/REHEARSAL_WINDOWS_00008_471.jsonl').read_bytes()), 'window_count': 471,
        'converted_root': '/mnt/evo/thsxw/womd_train/converted_v2', 'converted_shard_count': 100,
        'config': RH + '/code_r4b/builder_config.json', 'config_sha256': sha((code / 'builder_config.json').read_bytes()),
        'output_dir': RH + '/cases_r4b/R4b/out'}
pb = (json.dumps(plan, indent=1, sort_keys=True) + '\n').encode()
(code / 'plan_R4b.json').write_bytes(pb)
files = sorted(f for f in code.rglob('*') if f.is_file() and f.name != 'MANIFEST.sha256' and '__pycache__' not in f.parts)
manifest = ''.join('%s  %s\n' % (sha(f.read_bytes()), f.relative_to(code).as_posix()) for f in files)
with open(code / 'MANIFEST.sha256', 'w', encoding='utf-8', newline='\n') as h: h.write(manifest)
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w', format=tarfile.PAX_FORMAT) as t:
    for f in files + [code / 'MANIFEST.sha256']:
        info = tarfile.TarInfo(f.relative_to(code).as_posix()); data = f.read_bytes()
        info.size, info.mtime, info.mode, info.uid, info.gid, info.uname, info.gname = len(data), 0, 0o644, 0, 0, '', ''
        t.addfile(info, io.BytesIO(data))
s = (here / 'rehearsal_241_r4b.template.sh').read_text(encoding='utf-8').replace('__HEX__', buf.getvalue().hex()).replace('__SHA_R4b__', sha(pb))
with open(here / 'rehearsal_241_r4b.sh', 'w', encoding='utf-8', newline='\n') as h: h.write(s)
sa = (code / 'scalar_argsort.py').read_text(encoding='utf-8'); st = (code / 'selftest_argsort.py').read_text(encoding='utf-8')
for x in (sa, st): assert 'r"""' not in x and "'''" not in x
t = (here / 'selftest_142.template.sh').read_text(encoding='utf-8')
t = t.replace('__SA__', sa.replace('"""', "'''").rstrip('\n')).replace('__ST__', st.replace('"""', "'''").rstrip('\n'))
with open(here / 'selftest_142_r4b.sh', 'w', encoding='utf-8', newline='\n') as h: h.write(t)
print('plan_R4', sha(pb)); print(manifest)
