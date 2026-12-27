"""Builds the 241 scripts for NDPNet S5 p00 (probe) and p01 (new number), research 11, 2026-12-22.
  python -I -B build241.py p00|p01
Checks the nl04 package on the PC against its FILES.json (4ec1182a, 102 entries), packs a deterministic tar.gz
(code/ = the package byte for byte; launch/SHA256SUMS; for p00 also probe/outer_probe.py and probe/child5.py),
renders run_<which>.sh from its template and scans the rendered text with the refusal patterns of ssh_log.py.
Writes only into this folder: <which>.tgz, <which>_SHA256SUMS.txt, run_<which>.sh."""
import base64, gzip, hashlib, io, json, re, sys, tarfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CODE = HERE.parent / 'nl04' / 'code'
PKG = '4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952'
SSH_LOG = HERE.parents[2] / 'cl131_post_seed2_tools' / 'phase_b' / 'ssh_log.py'
SSH_LOG_SHA = 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def package():
    raw = (CODE / 'FILES.json').read_bytes()
    assert sha(raw) == PKG
    m = json.loads(raw)
    seen = {p.relative_to(CODE).as_posix() for p in CODE.rglob('*') if p.is_file()}
    assert seen == set(m) | {'FILES.json'} and len(m) == 102
    out = {'code/FILES.json': raw}
    for k, h in m.items():
        b = (CODE / k).read_bytes()
        assert sha(b) == h, k
        out['code/' + k] = b
    return out


def tgz(files):
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode='w', format=tarfile.PAX_FORMAT) as t:
        for name in sorted(files):
            b = files[name]
            ti = tarfile.TarInfo(name)
            ti.size, ti.mtime, ti.mode, ti.uid, ti.gid, ti.uname, ti.gname = len(b), 0, 0o600, 0, 0, '', ''
            t.addfile(ti, io.BytesIO(b))
    out = io.BytesIO()
    with gzip.GzipFile(filename='', mode='wb', fileobj=out, mtime=0) as g:
        g.write(buf.getvalue())
    return out.getvalue()


def scan(text):
    src = SSH_LOG.read_bytes()
    assert sha(src) == SSH_LOG_SHA
    ns = {'__file__': str(SSH_LOG), '__name__': 'ssh_log_scan'}
    exec(compile(src, str(SSH_LOG), 'exec'), ns)
    assert not ns['DENY'].search(text), 'denied word: %r' % ns['DENY'].search(text).group(0)
    for m in ns['RM'].findall(text):
        raise AssertionError('rm in script: %r' % m)


def main(which):
    assert which in ('p00', 'p01')
    files = package()
    sums = ''.join('%s  %s\n' % (sha(files[k]), k) for k in sorted(files)).encode()
    files['launch/SHA256SUMS'] = sums
    if which == 'p00':
        for n in ('outer_probe.py', 'child5.py'):
            files['probe/' + n] = (HERE / 'probe' / n).read_bytes()
    blob = tgz(files)
    (HERE / (which + '.tgz')).write_bytes(blob)
    (HERE / (which + '_SHA256SUMS.txt')).write_bytes(sums)
    b64 = base64.b64encode(blob).decode('ascii')
    tpl = (HERE / ('run_%s.template.sh' % which)).read_bytes().decode('utf-8')
    assert tpl.count('__B64__') == 1 and tpl.count('__TGZ_SHA__') == 1 and '\r' not in tpl
    text = tpl.replace('__TGZ_SHA__', sha(blob)).replace('__B64__', b64)
    scan(text)
    (HERE / ('run_%s.sh' % which)).write_bytes(text.encode('utf-8'))
    probe = {k: sha(v) for k, v in files.items() if k.startswith('probe/')}
    print(json.dumps(dict(which=which, files=len(files), code_files=sum(k.startswith('code/') for k in files),
                          tgz_sha256=sha(blob), tgz_bytes=len(blob), sums_sha256=sha(sums), probe=probe,
                          template_sha256=sha(tpl.encode('utf-8')), script_sha256=sha(text.encode('utf-8')),
                          script_bytes=len(text.encode('utf-8'))), indent=1))


if __name__ == '__main__':
    main(sys.argv[1])
