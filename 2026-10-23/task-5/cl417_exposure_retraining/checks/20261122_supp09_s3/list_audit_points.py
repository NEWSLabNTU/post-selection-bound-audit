"""Listing after the independent audit, so that each audit point used in the stop report is read from the saved files.
It gives no verdict, changes no verdict, re-runs no check and reads nothing from 241.

usage: python -I -B list_audit_points.py OUT_TXT"""
import base64, collections, difflib, glob, hashlib, json, os, re, sys

out = sys.argv[1]
T5 = 'D:/Codex/2026-10-23/task-5/'
C = T5 + 'cl417_exposure_retraining/'
D = C + 'checks/20261122_supp09_s3/'
HOME = 'C:/Users/12254/.claude/'
SID = '8b03a9f6-435a-4847-995f-d13142dfcada'
FH = HOME + 'file-history/' + SID + '/'
J = HOME + 'projects/D--Codex-NewsLab-RTX5090----/' + SID + '.jsonl'
sha = lambda b: hashlib.sha256(b).hexdigest()
rd = lambda p: open(p, 'rb').read()
lines = []


def say(*a):
    lines.append(' '.join(str(x) for x in a))


files, procs, blobs, opened, pyc, links = {}, {}, {}, [], [], {}
host = None
for ln in rd(D + 'records/v31/collected.txt').decode('utf-8', 'replace').splitlines():
    t, _, rest = ln.partition('|')
    p = rest.split('|')
    if t == 'HOST':
        host = p
    elif t == 'FILE':
        files[p[5]] = float(p[3])
    elif t == 'LINK':
        links[p[6]] = p[5]
    elif t == 'PROC':
        procs[p[0]] = int(p[3])
    elif t == 'BLOB':
        blobs[p[0]] = base64.b64decode(p[2])
    elif t == 'OPENH5':
        opened.append(p)
    elif t == 'PYC':
        pyc.append(p)
start = lambda pid: int(host[2]) + procs[pid] / float(host[3])
DD = '/home/thsxw/cl417_exposure/mx_r2/code/'
say('script_sha256', sha(rd(__file__)))

say('## a. watched deploy files whose ctime is later than the computed process start')
job, entry = start('3011940'), start('3012027')
for p, c in sorted(files.items()):
    if not p.startswith(DD):
        continue
    if (p.endswith('.py') or p.startswith(DD + 'frozen/') or p in (DD + 'job/job.json', DD + 'job/job_payload.json')) and c > job:
        say('  after job start by %.3f s %s' % (c - job, p[len(DD):]))
    if p.startswith(DD + 'configs/') and c > entry:
        say('  after entry start by %.3f s %s' % (c - entry, p[len(DD):]))

say('## b. payload keys outside design 5.3: seed-2 value, M_X v2 value')
s2, v2 = json.loads(blobs['s2.payload']), json.loads(blobs['v2.payload'])
for path in (('corun', 'bus_order'), ('rulings', 'gpu_bus_allowed'), ('corun', 'ruling'), ('corun', 'start_record'), ('local_budget_basis',), ('cl417',)):
    a, b = s2, v2
    for k in path:
        a = a.get(k) if isinstance(a, dict) else None
        b = b.get(k) if isinstance(b, dict) else None
    say('  .' + '.'.join(path))
    say('     seed2', json.dumps(a, sort_keys=True, ensure_ascii=False))
    say('     mx_v2', json.dumps(b, sort_keys=True, ensure_ascii=False))
job_src = rd(C + 'launch/job_formal_local.py').decode('utf-8').split('\n')
say('  job_formal_local.py sha', sha(rd(C + 'launch/job_formal_local.py')))
for i, ln in enumerate(job_src, 1):
    if re.search(r"\[['\"]corun['\"]\]|\bCORUN\b|get\(['\"]corun['\"]", ln):
        say('     job_formal_local.py:%d | %s' % (i, ln.strip()[:170]))

