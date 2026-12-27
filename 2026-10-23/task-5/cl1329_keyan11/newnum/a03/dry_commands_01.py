"""PC-only dry check of the parts of pc24.py that a static walk does not reach: the transport modules and their
digest pins, commands() with the pinned ssh.exe and host keys, the word filter on every control document, the
relay constructor's own digest pins. Nothing is sent: admin() is not called, no ssh process is started except
ssh-keygen -F on the local known_hosts file (inside the pinned module).
Usage: python -I -B dry_commands_01.py <T5 root> <build> <verdict file>"""
import hashlib, importlib.util, json, sys
from pathlib import Path

T5 = Path(sys.argv[1]).resolve()
K = T5 / 'cl1329_keyan11/newnum/a03' / sys.argv[2]
KIT = K / 'e9_a03'
sha = lambda b: hashlib.sha256(b).hexdigest()
spec = importlib.util.spec_from_file_location('pc24', KIT / 'pc24.py')
pc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pc)
info = json.loads((K / 'BUILD.json').read_bytes())
pc.u = dict(info['bind'], bundle=info['bundle'], review=sha((K / sys.argv[3]).read_bytes()), verdict=sys.argv[3], seconds=7200,
            issue_by=1, handoff_by=2, terminal_by=3, pairs={s: sha(b'dry' + s.encode()) for s in ('20261006', '20261007', '20261008')})
pc.code = pc.verify()
sys.path[:0] = list(map(str, (pc.C.parent, pc.W, pc.TR, pc.L.parent)))
import pipes_pc as wf, transport, ssh_log
for m, d in ((wf, pc.W), (transport, pc.TR), (ssh_log, pc.L.parent)):
    assert Path(m.__file__).resolve() == d / (m.__name__ + '.py'), m
pc.wf, pc.transport, pc.ssh_log = wf, transport, ssh_log
pc.cached = lambda n: dict(dry=n)
relay, argv, hashes = pc.commands()
for host, c in argv.items():
    print('argv', host, len(c), 'parts, target', c[-2], '| digest', hashes[host][:16])
    assert c[-2] == 'thsxw@' + {'118': '10.2.15.118', '241': '10.4.42.241'}[host]
    assert Path(c[0]) == relay.EXE and all(x in c for x in ('-T', 'BatchMode=yes', 'StrictHostKeyChecking=yes', 'ForwardAgent=no', 'ClearAllForwardings=yes'))
assert sha(Path(relay.relay.__file__).read_bytes()) == relay.RELAY and sha(relay.EXE.read_bytes()) == relay.SSH
print('relay pin ok, ssh.exe pin ok', relay.SSH[:16])
import base64
bad = 0
for i in range(300):
    doc = pc.wire(dict(a=sha(b'%d' % i), b=[sha(b'x%d' % i)] * 30))
    text = "printf '%s' '" + base64.b32encode(doc).decode() + "' | base32 -d | "
    bad += bool(ssh_log.DENY.search(text) or ssh_log.RM.findall(text))
print('control documents hitting the word filter: %d of 300' % bad)
assert bad == 0
print('relay pair: attempt root 118', pc.ROOT['118'], '| 241', pc.ROOT['241'])
print('RESULT PASS')
