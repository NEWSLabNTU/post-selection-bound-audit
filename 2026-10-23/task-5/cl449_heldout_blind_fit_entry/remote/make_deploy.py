"""Build the deterministic deploy tar of code/ and a deploy script from a template (__B64__, __TARSHA__, __FILESHA__)."""
import base64
import hashlib
import io
import os
import sys
import tarfile

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.join(os.path.dirname(HERE), 'code')
INCLUDE = ('cl449', 'frozen', 'launch', 'tests')


def files():
    out = []
    for top in INCLUDE:
        for d, dirs, fs in os.walk(os.path.join(CODE, top)):
            dirs[:] = sorted(x for x in dirs if x != '__pycache__')
            for f in sorted(fs):
                if f.endswith('.pyc'):
                    continue
                full = os.path.join(d, f)
                out.append(os.path.relpath(full, CODE).replace(os.sep, '/'))
    return sorted(out)


def build():
    buf = io.BytesIO()
    shas = []
    with tarfile.open(fileobj=buf, mode='w', format=tarfile.USTAR_FORMAT) as t:
        for rel in files():
            data = open(os.path.join(CODE, rel), 'rb').read()
            if b'\r\n' in data and not rel.startswith('frozen/'):
                raise SystemExit('CRLF in %s' % rel)
            ti = tarfile.TarInfo(rel)
            ti.size, ti.mtime, ti.mode, ti.uid, ti.gid, ti.uname, ti.gname = len(data), 0, 0o644, 0, 0, '', ''
            t.addfile(ti, io.BytesIO(data))
            shas.append('%s  %s' % (hashlib.sha256(data).hexdigest(), rel))
    return buf.getvalue(), shas


if __name__ == '__main__':
    tpl, out, ver = sys.argv[1], sys.argv[2], sys.argv[3]
    data, shas = build()
    tsha = hashlib.sha256(data).hexdigest()
    open(os.path.join(HERE, 'deploy_cl449.tar'), 'wb').write(data)
    open(os.path.join(HERE, 'SHA256SUMS_deploy.txt'), 'w', encoding='ascii', newline='\n').write('\n'.join(shas) + '\n')
    s = open(tpl, encoding='utf-8').read().replace('__VER__', ver)
    s = s.replace('__B64__', base64.b64encode(data).decode('ascii')).replace('__TARSHA__', tsha)
    s = s.replace('__FILESHA__', '\n'.join(shas))
    open(out, 'w', encoding='utf-8', newline='\n').write(s)
    print(tsha, len(data), len(shas))
