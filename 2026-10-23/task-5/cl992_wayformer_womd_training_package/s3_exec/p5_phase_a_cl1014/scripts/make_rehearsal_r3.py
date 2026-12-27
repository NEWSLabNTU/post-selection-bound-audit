"""Rehearsal r3 inputs (CL1014-03 Q2, PLAN_AMENDMENT_03): plans for S1 (472 list, scan must list d4bb633f88acba2e and
write nothing), S2 (471 list, scan clean, build completes) and V8 (no-scan-stop copy on the 472 list); MANIFEST; script."""
import hashlib, io, json, pathlib, tarfile
here = pathlib.Path(__file__).resolve().parent
code = here / 'p5code_r3'
RH = '/mnt/evo/thsxw/womd_train/cl992_p5_rehearsal'
CASES = RH + '/cases_r3'
def sha(b): return hashlib.sha256(b).hexdigest()
L472 = (RH + '/code_r2/REHEARSAL_WINDOWS_00008.jsonl', sha((here / 'p5code_r2/REHEARSAL_WINDOWS_00008.jsonl').read_bytes()), 472)
L471 = (RH + '/code_r2x/REHEARSAL_WINDOWS_00008_471.jsonl', sha((here / 'p5code_r2x/REHEARSAL_WINDOWS_00008_471.jsonl').read_bytes()), 471)
cfg_sha = sha((code / 'builder_config.json').read_bytes())
plans = {}
for name, (wl, wsha, n) in (('S1', L472), ('S2', L471), ('V8', L472)):
    p = {'mode': 'build', 'window_list': wl, 'window_list_sha256': wsha, 'window_count': n,
         'converted_root': '/mnt/evo/thsxw/womd_train/converted_v2', 'converted_shard_count': 100,
         'config': RH + '/code_r3/builder_config.json', 'config_sha256': cfg_sha, 'output_dir': '%s/%s/out' % (CASES, name)}
    b = (json.dumps(p, indent=1, sort_keys=True) + '\n').encode()
    (code / ('plan_%s.json' % name)).write_bytes(b); plans[name] = sha(b)
files = sorted(f for f in code.rglob('*') if f.is_file() and f.name != 'MANIFEST.sha256')
manifest = ''.join('%s  %s\n' % (sha(f.read_bytes()), f.relative_to(code).as_posix()) for f in files)
with open(code / 'MANIFEST.sha256', 'w', encoding='utf-8', newline='\n') as h: h.write(manifest)
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w', format=tarfile.PAX_FORMAT) as t:
    for f in files + [code / 'MANIFEST.sha256']:
        info = tarfile.TarInfo(f.relative_to(code).as_posix()); data = f.read_bytes()
        info.size, info.mtime, info.mode, info.uid, info.gid, info.uname, info.gname = len(data), 0, 0o644, 0, 0, '', ''
        t.addfile(info, io.BytesIO(data))
s = (here / 'rehearsal_241_r3.template.sh').read_text(encoding='utf-8').replace('__HEX__', buf.getvalue().hex())
for n, h in plans.items(): s = s.replace('__SHA_%s__' % n, h)
with open(here / 'rehearsal_241_r3.sh', 'w', encoding='utf-8', newline='\n') as h: h.write(s)
print('plans', plans); print(manifest)
