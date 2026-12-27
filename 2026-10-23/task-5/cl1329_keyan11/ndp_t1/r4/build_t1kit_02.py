"""Build the NDPNet T1 241 kit folder t1/ and its archive (research 11, 2026-12-23, PC only).
usage: build_t1kit_01.py <out folder name under ndp_t1/r4, must not exist>
t1/ = the T1 entry set r4 (entry32.py, fde33.py, flags31.py, accept30.py), the r2/r3 link modules (bind_pc.py,
training30.py, env_link_pc.py), t1_judge_r2.py, the original side (host241: t1_site.py, t1_run.py, t1_outer.py) and
records/ (numeric_sources_ndp_r2.json, fixed_output_scope.json, T1_SOURCE_MATCH.json).  Every source file is checked
against its pinned digest.  FILES.json: sorted keys, compact, sha256 of every file except itself.  The archive t1.tgz is
deterministic (sorted names, mtime 0, uid/gid 0, modes 0600/0700, gzip mtime 0).  Writes BUILD.json.
Version 02: version 01 stopped at the SHA256SUMS write (Path.write_text has no newline argument on Python 3.9); its
output kit01 is incomplete and unused.  02 writes the sums as bytes.  No other change."""
import gzip, hashlib, io, json, sys, tarfile
from pathlib import Path

R4 = Path(__file__).resolve().parent
T1 = R4.parent / 'r3'
T5 = R4.parents[2]
sha = lambda b: hashlib.sha256(b).hexdigest()
SOURCES = {
    'entry32.py': (R4 / 'entry32/entry32.py', 'e2bb3e33ab671281c00ba5be8f159483acf40ab950e7a862f56c6ccd018244da'),
    'fde33.py': (R4 / 'entry32/fde33.py', 'cb9293281c3e3270f6d00cdaeaa3485ae65e76924a0f78d9f3d36fa54a18a1a4'),
    'flags31.py': (R4 / 'entry32/flags31.py', '4e81e2c8d75bafb70e73661377b347e3d754111d1e32b509156ec930abaea2bc'),
    'accept30.py': (R4 / 'entry32/accept30.py', 'dceb60852eff04090313f82cbc21ce4b03e1e8c0246a77d2e8f2f115f630f65d'),
    'bind_pc.py': (T1 / 'bind_pc.py', '656282b4a54898755ad4ae7669e6a9fb31a3d1be3ce5f31c4158809db735e834'),
    'training30.py': (T1 / 'training30.py', 'c8bd921fec4c374d0ce12a3019c1da5c66935c882c5774a6e092f784c522c166'),
    'env_link_pc.py': (T1 / 'env_link_pc.py', 'e281b54a525a8661be2e8cc873efb107e27e4ec65f0be8f3736cfc14ac0e8b04'),
    't1_judge_r2.py': (T1 / 't1_judge_r2.py', '14dc5f634e53f464cdd05e38d68cbe7e2ecf16f62f01afe5d9780a0f0d639484'),
    't1_site.py': (R4 / 'host241/t1_site.py', None),
    't1_run.py': (R4 / 'host241/t1_run.py', None),
    't1_outer.py': (R4 / 'host241/t1_outer.py', None),
    'records/numeric_sources_ndp_r2.json': (T5 / 'cl1330_keyan10/records/numeric_sources_ndp_r2.json',
                                            '72a19d104199d4acf80bda8c727ce51a40a96c73906b92a615231c8d15c144ef'),
    'records/fixed_output_scope.json': (T5 / 'cl1330_keyan10/records/fixed_output_scope.json',
                                        '8750f7071b1dbddc299d616dc475901a30ff98cfe430d8df93f3596652b6a76b'),
    'records/T1_SOURCE_MATCH.json': (T5 / 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_ndp_origin/'
                                     'T1_SOURCE_MATCH.json',
                                     '265e7ea7f9b6b16b7f2f27366dadbfc281419300707457eb0ee1ef5a2da0537e'),
}
HOST_PINS = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}

out = R4 / sys.argv[1]
out.mkdir()
files = {}
for k, (p, h) in SOURCES.items():
    b = p.read_bytes()
    if h is None:
        h = HOST_PINS[k]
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
