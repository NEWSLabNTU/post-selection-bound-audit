"""release41.check on a complete made-up release with owner, mode and links as on Linux (stand-ins), root and spare given, and the
same questions the start asks (store41.private through parent41.prepare). usage: posix_private.py"""
import sys, os, json, stat, time, socket
from pathlib import Path
W = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w')
sys.path[:0] = [str(W / 'next5/code'), str(W / 'next5/rehearsal')]
import store41, release41, issue41, common41 as c
here = Path(__file__).resolve().parent
k = 1
while (here / ('p_%02d' % k)).exists(): k += 1
base = here / ('p_%02d' % k); base.mkdir()
(base / 'above').mkdir(); (base / 'spare').mkdir()
parts = json.loads((W / 'run41/v2/varied_ppp/parts.json').read_text('utf-8'))
root = base / 'above/root'
path, sha = issue41.issue(base / 'issue', W / 'next5/code', parts, root=str(root), spare_root=str(base / 'spare'), run='x')
modes = {}
store41.owned = lambda st, mode: modes.get(st.st_ino, 0o700 if stat.S_ISDIR(st.st_mode) else 0o600) == mode
def ask(label, now=None):
    try:
        release41.check(path, sha, now_ns=now or time.time_ns(), code_root=c.HERE, host=socket.gethostname(), uid=0, interpreter=Path(sys.executable))
        print(label, '-> accepted')
    except Exception as e:
        print(label, '->', type(e).__name__, e)
ask('both 0700')
ino = os.lstat(base / 'above').st_ino
for m in (0o755, 0o2700):
    modes[ino] = m; ask('folder above root %o' % m)
modes.clear()
modes[os.lstat(base / 'spare').st_ino] = 0o755; ask('spare 755'); modes.clear()
late = time.time_ns() + 10 ** 16
ask('after the end, no root', late)
(root / 'admin').mkdir(parents=True); (root / 'admin/RELEASE.json').write_bytes(Path(path).read_bytes())
ask('after the end, root made, nothing read', late)
(root / 'admin/ACCESS_20261006.jsonl').write_bytes(b'x\n')
ask('after the end, 06 has its access record', late)
(root / 'admin/RELEASE.json').write_bytes(b'{}\n')
ask('access record there, but the root is of another release', late)
