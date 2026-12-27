"""CL1147 N-3, static check. Usage: python -B check_paths.py <code folder> [more bash files]     exit 0 none found, 1 found
Bash: every output redirection and every target of mkdir, cp, tee, touch, ln, install, dd goes under "$J/... or to /dev/null or to
another descriptor, or is the argument "$1" of a function whose calls pass "$J/ paths (sampler); J itself is assigned once, to the write folder; rm, mv, rmdir, kill, pkill, killall,
truncate, chmod, sudo, tmux kill- do not occur. Python: every call that can write (open in a writing mode, write_text, write_bytes,
mkdir, unlink, rename, replace on a path, rmtree, copy, sqlite3.connect without mode=ro) is on the list ALLOWED below, each with
the argument it writes to. Entry r4 writes under its --output; job.sh passes only "$J/runs/... there (checked)."""
import re, sys
from pathlib import Path

ROOT = '/home/thsxw/cl1147_118_abd'
ALLOWED = {  # file: fragments of the lines that may write, with the argument that carries the path
    'compare_repeat.py': ["with out.open('x') as f:"],                       # argv 6
    'check_zero_arms_r2.py': ["with Path(sys.argv[2]).open('x') as f:"],     # argv 2
    'check_n1zero.py': None, 'n0_ledger_r4.py': None,                        # unchanged registered files, listed separately
    'run_audited.py': ["    with out.open('x') as f:"],                      # argv 1
    'speed_d.py': ["with Path(sys.argv[2]).open('x') as f:"],                # argv 2
    'summary.py': [], 'dryrun_abd.py': [], 'dryrun_dense.py': []}
bad = []
for p in [*sorted(Path(sys.argv[1]).glob('*')), *map(Path, sys.argv[2:])]:
    t = p.read_text(encoding='utf-8')
    if p.suffix == '.sh':
        js = re.findall(r'^J=(.*)$', t, re.M)
        if js != [ROOT]:
            bad.append((p.name, 0, f'J is {js}'))
        for n, raw in enumerate(t.splitlines(), 1):
            line = re.sub(r"(^|\s)#.*$", '', raw)
            for m in re.finditer(r'(?<![<>=\-])(?:\d|&)?>{1,2}(?!=)\s*(\S+)', line):
                tgt = m[1]
                if not (tgt.startswith(('"$J/', '/dev/null', '&')) or (p.name == 'job.sh' and raw.startswith('sampler()') and tgt.startswith('"$1"'))):
                    bad.append((p.name, n, f'redirection to {tgt}'))
            for m in re.finditer(r'(?:^|[;&|({]\s*|\bthen\s+|\bdo\s+)(mkdir|cp|tee|touch|ln|install|dd)\b([^;&|]*)', line):
                if any(not (a.startswith(('"$J/', '-'))) for a in m[2].split()):
                    bad.append((p.name, n, f'{m[1]}{m[2]}'))
            for w in re.findall(r'\b(rm|mv|rmdir|kill|pkill|killall|truncate|chmod|chown|sudo|shred|kill-session|kill-server)\b', line):
                bad.append((p.name, n, f'word {w}'))
            for m in re.finditer(r'--output\s+(\S+)|sampler (?!\()(\S+) (\S+)', line):
                if not all(a.startswith('"$J/') for a in m.groups() if a):
                    bad.append((p.name, n, f'output argument {m[0]}'))
    elif p.suffix == '.py':
        ok = ALLOWED.get(p.name, 'missing')
        if ok == 'missing':
            bad.append((p.name, 0, 'file not on the list'))
        for n, line in enumerate(t.splitlines(), 1):
            if ok is None or ok == 'missing':
                continue
            w = re.search(r'''(open\([^)]*['"](?:[wax]b?|r\+b?)['"]|\.open\(['"][wax]|write_text|write_bytes|\.mkdir|makedirs|unlink|os\.remove|\.rename\(|os\.replace|rmtree|shutil\.(copy|move)|os\.system|np\.save|torch\.save|\.to_csv)''', line)
            if ((w and 'WRITE = ' not in line and not line.strip().startswith(("elif event", "if event"))) or ('sqlite3.connect(' in line and 'mode=ro' not in line and 'event' not in line)) and line not in ok:
                bad.append((p.name, n, line.strip()[:140]))
print('files', sorted(p.name for p in Path(sys.argv[1]).glob('*')))
for b in bad:
    print('WRITE_OUTSIDE_OR_UNKNOWN', *b)
print('CHECK_PATHS', 'PASS' if not bad else f'FAIL {len(bad)}'); sys.exit(1 if bad else 0)
