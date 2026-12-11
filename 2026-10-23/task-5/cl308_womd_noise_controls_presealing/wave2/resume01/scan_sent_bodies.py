"""Rule 12, addition for what scan_commands_since.py does not reach (audit F08): script bodies and sent request bodies.

usage: scan_sent_bodies.py START_LOCAL     e.g. 20261123_001900
Scope, inside this task only: resume01/*.sh and *.py changed since START; records/watch*/ instances and
records/review_*/REQUEST.sh changed since START.  Broader patterns than the old scanner.  Prints raw lines; judges
nothing.  The patterns are first shown to fire on fixed positive strings (none is executed); exit 1 if one does not.
"""
import datetime
import hashlib
import pathlib
import re
import sys

W = pathlib.Path(__file__).resolve().parent.parent
if len(sys.argv) != 2:
    sys.exit('usage')
since = datetime.datetime.strptime(sys.argv[1], '%Y%m%d_%H%M%S').timestamp()
PAT = [
    ('DELETE', r'(?<![\w-])(rm|rmdir|unlink|Remove-Item)\s|rmtree|\.(unlink|rmdir)\(|os\.remove\(|-delete\b|["\']rm["\']'),
    ('MOVE', r'(?<![\w-])(mv|Move-Item)\s|os\.(replace|rename)\(|shutil\.move'),
    ('OVERWRITE', r'\bsed\s+-i|(?<![\w-])(cp|tee|truncate|Copy-Item|Set-Content|Clear-Content|Out-File)\s|shutil\.copy'
                  r'|write_(bytes|text)\(|open\([^)\n]*["\'][wa]b?\+?["\']|\.open\(["\'][wa]|O_TRUNC'),
    ('SIGNAL', r'(?<![\w-])(kill|pkill|killall|taskkill|Stop-Process)\s|os\.kill\(|\.(terminate|kill|send_signal)\('),
    ('REDIRECT', r'(?<![-=<\[])(&>|[12]?>>?)\s*(?!/dev/null|&)["\'~$/.][^\s]*'),
]
POS = [('DELETE', "find x -delete"), ('DELETE', "subprocess.run(['rm','-f',p])"), ('MOVE', 'shutil.move(a, b)'),
       ('OVERWRITE', "p.open('w')"), ('OVERWRITE', "open(p, 'a')"), ('OVERWRITE', 'Clear-Content x'),
       ('SIGNAL', 'p.kill()'), ('SIGNAL', 'p.send_signal(9)'), ('REDIRECT', 'echo x 2> ~/f'), ('REDIRECT', "echo x &> 'f'")]
missed = [(k, s) for k, s in POS if not re.search(dict(PAT)[k], s)]
print('pattern self-test: %d strings, missed %s' % (len(POS), missed))
if missed:
    sys.exit(1)
files = [p for g in ('resume01/*.sh', 'resume01/*.py', 'records/watch/*.sh', 'records/watch_w2b/*.sh',
                     'records/review_*/REQUEST.sh') for p in W.glob(g) if p.stat().st_mtime >= since]
total = 0
for p in sorted(files):
    data = p.read_bytes()
    print('#', p.relative_to(W).as_posix(), hashlib.sha256(data).hexdigest())
    if p.name == pathlib.Path(__file__).name:
        print('  (this scanner: its own patterns are not printed)')
        continue
    for n, line in enumerate(data.decode('utf-8', 'replace').split('\n'), 1):
        kinds = [k for k, rx in PAT if (k != 'REDIRECT' or p.suffix == '.sh') and re.search(rx, line)]
        if kinds:
            total += 1
            print('   %s line %d | %s' % ('+'.join(kinds), n, line.strip()[:200]))
print('files %d, flagged lines %d' % (len(files), total))
print('not covered: the main transcript (scan_commands_since.py), agent calls (scan_agent_calls_02.py), shared wrappers')
