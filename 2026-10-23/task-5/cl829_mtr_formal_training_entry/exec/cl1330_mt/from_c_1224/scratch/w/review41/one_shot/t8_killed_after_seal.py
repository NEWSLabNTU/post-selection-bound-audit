"""All ten records of 06 are sealed; the process dies during, or while it waits behind, the acceptance."""
import signal
from kit import *
here = new('killed')
path, sha = issue(here, faults={'seed_20261006': ['full:CHECK:1']})
root = here / 'root'
admin = root / 'admin'
prelabelled(path, sha)
p = run41.entry(path, sha, 'all')
until(admin / 'HOLD_20261006_01.json')
print('     HOLD', J(admin / 'HOLD_20261006_01.json')['state'])
first = p.stdout.readline(), p.stdout.readline()
pid = json.loads(first[1])['pid']
os.kill(pid, signal.SIGTERM)                             # the seed process this driver started, a stand-in for a reboot or the OOM killer
out, _ = p.communicate()
print('     the seed process is gone; exit of the entry', p.returncode)
sealed = [json.loads(x) for x in (admin / 'STORE_20261006.jsonl').read_text().splitlines()]
print('     sealed on disk:', sorted(q.name for q in (root / 'records_20261006/stage_01').iterdir()), '| sealed lines in STORE', sum(x['event'] == 'sealed' for x in sealed))
q = subprocess.run([sys.executable, '-B', '-s', str(Q / 'code/check_records40.py'), str(root / 'records_20261006/stage_01')], capture_output=True)
print('     check_records40 by hand: exit', q.returncode, q.stdout.decode().splitlines()[-1:])
call(path, sha, 'all')
call(path, sha, '20261007')
said(root, '20261007_01.out')
whole = b''.join(f.read_bytes() for f in admin.iterdir() if f.is_file())
print('     item12 (donor digest of item 12a) in any administrative file:', b'item12' in whole)
opened(here)
