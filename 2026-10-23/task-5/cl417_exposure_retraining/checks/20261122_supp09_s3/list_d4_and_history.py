"""Listing for the section 3.1 stop report.  It gives no verdict, changes no verdict, collects nothing from 241 and re-runs no check.

1. D4: the specific items, read from the first saved verify.json (check discipline rule 1, "list the specific items").
2. The entry source lines that write the field, with file:line and the file's SHA next to its manifest SHA.
3. The edit history of make_payload_cl417.py and run_start_241.py: snapshots, tool calls from the session record, diffs.

usage: python -I -B list_d4_and_history.py OUT_TXT OUT_DIFF"""
import datetime, difflib, hashlib, json, os, re, sys

out_txt, out_diff = sys.argv[1:]
T5 = 'D:/Codex/2026-10-23/task-5/'
C = T5 + 'cl417_exposure_retraining/'
D = C + 'checks/20261122_supp09_s3/'
HOME = 'C:/Users/12254/.claude/'
SID = '8b03a9f6-435a-4847-995f-d13142dfcada'
FH = HOME + 'file-history/' + SID + '/'
J = HOME + 'projects/D--Codex-NewsLab-RTX5090----/' + SID + '.jsonl'
TZ = datetime.timezone(datetime.timedelta(hours=8))

sha = lambda b: hashlib.sha256(b).hexdigest()
rd = lambda p: open(p, 'rb').read()
lines = []


def say(*a):
    lines.append(' '.join(str(x) for x in a))


say('CL417 supplement 09 section 3.1 listing (no verdict)')
say('script_sha256', sha(rd(__file__)))
for n in ('collected.txt', 'verify.txt', 'verify.json', 'frozen.sha256', 'regen.txt'):
    say('input', n, sha(rd(D + 'records/v31/' + n)))

say('')
say('## 1 D4 as saved in the first output')
doc = json.loads(rd(D + 'records/v31/verify.json').decode('utf-8'))
for r in doc['results']:
    if r['pass'] is False:
        say('failed check', r['id'], '|', r['title'], '| items compared', r['compared'], '| items mismatched', len(r['mismatches']))
        for m in r['mismatches']:
            exp, got = json.loads(m['expected']), json.loads(m['found'])
            say(' item', m['item'], '| keys expected', len(exp), '| keys found', len(got))
            for k in sorted(set(exp) | set(got)):
                tag = 'only_in_expected' if k not in got else 'only_in_found' if k not in exp else 'equal' if exp[k] == got[k] else 'different_value'
                say('  %-17s %-50s expected=%s found=%s' % (tag, k, exp.get(k, '<absent>'), got.get(k, '<absent>')))

say('')
say('## 2 entry source, quoted')
rel = 'rev11/src/train_entry.py'
src = rd(T5 + 'cl117_port_entry/' + rel)
man = {}
for ln in rd(T5 + 'cl117_port_entry/DELIVERY_MANIFEST_CL117.sha256').decode('utf-8').splitlines():
    if ln.strip():
        h, n = ln.split(None, 1)
        man[n.lstrip('*').strip()] = h
say('file', rel, 'sha', sha(src), 'manifest', man.get(rel))
text = src.decode('utf-8').split('\n')
for a, b in ((261, 274), (431, 431), (535, 538), (548, 551), (645, 648), (760, 764), (704, 707)):
    for i in range(a, b + 1):
        say('  train_entry.py:%d | %s' % (i, text[i - 1].rstrip()))
    say('  --')