say('## c. bytecode and source scope')
for d, n in sorted(collections.Counter(os.path.dirname(p[2]) for p in pyc).items()):
    say('  pyc %d in %s' % (n, d))
common = json.loads(blobs['s2.payload'])['common']
say('  bound_source', json.dumps(sorted(common['bound_source_sha256'])))
say('  bound_import', json.dumps(sorted(common['bound_import_sha256'])))
say('  exceptions', json.dumps(sorted(e['real_path'] for e in common['approved_environment_exceptions'])))

say('## d. open h5 in the snapshot')
roots = collections.Counter(os.path.basename(os.path.dirname(p[2])) for p in opened)
say('  descriptors', len(opened), 'processes', len(set(p[0] for p in opened)), 'distinct roots', len(roots), json.dumps(sorted(roots)))

say('## e. runner targets added or removed, snapshot by snapshot')
TARGET = re.compile(r'^\s+"([a-z0-9-]+)":\s*\(')
for v in range(3, 8):
    a = rd(FH + '5656cdd2fd61ee92@v%d' % v).decode('utf-8').splitlines()
    b = rd(FH + '5656cdd2fd61ee92@v%d' % (v + 1)).decode('utf-8').splitlines()
    d = [x for x in difflib.unified_diff(a, b, lineterm='', n=0) if x[:1] in '+-' and not x.startswith(('+++', '---'))]
    say('  v%d -> v%d' % (v, v + 1))
    for x in d:
        m = TARGET.match(x[1:])
        if m:
            say('     %s target %s' % (x[0], m.group(1)))
        elif not x[1:].strip().startswith('#'):
            say('     %s other %s' % (x[0], x[1:].strip()[:170]))

say('## f. generator, stage A to launch manifest, full diff')
a = rd(FH + '569edbc232d6eb78@v2').decode('utf-8').splitlines()
b = rd(FH + '569edbc232d6eb78@v5').decode('utf-8').splitlines()
for x in difflib.unified_diff(a, b, 'stage A manifest', 'launch manifest', lineterm='', n=0):
    say('  ' + x)

say('## g. session-record calls cited')
recs = rd(J).decode('utf-8', 'replace').split('\n')
results = {}
for ln in recs:
    try:
        r = json.loads(ln)
    except ValueError:
        continue
    content = (r.get('message') or {}).get('content') if isinstance(r, dict) else None
    for c in content if isinstance(content, list) else ():
        if isinstance(c, dict) and c.get('type') == 'tool_result':
            body = c.get('content')
            results[c.get('tool_use_id')] = body if isinstance(body, str) else json.dumps(body, ensure_ascii=False)
for no, full in ((587, False), (590, False), (1112, False), (1701, True), (1970, False), (2000, False), (2023, False), (2137, False), (2159, False), (2229, True)):
    r = json.loads(recs[no - 1])
    for c in (r.get('message') or {}).get('content') or ():
        if isinstance(c, dict) and c.get('type') == 'tool_use':
            cmd = (c.get('input') or {}).get('command', '')
            say('  L%d time_utc=%s names_runner=%s' % (no, r.get('timestamp'), 'run_start_241' in cmd))
            for x in cmd.split('\n'):
                if full or 'run_start_241' in x:
                    say('     | ' + x[:400])
            res = results.get(c['id'], '')
            if no in (587, 1112):
                say('     result | ' + ' '.join(res.split())[:260])

say('## h. M_Y payloads built for the restart')
for p in sorted(glob.glob(C + 'launch/out_r2/241/*/cl417-my-*/job_payload.json')):
    d = os.path.dirname(p)
    say('  ' + p.replace('\\', '/')[len(C):], 'payload', sha(rd(p)), 'start', sha(rd(d + '/start_241.sh')))
    say('     local_budget_basis', json.dumps(json.loads(rd(p)).get('local_budget_basis'), sort_keys=True))
say('listing_end')
with open(out, 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(lines) + '\n')
