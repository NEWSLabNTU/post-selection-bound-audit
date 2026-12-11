"""Correction note 3.2: one row per send that really happened (the 12 evidence records), matched to the tool call that made it.

Supersedes only the invocation table (section A) of checks/20261122_cl514/records/sends_01/SUMMARY.txt, which counted API copies of two
calls and took the text of line 1970 for something that had run; that file stays as it is.  The deny marks come from that file's
section B.  Matching rule, fixed before the run: the last timed call invoking that target at most 10 s before the recorded send.

usage: python -I -B runner_table.py"""
import datetime, glob, hashlib, json, os, re, sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
C = 'D:/Codex/2026-10-23/task-5/cl417_exposure_retraining/'
J = 'C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/8b03a9f6-435a-4847-995f-d13142dfcada.jsonl'
TZ = datetime.timezone(datetime.timedelta(hours=8))
with open(C + 'checks/20261122_cl514/records/sends_01/SUMMARY.txt', 'rb') as f:
    raw = f.read()
print('input sends_01/SUMMARY.txt %s' % hashlib.sha256(raw).hexdigest())
marks = {}
name = None
for ln in raw.decode('utf-8').split('\n'):
    m = re.match(r'\d\d (start_\S+) ', ln)
    if m:
        name = m.group(1)
        marks[name] = {}
    elif name and ln.startswith('    as sent: '):
        marks[name]['sent'] = 'REFUSED' in ln
        marks[name]['why'] = ln.split('REFUSED ', 1)[1].strip() if 'REFUSED' in ln else '-'
    elif name and ln.startswith('    with --allow-term-own: '):
        marks[name]['term'] = 'REFUSED' in ln
    elif name and ln.startswith('    encoded bodies: '):
        marks[name]['inner'] = not ln.rstrip().endswith(': none')
invocations, edits = [], []
EDIT = re.compile(r"p='run_start_241\.py'.*?open\(p,\s*'w'", re.S)
with open(J, 'rb') as f:
    for no, line in enumerate(f.read().decode('utf-8', 'replace').split('\n'), 1):
        try:
            rec = json.loads(line)
        except ValueError:
            continue
        content = (rec.get('message') or {}).get('content') if isinstance(rec, dict) else None
        if not isinstance(content, list) or not rec.get('timestamp'):
            continue
        when = datetime.datetime.fromisoformat(rec['timestamp'].replace('Z', '+00:00')).timestamp()
        for c in content:
            if not isinstance(c, dict) or c.get('type') != 'tool_use':
                continue
            inp = c.get('input') or {}
            if c.get('name') in ('Edit', 'Write') and str(inp.get('file_path', '')).replace('\\', '/').endswith('/launch/run_start_241.py'):
                edits.append((when, no))
            if c.get('name') == 'Bash':
                cmd = inp.get('command', '')
                for m in re.finditer(r'python -B run_start_241\.py ([a-z0-9-]+)', cmd):
                    invocations.append((when, no, m.group(1), bool(EDIT.search(cmd[:m.start()]))))
rows = []
for p in glob.glob(C + 'evidence/start_*/run_record.json'):
    with open(p, encoding='utf-8') as f:
        d = json.load(f)
    t = datetime.datetime.fromisoformat(d['start']).timestamp()
    hit = [x for x in invocations if x[2] == d['target'] and 0 <= t - x[0] <= 10]
    if not hit:
        sys.exit('STOP: no call for ' + p)
    rows.append((t, os.path.basename(os.path.dirname(p)), hit[-1], d))
rows.sort(key=lambda r: r[0])
same = refused = term = inner = either = 0
used = set()
for k, (t, name, (when, no, target, edited), d) in enumerate(rows, 1):
    m = marks[name]
    used.add(no)
    same += edited
    refused += m['sent']
    term += m['term']
    inner += m['inner']
    either += m['sent'] or m['inner']
    how = 'same call' if edited else 'edit calls just before: %s' % ','.join(str(n) for w, n in edits if 0 <= when - w <= 30)
    print('SEND %02d %s L%d %s rc=%s sha=%s pin_set=%s refused_as_sent=%s refused_allow_term=%s encoded_body_refused=%s'
          % (k, datetime.datetime.fromtimestamp(t, TZ).strftime('%m-%d %H:%M:%S'), no, name, d['rc'], d['script_sha256'][:8], how, m['sent'], m['term'], m['inner']))
print('TOTAL sends=%d pin_edited_in_same_call=%d refused_as_sent=%d refused_with_allow_term=%d encoded_body_refused=%d either=%d' % (len(rows), same, refused, term, inner, either))
print('CALLS_THAT_SENT_NOTHING %s' % sorted({n for w, n, g, e in invocations if n not in used and w < rows[-1][0] + 60}))