say('')
say('## 3 edit history')
FILES = [('make_payload_cl417.py', '569edbc232d6eb78', range(2, 7), 5), ('run_start_241.py', '5656cdd2fd61ee92', range(2, 9), 3)]
diffs = []
for name, fid, versions, delivered in FILES:
    say('file launch/' + name)
    for v in versions:
        p = FH + '%s@v%d' % (fid, v)
        say('  snapshot v%d saved=%s bytes=%d sha=%s%s' % (v, datetime.datetime.fromtimestamp(os.path.getmtime(p), TZ).isoformat(timespec='seconds'),
                                                       os.path.getsize(p), sha(rd(p)), ' (launch manifest)' if v == delivered else ''))
    cur = C + 'launch/' + name
    say('  current    saved=%s sha=%s' % (datetime.datetime.fromtimestamp(os.path.getmtime(cur), TZ).isoformat(timespec='seconds'), sha(rd(cur))))
    a = rd(FH + '%s@v%d' % (fid, delivered)).decode('utf-8').splitlines()
    b = rd(cur).decode('utf-8').splitlines()
    d = list(difflib.unified_diff(a, b, 'launch manifest: ' + name, 'current: ' + name, lineterm='', n=1))
    say('  diff from launch manifest to current: +%d -%d lines' % (sum(1 for x in d if x.startswith('+') and not x.startswith('+++')),
                                                                 sum(1 for x in d if x.startswith('-') and not x.startswith('---'))))
    diffs += d + ['']


def local(ts):
    return datetime.datetime.fromisoformat(ts.replace('Z', '+00:00')).astimezone(TZ).strftime('%m-%d %H:%M:%S')


say('tool calls in the session record that write either file, or run the generator for M_X')
WRITE = re.compile(r"sed\s+-i|open\([^)]*,\s*['\"][wax]|write_text|write_bytes|(?<![0-9&])>\s*[^&|;\s]*(make_payload_cl417|run_start_241)\.py|\bcp\s")
seen, results = set(), {}
calls = []
for no, raw in enumerate(rd(J).decode('utf-8', 'replace').split('\n'), 1):
    try:
        rec = json.loads(raw)
    except ValueError:
        continue
    content = (rec.get('message') or {}).get('content') if isinstance(rec, dict) else None
    if not isinstance(content, list):
        continue
    for c in content:
        if not isinstance(c, dict):
            continue
        if c.get('type') == 'tool_result':
            results[c.get('tool_use_id')] = bool(c.get('is_error'))
        if c.get('type') != 'tool_use' or c['id'] in seen:
            continue
        seen.add(c['id'])
        calls.append((no, rec.get('timestamp', ''), c))
for no, ts, c in calls:
    inp = c.get('input') or {}
    base = os.path.basename(str(inp.get('file_path', '')).replace('\\', '/'))
    err = ' ERROR' if results.get(c['id']) else ''
    if c['name'] in ('Write', 'Edit', 'NotebookEdit') and base in ('make_payload_cl417.py', 'run_start_241.py'):
        body = inp.get('new_string', inp.get('content', ''))
        say('  L%d %s %s%s %s | first new line: %s' % (no, local(ts), c['name'], err, base, (body.strip().split('\n') or [''])[0][:120]))
    elif c['name'] in ('Bash', 'PowerShell'):
        cmd = inp.get('command', '')
        named = 'make_payload_cl417' in cmd or 'run_start_241' in cmd
        if named and WRITE.search(cmd):
            say('  L%d %s shell, possible write%s | %s' % (no, local(ts), err, cmd.replace('\n', ' \\n ')[:230]))
        if 'make_payload_cl417.py' in cmd and '--arm mx' in cmd and 'mx_r2' in cmd:
            say('  L%d %s shell, runs generator for mx_r2%s | %s' % (no, local(ts), err, cmd.replace('\n', ' \\n ')[:330]))
OUT = C + 'launch/out_r2/241/00000000_04_00.0/cl417-mx-s20261007-v2/'
for n in ('job_payload.json', 'start_241.sh', 'MADE.json'):
    say('  built %s saved=%s sha=%s' % (n, datetime.datetime.fromtimestamp(os.path.getmtime(OUT + n), TZ).isoformat(timespec='seconds'), sha(rd(OUT + n))))
rr = json.loads(rd(C + 'evidence/start_mx-v2/run_record.json').decode('utf-8'))
say('  sent start=%s end=%s script_sha256=%s job_pid=%s' % (rr['start'], rr['end'], rr['script_sha256'], rr['job_pid']))
say('listing_end')

for path, body in ((out_txt, lines), (out_diff, diffs)):
    with open(path, 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(body) + '\n')
