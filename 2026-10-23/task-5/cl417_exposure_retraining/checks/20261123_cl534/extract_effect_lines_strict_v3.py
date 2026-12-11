"""v3: v2 cut each printed line at 300 characters and lost four write targets (records/report_review_01, facts-6).  Nothing is cut now; the forms are the same.

v2: v1 treated installer lines 29-401 as one embedded body and so dropped the shell writes at 385 and 395 (seen in effect_lines_strict_01).
Changed before this run: the three embedded bodies by their own ranges.  Forms compared: the same.

CL514 6.4's list in readable form: every line of the watcher, installer, probe and start scripts' plain texts that deletes, moves, overwrites
or appends, signals, or uses sudo.  Literal forms only; no line is dropped by judgement.  The over-reporting listing is records/effects_01/out.

A line that occurs the same in several of the plain start scripts is printed once, with every place it occurs.

usage: python -I -B extract_effect_lines_strict.py PACKAGE_DIR"""
import collections, hashlib, re, sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
pkg = sys.argv[1].replace('\\', '/')
PINS = {}
with open(pkg + '/../../rehearsal_01/package.sha256', 'rb') as f:
    data = f.read()
if hashlib.sha256(data).hexdigest() != 'd9e8decb525dbcfe9c532573497c113950facb45a8caf5c4de2da3dbc536946a':
    sys.exit('STOP: package list')
for ln in data.decode('utf-8').splitlines():
    h, n = ln.split(None, 1)
    PINS[n.lstrip('*').replace('./', '', 1)] = h
BOTH = (('delete', r'\brm\b|\brmdir\b|rmtree|os\.remove\b|\bunlink\b|\.unlink\('),
        ('move', r'\bmv\b|os\.replace\b|os\.rename\b|shutil\.move'),
        ('overwrite_or_append', r"open\([^#]*?,\s*['\"](?:[rbt]*[wa]|r[bt]?\+)|\.write_(?:text|bytes)\(|O_TRUNC|\btruncate\b|\bsed\s+-i|\btee\b"),
        ('signal', r'os\.kill\b|killpg|send_signal|\.terminate\(|\.kill\(|\bkill\b|\bpkill\b|\bkillall\b|signal\.alarm'),
        ('sudo', r'\bsudo\b'))
SHELL = (('overwrite_or_append', r'(?:^|\s)[12]?>>?\s*(?!/dev/null)(?=["\'$/\w.])|\bcp\s|\btee\b'),)
FILES = ('watch_241_v4.py', 'install_watch4_241.sh', 'cpu_probe.py', 'plain/start_241_my_cl526.plain.txt',
         'plain/cl417-my-smokeb2-s20261007-v1.start_241.plain.txt', 'plain/cl417-my-smokeb3-s20261007-v1.start_241.plain.txt')
found = collections.OrderedDict()
for name in FILES:
    with open('%s/%s' % (pkg, name), 'rb') as f:
        data = f.read()
    if hashlib.sha256(data).hexdigest() != PINS[name]:
        sys.exit('STOP: %s is not the package file' % name)
    print('FILE %s %s' % (PINS[name], name))
    embedded = None
    for i, ln in enumerate(data.decode('utf-8').split('\n'), 1):
        if ln.startswith('##### PLAIN TEXT'):
            embedded = 'embedded'
        elif ln.startswith('##### END of'):
            embedded = None
        shell = not name.endswith('.py') and embedded is None
        if name.startswith('install') and (29 <= i <= 384 or 386 <= i <= 394 or 396 <= i <= 401):
            shell = False  # the embedded watcher, probe and pins
        for kind, rx in BOTH + (SHELL if shell else ()):
            if re.search(rx, ln):
                key = (kind, ln.strip())
                found.setdefault(key, []).append('%s:%d%s' % (name.rsplit('/', 1)[-1].replace('.start_241.plain.txt', '').replace('.plain.txt', ''), i, '(embedded)' if embedded else ''))
for kind in ('delete', 'move', 'overwrite_or_append', 'signal', 'sudo'):
    rows = [(k[1], v) for k, v in found.items() if k[0] == kind]
    print('== %s: %d distinct lines, %d places' % (kind, len(rows), sum(len(v) for _, v in rows)))
    for text, where in rows:
        print('  %s' % ', '.join(dict.fromkeys(where)))
        print('      %s' % text)
print('not seen: effects of programs these scripts start, and forms not listed above')
