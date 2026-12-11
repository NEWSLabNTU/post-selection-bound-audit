"""CL565 (v3, built by checks/s19_make_transport_v3.py: start/release r4 and the pre-switch look).  CL555 (v2 of checks/s15_transport_v1.py: start and release r3, plus the four read-only scripts of the go-live steps): would remote/ssh142.py put exactly the reviewed bytes of each script on ssh's stdin?  Nothing is sent: subprocess.run and
the log directory of the wrapper are replaced.  Expectations fixed before the first run: request SHA and stdin equal the file; the stop
script is refused without --allow-term-own and passes with it; no other script needs the flag; a script with a foreign signal word is
refused even with the flag."""
import hashlib
import importlib.util
import json
import pathlib
import subprocess
import sys
import types

H = pathlib.Path(__file__).resolve().parent.parent
OUT = H / 'records' / sys.argv[1]
OUT.mkdir()
spec = importlib.util.spec_from_file_location('ssh142', H / 'remote/ssh142.py')
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)
g.LOG = OUT / 'log'
sent = []


def fake(cmd, **kw):
    sent.append((cmd, kw.get('input')))
    return types.SimpleNamespace(returncode=0, stdout=b'', stderr=b'')


g.subprocess = types.SimpleNamespace(run=fake, DEVNULL=subprocess.DEVNULL, TimeoutExpired=subprocess.TimeoutExpired)
bad, n = [], 0


def main(path, flag):
    del sent[:]
    sys.argv = ['ssh142.py', '10.2.15.142', '--script', str(path), '--timeout', '120'] + (['--allow-term-own'] if flag else [])
    return g.main()


def item(name, ok, seen):
    global n
    n += 1
    print('%s %s | observed %s' % ('OK  ' if ok else 'DIFF', name, seen), file=sys.__stdout__, flush=True)
    if not ok:
        bad.append(name)


for rel, flag in (('remote/migrate_v3_2_r2.sh', False), ('remote/stop_v3_1_r2.sh', True), ('remote/start_v3_2_r4.sh', False),
                  ('remote/switch_check_v3_2_r2.sh', False), ('remote/release_hold_r4.sh', False), ('remote/stop_pilot2_monitor_v2.sh', False),
                  ('checks/s11_acceptance_compare_142_v3.sh', False), ('checks/s13_prefreeze_142_v1.sh', False),
                  ('checks/s17_uncertain_142_v1.sh', False), ('checks/s18_env_tmpdir_142_v1.sh', False), ('checks/s11_hold_look_142_v1.sh', False),
                  ('checks/s19_preswitch_look_142_v1.sh', False)):
    data = (H / rel).read_bytes()
    want = hashlib.sha256(data).hexdigest()
    if flag:
        rc = main(H / rel, False)
        item('%s refused without the flag' % rel, rc == 2 and not sent, (rc, len(sent)))
    rc = main(H / rel, flag)
    meta = json.loads(sorted(g.LOG.glob('*/meta.json'))[-1].read_text(encoding='utf-8')) if rc == 0 else {}
    item('%s exact bytes' % rel, rc == 0 and len(sent) == 1 and sent[0][1] == data and meta.get('request_sha256') == want
         and sent[0][0][-1] == 'bash --noprofile --norc -s' and 'BatchMode=yes' in sent[0][0], (rc, want[:16], str(meta.get('request_sha256'))[:16]))
other = OUT / 'foreign_signal.txt'
other.write_bytes(b'kill -9 1\n')
rc = main(other, True)
item('a foreign signal is refused with the flag', rc == 2 and not sent, rc)
print('TRANSPORT items=%d differences=%d %s' % (n, len(bad), bad), file=sys.__stdout__)
raise SystemExit(1 if bad else 0)
