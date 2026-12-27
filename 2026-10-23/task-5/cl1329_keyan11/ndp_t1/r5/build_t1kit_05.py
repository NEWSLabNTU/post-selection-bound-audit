"""Build the NDPNet T1 241 kit folder t1/ and its archive, version 05 (research 11, 2026-12-24, PC only).
Version 05: as build_t1kit_04.py (kit04, t1.tgz a15fc4cf...) with the entry set r7 (r5/entry37: entry37.py, seal37.py, and the
same bytes of win35.py, fde33.py, flags31.py, accept30.py) and the original side r7 (r5/host241d/t1_run.py); the r07 walk on
241 refused every seal (seal36 took the 30-entry object-id lists slots/outside for coordinates).  Text of version 04 follows.
usage: build_t1kit_04.py <out folder name under ndp_t1/r5, must not exist>
As build_t1kit_03.py (kit03, t1.tgz 74a520bd...: deterministic archive, FILES.json, SHA256SUMS, BUILD.json), with the T1 entry set r6
(r5/entry36: entry36.py, seal36.py, and r5's win35.py, fde33.py, flags31.py, accept30.py, same bytes) and the original
side r6 (r5/host241c/t1_run.py r6; r5b's t1_prog36.py, t1_site.py, t1_outer.py from r5/host241b).  SUPP03 (43ab8a21...)
section 2.  Every source is checked against its digest here."""
import gzip, hashlib, io, json, sys, tarfile
from pathlib import Path

R5 = Path(__file__).resolve().parent
T1 = R5.parent / 'r3'
T5 = R5.parents[2]
sha = lambda b: hashlib.sha256(b).hexdigest()
E, H, H6 = R5 / 'entry37', R5 / 'host241b', R5 / 'host241d'
SOURCES = {
    'entry37.py': (E / 'entry37.py', '280a2ccec76f71aad25d3ca86fccba68759261c29819193a5221246d283f3ce1'),
    'seal37.py': (E / 'seal37.py', 'c96bcfd6f0475c7cdc9a0cd0db8c1addd3d49eb55955de2ee3166659150ce01a'),
    'win35.py': (E / 'win35.py', 'b400a7d51a23ca9b94b06b5f7efb0d1962d2e2a758c47e3b9778649d13673356'),
    'fde33.py': (E / 'fde33.py', 'cb9293281c3e3270f6d00cdaeaa3485ae65e76924a0f78d9f3d36fa54a18a1a4'),
    'flags31.py': (E / 'flags31.py', '4e81e2c8d75bafb70e73661377b347e3d754111d1e32b509156ec930abaea2bc'),
    'accept30.py': (E / 'accept30.py', 'dceb60852eff04090313f82cbc21ce4b03e1e8c0246a77d2e8f2f115f630f65d'),
    'bind_pc.py': (T1 / 'bind_pc.py', '656282b4a54898755ad4ae7669e6a9fb31a3d1be3ce5f31c4158809db735e834'),
    'training30.py': (T1 / 'training30.py', 'c8bd921fec4c374d0ce12a3019c1da5c66935c882c5774a6e092f784c522c166'),
    'env_link_pc.py': (T1 / 'env_link_pc.py', 'e281b54a525a8661be2e8cc873efb107e27e4ec65f0be8f3736cfc14ac0e8b04'),
    't1_judge_r2.py': (T1 / 't1_judge_r2.py', '14dc5f634e53f464cdd05e38d68cbe7e2ecf16f62f01afe5d9780a0f0d639484'),
    't1_site.py': (H / 't1_site.py', '5e1ee5e0fc25201fdeb60917b8c156e11014ab1186b57c624ff1f51522390b0b'),
    't1_run.py': (H6 / 't1_run.py', 'f7dc4997500222aeab05f7dd12fa00f9a0d4e3e4b4fac815f02d54ae7e462806'),
    't1_outer.py': (H / 't1_outer.py', '6606e5bc1412be38597699aca1f451be346485fd6963727d6aadafe546572602'),
    't1_prog36.py': (H / 't1_prog36.py', '2b5e553a99077ea0d06ee38bd4ad30a385eb9942e932782a3a8aa6aaf737c1f1'),
    'records/numeric_sources_ndp_r2.json': (T5 / 'cl1330_keyan10/records/numeric_sources_ndp_r2.json',
                                            '72a19d104199d4acf80bda8c727ce51a40a96c73906b92a615231c8d15c144ef'),
    'records/fixed_output_scope.json': (T5 / 'cl1330_keyan10/records/fixed_output_scope.json',
                                        '8750f7071b1dbddc299d616dc475901a30ff98cfe430d8df93f3596652b6a76b'),
    'records/T1_SOURCE_MATCH.json': (T5 / 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_ndp_origin/'
                                     'T1_SOURCE_MATCH.json',
                                     '265e7ea7f9b6b16b7f2f27366dadbfc281419300707457eb0ee1ef5a2da0537e'),
}
out = R5 / sys.argv[1]
out.mkdir()
files = {}
for k, (p, h) in SOURCES.items():
    b = p.read_bytes()
    assert sha(b) == h, k
    files[k] = b
manifest = json.dumps({k: sha(b) for k, b in files.items()}, sort_keys=True, separators=(',', ':')).encode()
files['FILES.json'] = manifest
for k, b in files.items():
    q = out / 't1' / k
    q.parent.mkdir(parents=True, exist_ok=True)
    q.write_bytes(b)
raw = io.BytesIO()
with tarfile.open(fileobj=raw, mode='w', format=tarfile.PAX_FORMAT) as tar:
    dirs = sorted({'t1'} | {'t1/' + str(Path(k).parent.as_posix()) for k in files if '/' in k})
    for d in dirs:
        ti = tarfile.TarInfo(d)
        ti.type, ti.mode, ti.mtime, ti.uid, ti.gid, ti.uname, ti.gname = tarfile.DIRTYPE, 0o700, 0, 0, 0, '', ''
        tar.addfile(ti)
    for k in sorted(files):
        ti = tarfile.TarInfo('t1/' + k)
        ti.size, ti.mode, ti.mtime, ti.uid, ti.gid, ti.uname, ti.gname = len(files[k]), 0o600, 0, 0, 0, '', ''
        tar.addfile(ti, io.BytesIO(files[k]))
gz = io.BytesIO()
with gzip.GzipFile(fileobj=gz, mode='wb', mtime=0) as g:
    g.write(raw.getvalue())
tgz = gz.getvalue()
(out / 't1.tgz').write_bytes(tgz)
sums = ''.join('%s  t1/%s\n' % (sha(files[k]), k) for k in sorted(files))
(out / 'SHA256SUMS').write_bytes(sums.encode('utf-8'))
build = dict(kit_files_json=sha(manifest), tgz=sha(tgz), tgz_bytes=len(tgz), members=sorted(files),
             sources={k: str(p) for k, (p, _) in SOURCES.items()})
(out / 'BUILD.json').write_text(json.dumps(build, indent=1, sort_keys=True), encoding='utf-8')
print(json.dumps(dict(kit_files_json=build['kit_files_json'], tgz=build['tgz'], tgz_bytes=len(tgz)), sort_keys=True))
