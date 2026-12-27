"""07 is refused in the label-free pass while 06 and 08 go on: the parent writes EXIT_07 only when 06 has ended."""
from common_t import *
import hashlib
Q = HERE.parents[2] / 'first_read_final'
O = out_dir('live4')
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code'), str(Q.parent / 'first_read_fields')]
import issue41
H = lambda b: hashlib.sha256(b).hexdigest()
hooks = Q / 'rehearsal/hooks41.py'
release, sha = issue41.issue(O / 'issue', Q / 'code', J(BASE / 'varied_ppp/parts.json'), root=str(O / 'root'), run='live4', poll_seconds=.5, rehearsal=dict(
    root=str(HERE.parents[1]), files='disk', module=dict(path=str(hooks), sha256=H(hooks.read_bytes())), args=dict(faults={'prelabel_20261007': ['types']}, generated='none', note=str(O / 'opened.txt'))))
a = O / 'root/admin'
p = subprocess.Popen([PY, '-B', '-s', str(Q / 'code/parent41.py'), str(release), sha, 'prelabel'], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
t0 = time.time()
while p.poll() is None and not ((a / 'prelabel_20261007_01.out').exists() and b'refused' in (a / 'prelabel_20261007_01.out').read_bytes()):
    time.sleep(.1)
time.sleep(1.5)
print('%.1f s: parent runs' % (time.time() - t0), p.poll() is None, 'EXIT_07', (a / 'EXIT_prelabel_20261007_01.json').exists(), '.out of 07:', (a / 'prelabel_20261007_01.out').read_text()[:140])
look41.processes = lambda: {argv(O / 'root', 'prelabel_%s_01' % s) for s in ('20261006', '20261008')}
lines, codes, _ = look41.look(O / 'root')
print('codes', codes)
print('\n'.join('  | ' + x for x in lines))
p.communicate()
print('%.1f s: parent ended, rc' % (time.time() - t0), p.returncode)
lines, codes, _ = look41.look(O / 'root')
print('codes', codes)
print('\n'.join('  | ' + x for x in lines))
