"""Post-run reading of rehearsal_01's saved output.  It changes no verdict and reruns no case.

Lists, per printed case, the kind of reason that was saved, and compares the one unfrozen helper with the bytes this session wrote.

usage: python -I -B audit_rehearsal_01.py CHECK_DIR SESSION_JSONL"""
import collections, datetime, hashlib, json, os, re, sys

D, record = sys.argv[1:]
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
groups = collections.OrderedDict()
verdicts = collections.Counter()
with open(os.path.join(D, 'records', 'rehearsal_01', 'output.txt'), encoding='utf-8') as f:
    for line in f:
        m = re.match(r'^(PASS|FAIL) (\d{3}) (.*?)(?: \| (.*))?$', line.rstrip('\n'))
        if not m:
            continue
        verdict, num, name, note = m.groups()
        verdicts[verdict] += 1
        if not note:
            kind = 'no reason printed'
        elif note.startswith('the gate failed:'):
            kind = "watcher's catch-all (the gate failed)"
        elif note.startswith('M_X ended '):
            kind = 'non-success state named'
        elif note.startswith('terminal record '):
            kind = 'record malformed, unreadable or not regular'
        elif note.startswith('M_X job '):
            kind = 'job gone without a record'
        elif note.startswith('STOP'):
            kind = 'script STOP line'
        else:
            kind = 'other printed reason'
        groups.setdefault(kind, []).append((verdict, num, note))
print('cases', sum(verdicts.values()), dict(verdicts))
for kind, rows in groups.items():
    print('GROUP %s: %d: %s' % (kind, len(rows), ' '.join(n for _, n, _ in rows)))
for verdict, num, note in groups.get("watcher's catch-all (the gate failed)", []):
    print('CATCH-ALL %s %s %s' % (verdict, num, note))
print('scope: printed lines only; the 110-character notes; the per-case observations were not saved and cannot be audited')

helper = 'wsl_rehearsal.sh'
written = []
with open(record, encoding='utf-8', errors='replace') as f:
    for line in f:
        if helper not in line or '"tool_use"' not in line:
            continue
        try:
            rec = json.loads(line)
        except ValueError:
            continue
        for c in (rec.get('message') or {}).get('content') or []:
            if isinstance(c, dict) and c.get('type') == 'tool_use' and c.get('name') in ('Write', 'Edit') and str(c['input'].get('file_path', '')).endswith(helper):
                written.append((rec.get('timestamp'), c['name'], c['input'].get('content', '').encode('utf-8')))
path = os.path.join(D, helper)
with open(path, 'rb') as f:
    now = f.read()
print('HELPER sha256_now', hashlib.sha256(now).hexdigest())
print('HELPER mtime', datetime.datetime.fromtimestamp(os.path.getmtime(path)).isoformat())
for at, tool, data in written:
    print('HELPER %s at_utc=%s sha256=%s equals_file_now=%s' % (tool, at, hashlib.sha256(data).hexdigest(), data == now))
