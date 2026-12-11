"""Deterministic deployment tar for CL290 part 1 (same pattern as CL259's build_deploy.py)."""
import base64, hashlib, io, os, sys, tarfile
names = ['cl240_core.py', 'cl240_run.py', 'cl243_core.py', 'cl244_core.py', 'cl244_run.py', 'cl245_core.py', 'cl245_run.py',
         'cl247_core.py', 'cl248_core.py', 'cl253_core.py', 'cl253_run.py', 'cl259_core.py', 'cl290_core.py', 'cl290_run.py',
         'config_real.json', 'tests/test_cl290.py']
root = os.path.dirname(os.path.abspath(__file__))
src = {n: os.path.join(root, 'tests' if n.startswith('tests/') else 'code', os.path.basename(n)) for n in names}
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w', format=tarfile.USTAR_FORMAT) as t:
    for n in names:
        data = open(src[n], 'rb').read()
        if n == 'tests/test_cl290.py':
            data = data.replace(b"os.path.join(os.path.dirname(HERE), 'code')", b"os.path.dirname(HERE)")
        ti = tarfile.TarInfo(n); ti.size = len(data); ti.mtime = 1795392000; ti.mode = 0o644
        t.addfile(ti, io.BytesIO(data))
tarname = sys.argv[1]
open(os.path.join(root, tarname), 'wb').write(buf.getvalue())
sha = hashlib.sha256(buf.getvalue()).hexdigest()
print(sha, tarname)
with tarfile.open(fileobj=io.BytesIO(buf.getvalue())) as t:
    for m in t.getmembers():
        print(hashlib.sha256(t.extractfile(m).read()).hexdigest(), m.name)
if len(sys.argv) > 3:
    tpl = open(os.path.join(root, 'remote', sys.argv[2]), encoding='utf-8').read()
    out = tpl.replace('__B64__', base64.b64encode(buf.getvalue()).decode()).replace('__TARSHA__', sha)
    open(os.path.join(root, 'remote', sys.argv[3]), 'w', encoding='utf-8', newline='\n').write(out)
