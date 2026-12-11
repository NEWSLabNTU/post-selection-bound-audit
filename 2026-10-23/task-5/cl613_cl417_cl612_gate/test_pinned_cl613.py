import importlib.util, pathlib, sys, tempfile, types, io, contextlib, hashlib, json
spec = importlib.util.spec_from_file_location('w', 'ssh_log_pinned_cl613.py'); W = importlib.util.module_from_spec(spec); spec.loader.exec_module(W)
tmp = pathlib.Path(tempfile.mkdtemp()); W.LOG = tmp / 'ssh_log'
calls = []
def fake_run(cmd, **kw):
    calls.append((cmd, kw.get('input')))
    return types.SimpleNamespace(returncode=0, stdout=b'hello\n=== end\n', stderr=b'')
W.subprocess.run = fake_run
def go(argv):
    sys.argv = ['x'] + argv
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        rc = W.main()
    return rc, out.getvalue()
other = tmp / 'other.sh'; other.write_bytes(b'echo hi\nkill -9 1\n')
plain = tmp / 'plain.sh'; plain.write_bytes(b'echo hi\n')
pin = tmp / 'pin.sh'; pin.write_bytes(b'echo os.kill nvidia-cuda-mps\n'); W.PINNED = {hashlib.sha256(pin.read_bytes()).hexdigest(): 'test'}
pinrm = tmp / 'pinrm.sh'; pinrm.write_bytes(b'rm -f /tmp/a\n')
res = []
res.append(('other script with a deny word: refused, nothing sent', go(['10.4.42.241', '--script', str(other)])[0] == 2 and not calls))
res.append(('plain script that is not pinned: refused, nothing sent', go(['10.4.42.241', '--script', str(plain)])[0] == 2 and not calls))
res.append(('host 243: refused', go(['10.4.42.243', '--script', str(pin)])[0] == 2 and not calls))
rc, out = go(['10.4.42.241', '--script', str(pin)])
res.append(('pinned script: sent once, bytes as the file, log written', rc == 0 and len(calls) == 1 and calls[0][1] == pin.read_bytes() and (W.LOG / '0001_10.4.42.241' / 'meta.json').exists() and '[ssh_log] #1 host=10.4.42.241 rc=0' in out))
W.PINNED[hashlib.sha256(pinrm.read_bytes()).hexdigest()] = 't2'
n = len(calls)
res.append(('pinned script with rm outside the allowed dirs: still refused', go(['10.4.42.241', '--script', str(pinrm)])[0] == 2 and len(calls) == n))
try:
    go(['10.4.42.241', '--cmd', 'echo'])
    res.append(('--cmd is not accepted', False))
except SystemExit as e:
    res.append(('--cmd is not accepted', e.code == 2))
for name, ok in res: print('PASS' if ok else 'FAIL', name)
print('RESULT', 'PASS' if all(ok for _, ok in res) else 'FAIL', len(res))
real_pin = 'ce2a93552f3dedf067f68e9b48a58aa2a01645d716d06ea2efcbef1f9dc3fa6d'
import importlib
spec2 = importlib.util.spec_from_file_location('w2', 'ssh_log_pinned_cl613.py'); W2 = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(W2)
print('PASS' if list(W2.PINNED) == [real_pin] else 'FAIL', 'PINNED is exactly the installer r2 SHA', list(W2.PINNED))
