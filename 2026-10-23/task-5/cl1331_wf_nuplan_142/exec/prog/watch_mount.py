"""PC. Looks at the Lab Drive mount on both hosts every GAP seconds and ends when one is down.
usage: python watch_mount.py PUMP.json LOG.txt [GAP_SECONDS] [ROUNDS] [FOLDER, for the must-fail case]
Read only. A host that does not answer over SSH is noted and is not counted as a lost mount.
Exit 3: a mount is down, the line says which. Exit 0: ROUNDS reached."""
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pump

P = pump.Pump(sys.argv[1])
P.req = P.req / 'mount_watch'
P.req.mkdir(exist_ok=True)
gap = float(sys.argv[3]) if len(sys.argv) > 3 else 120
rounds = int(sys.argv[4]) if len(sys.argv) > 4 else 10 ** 9
D = sys.argv[5] if len(sys.argv) > 5 else '/home/thsxw/labdrive_home'
TEXT = ('t=$(findmnt -no FSTYPE %s); n=$(timeout 25 ls %s 2>/dev/null | wc -l)\n'
        'if [ "$t" = fuse.sshfs ] && [ "$n" -gt 0 ]; then echo MOUNT up $n; else echo MOUNT down "$t" $n; fi\n' % (D, D))


def look(h):
    try:
        out = P.sh(h, TEXT, 'mount', 45)
    except SystemExit:
        return 'no ssh'
    got = [x for x in out.splitlines() if x.startswith('MOUNT ')]
    return got[0] if got else 'no ssh'


def say(*a):
    line = ' '.join((time.strftime('%F %T'),) + a)
    print(line, flush=True)
    with open(sys.argv[2], 'a', encoding='utf-8') as f:
        f.write(line + '\n')


before = None
for _ in range(rounds):
    with ThreadPoolExecutor(2) as pool:
        s = dict(zip(('142', '241'), pool.map(look, ('142', '241'))))
    now = {h: ' '.join(v.split()[:2]) for h, v in s.items()}
    if now != before:
        say(str(s))
        before = now
    if 'MOUNT down' in now.values():
        say('LAB DRIVE DOWN', str(s))
        sys.exit(3)
    time.sleep(gap)
