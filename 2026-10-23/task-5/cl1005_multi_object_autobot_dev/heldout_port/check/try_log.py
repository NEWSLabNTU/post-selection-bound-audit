"""Local cases of ho_access_log.py on temporary copies of the real log (which is only read).  usage: try_log.py READER REAL_LOG NEW_DIR"""
import hashlib, json, os, shutil, subprocess, sys
reader, real, d = sys.argv[1:]
H = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
tool = os.path.dirname(os.path.abspath(__file__)) + '/../code/launch/ho_access_log.py'
os.mkdir(d)
before = H(open(real, 'rb').read())
res = []


def run(name, want, *a):
    r = subprocess.run([sys.executable, '-B', tool, *a], capture_output=True, text=True, encoding='utf-8', env=dict(os.environ, PYTHONIOENCODING='utf-8'))
    res.append(r.returncode == want)
    print('OK     ' if r.returncode == want else 'NOT OK ', name, 'rc', r.returncode, 'expected', want, r.stdout.split('\n')[0][:120], r.stderr[-200:])


log, T = d + '/log.md', '2026-12-14 14:30:00 +0800'
shutil.copyfile(real, log)
S = lambda rec, line, t=T, rel='a' * 64: ('start', reader, log, t, rel, 'b' * 64, d + '/' + rec, d + '/' + line)  # noqa: E731
run('start with a wrong time form', 3, *S('r0', 'l0', t='14:30'))
run('start with a short digest', 3, *S('r1', 'l1', rel='a' * 63))
res.append(H(open(log, 'rb').read()) == before)
run('start', 0, *S('r2', 'l2'))
run('second start', 3, *S('r3', 'l3'))
sha = H(open(d + '/l2', 'rb').read().rstrip(b'\n'))
fin = {'exit_code': 0, 'windows_read': 4817, 'time': '2026-12-14T15:30:00+0800'}
json.dump(fin, open(d + '/DONE.json', 'w'))
P = lambda s, rc: json.dump({'run': {'shared_log_start_line_sha256': s}, 'final_record': {'sha256': H(open(d + '/DONE.json', 'rb').read())}, '4_exit': {'raw': rc}}, open(d + '/POST.json', 'w'))  # noqa: E731
E_ = lambda rec, s: ('end', reader, log, s, d + '/' + rec, d + '/POST.json', d + '/DONE.json')  # noqa: E731
P(sha, 4); run('end, evidence exit differs', 3, *E_('e0', sha))
P('c' * 64, 0); run('end, evidence of another start', 3, *E_('e1', sha))
P(sha, 0); run('end, another start line named', 3, *E_('e2', 'c' * 64))
run('end', 0, *E_('e3', sha))
run('second end', 3, *E_('e4', sha))
new = open(log, 'rb').read()
log = d + '/log2.md'
shutil.copyfile(real, log)
run('start of a run that never starts', 0, *S('s2', 'm2'))
sha = H(open(d + '/m2', 'rb').read().rstrip(b'\n'))
for nm, o, want in (('report not shown', '未知', 3), ('report shown', 0, 0)):
    json.dump({'report': 'not_started', 'label_openings': o, 'items': {'x': True}, 'written': '2026-12-14T15:00:00+08:00', 'run': {'shared_log_start_line_sha256': sha}}, open(d + '/NS.json', 'w'))
    run('end without a start, ' + nm, want, 'end', reader, log, sha, d + '/n%s' % want, '--not-started', d + '/NS.json')
print(open(log, encoding='utf-8').read().splitlines()[-1])
res += [new.startswith(open(real, 'rb').read()), H(open(real, 'rb').read()) == before]
print(new[len(open(real, 'rb').read()):].decode('utf-8'))
print('PASS' if all(res) else 'FAIL', 'real log unchanged', before)
