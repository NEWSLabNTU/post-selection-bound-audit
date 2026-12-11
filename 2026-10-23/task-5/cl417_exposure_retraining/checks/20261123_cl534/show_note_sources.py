"""CL534 section 4: the raw sources of the correction note's statements that were not checked when it was delivered.  Prints; judges nothing.

Opened, by name only: the seven ssh_log calls of this task cited in the note's table 4.1 (701, 702, 703, 704, 706, 874, 877) and the named lines
of this session's own record.  The wrapper's log folder is listed for the numbers' folder names only; no other call is opened.

usage: python -I -B show_note_sources.py SESSION_JSONL OUT_DIR"""
import datetime, hashlib, json, os, sys

record, out = sys.argv[1:]
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
PB = 'D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/ssh_log'
CALLS = (701, 702, 703, 704, 706, 874, 877)
LINES = set([1126, 1139, 1738, 1739, 1742, 1743, 1752, 1810, 1868, 2252, 2263, 2306])
for a, b in ((1120, 1128), (1805, 1812), (1962, 1990), (2036, 2040), (2061, 2066), (2090, 2097), (2261, 2264)):
    LINES.update(range(a, b + 1))
names = os.listdir(PB)
for n in CALLS:
    hits = [x for x in names if x.startswith('%04d_' % n)]
    print('SSH %d folders=%s' % (n, hits))
    for h in hits:
        with open(os.path.join(PB, h, 'request.txt'), 'rb') as f:
            req = f.read()
        if b'cl417' not in req.lower() and b'cache_v2' not in req.lower() and b'cl308' not in req.lower():
            print('  not recognisably this task; only its request was opened')
            continue
        for part in ('request.txt', 'stdout.txt', 'stderr.txt', 'meta.json'):
            with open(os.path.join(PB, h, part), 'rb') as f:
                data = f.read()
            with open(os.path.join(out, 'ssh_%04d_%s' % (n, part)), 'xb') as f:
                f.write(data)
            print('  %s bytes=%d sha256=%s' % (part, len(data), hashlib.sha256(data).hexdigest()))


def local(ts):
    if not ts:
        return '?'
    return (datetime.datetime.strptime(ts[:19], '%Y-%m-%dT%H:%M:%S') + datetime.timedelta(hours=8)).strftime('%m-%d %H:%M:%S')


with open(os.path.join(out, 'session_lines.txt'), 'x', encoding='utf-8', newline='\n') as w, open(record, encoding='utf-8', errors='replace') as f:
    for no, ln in enumerate(f, 1):
        if no > max(LINES):
            break
        if no not in LINES:
            continue
        r = json.loads(ln)
        c = (r.get('message') or {}).get('content')
        w.write('##### L%d %s %s\n' % (no, local(r.get('timestamp')), r.get('type')))
        if isinstance(c, str):
            w.write(c[:6000] + '\n')
            continue
        for x in c if isinstance(c, list) else ():
            if not isinstance(x, dict):
                continue
            if x.get('type') == 'text':
                w.write('[text] %s\n' % x['text'][:6000])
            elif x.get('type') == 'tool_use':
                w.write('[call %s] %s\n' % (x['name'], json.dumps(x.get('input'), ensure_ascii=False)[:3000]))
            elif x.get('type') == 'tool_result':
                body = x.get('content') if isinstance(x.get('content'), str) else json.dumps(x.get('content'), ensure_ascii=False)
                w.write('[result] %s\n' % body[:2500])
print('LINES %d written to session_lines.txt' % len(LINES))
