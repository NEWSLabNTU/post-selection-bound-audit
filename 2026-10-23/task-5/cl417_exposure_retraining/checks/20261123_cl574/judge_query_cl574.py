"""CL574 section 3: judge the saved standard output of the one query on 241.  Written, frozen and rehearsed before the send.

Every expectation comes from a file, read here (rule 7: no reference value is copied by hand):
  the ruling RULING_CL417_STEP4_PRESEND_QUERY.md (f406950a...)  the df rule, the probe's SHA and output prefix, the variable pattern,
                                                                 the LC_ALL exception
  install_watch4_241.sh (cd256a0e...)                            what lines 14-24 test; v3's three paths and SHAs (19-21)
  start_241_my_cl526.sh (fd95500e...)                            the 15 rebuild_cl526_01 paths (136-152); FLOOR, QUOTA (11-12)
  the query file itself                                          its first command; the probe text it embeds
Prints observed beside expected for each item, then the record items (not judged).  Exit 0: every item met; 10: an item not met;
40: the output is incomplete or cannot be parsed, or a source file is not the expected one (no item is judged then).

usage: python -I -B judge_query_cl574.py QUERY_FILE STDOUT_FILE OUT_JSON"""
import hashlib, json, re, sys

T5 = 'D:/Codex/2026-10-23/task-5/'
C = T5 + 'cl417_exposure_retraining/'
RULING = T5 + 'cl574_cl417_my_prelaunch/RULING_CL417_STEP4_PRESEND_QUERY.md'
INST, START, PROBE = C + 'package_my/install_watch4_241.sh', C + 'package_my/start_241_my_cl526.sh', C + 'package_my/cpu_probe.py'
WANT = {RULING: 'f406950a0d3613e4215e1d13d999652358fae3dc63e65bbfbc3f7b342aa04b1c',
        INST: 'cd256a0e750cc78e1fb0b34f6170e140481c28a9532ab236d8d9261aa953ad0d',
        START: 'fd95500e61211271b5fca61d307656300a1d72bf92863b0ef5ab682b3e6b4119',
        PROBE: '3454b2a147f80ef95103e78af9ea32d957f1bfaf9486a665eb28208a263e168d'}
SECTIONS = ['== A1 ', '== A2 ', '== A3 ', '== A4 ', '== B1 ', '== B2 ', '== C ']
sha = lambda b: hashlib.sha256(b).hexdigest()
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
query_path, stdout_path, out_path = sys.argv[1:]
items, record = [], []


def bail(why):
    print('JUDGE ERROR %s' % why)
    with open(out_path, 'x', encoding='utf-8') as f:
        json.dump({'error': why, 'items': items}, f, indent=1)
    sys.exit(40)


def item(iid, ok, expected, observed, source):
    items.append({'id': iid, 'verdict': 'PASS' if ok else 'FAIL', 'expected': expected, 'observed': observed, 'source': source})
    print('ITEM %s %s | expected: %s | observed: %s | source: %s' % (iid, 'PASS' if ok else 'FAIL', expected, observed, source))


src = {}
for p, h in WANT.items():
    with open(p, 'rb') as f:
        src[p] = f.read()
    if sha(src[p]) != h:
        bail('%s is not %s' % (p, h))
with open(query_path, 'rb') as f:
    qbytes = f.read()
query = qbytes.decode('ascii')
ruling = src[RULING].decode('utf-8')
inst = src[INST].decode('utf-8').split('\n')
start = src[START].decode('utf-8').split('\n')
probe_text = src[PROBE].decode('utf-8')


def one(pattern, text, what):
    found = re.findall(pattern, text)
    if len(found) != 1:
        bail('the ruling does not give one %s (%d found)' % (what, len(found)))
    return found[0]


PREFIX = one(r'the output line begins `([^`]+)`', ruling, 'probe prefix')
PROBE_SHA = one(r'expected `([0-9a-f]{64})`\)', ruling, 'probe SHA')
quota_s, floor_s = one(r'available minus ([0-9,]+) \u2265 ([0-9,]+)', ruling, 'df rule')
QUOTA, FLOOR = int(quota_s.replace(',', '')), int(floor_s.replace(',', ''))
PATTERN = one(r'whose name matches `([^`]+)`', ruling, 'variable pattern')
one(r'(for every name matching the pattern except `LC_ALL`, the query shell and PID 3011940 agree)', ruling, 'LC_ALL exception')
PAT = re.compile(PATTERN)
if start[10] != 'FLOOR=%d' % FLOOR or start[11] != 'QUOTA=%d' % QUOTA:
    bail('start:11-12 differ from the ruling\'s df rule: %r %r' % (start[10], start[11]))
if PROBE_SHA != WANT[PROBE]:
    bail('the ruling\'s probe SHA is not cpu_probe.py\'s')
if inst[13] != '[ "$(nice)" = 0 ] || stop "priority is not 0"' or not inst[14].startswith('[ ! -e "$W" ]') \
        or 'pgrep -u "$(id -un)" -f watch_241' not in inst[15] \
        or not inst[16].startswith('for p in my_r2/code my_r2/runtime my_r2/prestart smoke/my_r2_b2 smoke/my_r2_b3; do [ ! -e "$H/$p" ]'):
    bail('install:14-17 are not the lines this judge was written for')
V3 = [ln.split('  ', 1) for ln in inst[18:21]]
PRE = start[135:151]
RB = [ln.split('  ', 1) for ln in PRE if '/home/thsxw/cl417_exposure/rebuild_cl526_01/' in ln]
if len(V3) != 3 or len(RB) != 15:
    bail('v3 or rebuild lines')
PATHS5 = ['my_r2/code', 'my_r2/runtime', 'my_r2/prestart', 'smoke/my_r2_b2', 'smoke/my_r2_b3']

# ---- parse the output
with open(stdout_path, 'rb') as f:
    out = f.read().decode('utf-8', 'replace')
lines = out.split('\n')
if lines and lines[-1] == '':
    lines.pop()


def only(prefix):
    return [ln[len(prefix):] for ln in lines if ln.startswith(prefix)]


for marker in ('Q_BEGIN ', 'Q_END'):
    if sum(1 for ln in lines if ln == marker or (marker.endswith(' ') and ln.startswith(marker))) != 1:
        bail('marker %r is not there exactly once: the output is incomplete' % marker.strip())
pos = []
for s in SECTIONS:
    at = [i for i, ln in enumerate(lines) if ln.startswith(s)]
    if len(at) != 1:
        bail('section %r found %d times' % (s.strip(), len(at)))
    pos.append(at[0])
if pos != sorted(pos) or [i for i, ln in enumerate(lines) if ln == 'Q_END'][0] < pos[-1]:
    bail('sections out of order')
try:
    nvsmi_rc = only('Q_NVSMI_RC=')
    nice = only('A2_NICE|')
    watch4 = only('A2_WATCH4|')
    pg = only('A2_PGREP_RC|')
    pg_hits = only('A2_PGREP_HIT|')
    paths = dict(ln.split('|', 1) for ln in only('A2_PATH|'))
    v3_out = only('A2_V3|')
    v3_rc = only('A2_V3_RC|')
    df = only('A3_DF|')
    job = only('A4_JOB|')
    term = only('A4_TERMINAL|')
    b1 = only('B1|')
    b1_rc = only('B1_RC|')
    sent = only('B2_SENT_SHA|')
    b_begin = [i for i, ln in enumerate(lines) if ln == 'B2_BEGIN']
    b_end = [i for i, ln in enumerate(lines) if ln.startswith('B2_END|')]
    env = [json.loads(ln[6:]) for ln in lines if ln.startswith('C_ENV {')]
    var = [json.loads(ln[6:]) for ln in lines if ln.startswith('C_VAR {')]
except (ValueError, IndexError) as e:
    bail('parse: %r' % (e,))
for name, v in (('Q_NVSMI_RC', nvsmi_rc), ('A2_NICE', nice), ('A2_WATCH4', watch4), ('A2_PGREP_RC', pg), ('A2_V3_RC', v3_rc),
                ('A3_DF', df), ('A4_JOB', job), ('A4_TERMINAL', term), ('B1_RC', b1_rc), ('B2_SENT_SHA', sent)):
    if len(v) != 1:
        bail('%s found %d times' % (name, len(v)))
if len(b_begin) != 1 or len(b_end) != 1 or b_end[0] < b_begin[0]:
    bail('B2 markers')
m_end = re.fullmatch(r'B2_END\|rc=(\d+)\|elapsed_ms=(-?\d+)', lines[b_end[0]])
m_pg = re.fullmatch(r'(\d+)\|user=(.*)', pg[0])
if not m_end or not m_pg or set(paths) != set(PATHS5) or len(paths) != len(only('A2_PATH|')):
    bail('B2_END, A2_PGREP_RC or A2_PATH lines malformed')

# ---- judged items
first = query.split('\n', 1)[0]
item('J00', first == 'nvidia-smi < /dev/null' and nvsmi_rc[0] == '0', "the query's first command is nvidia-smi, and it returned 0",
     'first line %r, rc %s' % (first, nvsmi_rc[0]), 'CL574 s3; brief')
item('J01', nice[0] == '0', 'nice 0', nice[0], 'install:14; CL574 s3 A')
item('J02', watch4[0] == 'absent', 'ctl/watch4 absent', watch4[0], 'install:15; CL574 s3 A')
item('J03', m_pg.group(1) == '1' and not pg_hits, 'pgrep -f watch_241 finds none (rc 1, no hit)',
     'rc %s, hits %s' % (m_pg.group(1), pg_hits or 'none'), 'install:16; CL574 s3 A "no watcher counted"')
for p in PATHS5:
    item('J04 %s' % p, paths[p] == 'absent', 'absent', paths[p], 'install:17; CL574 s3 A')
want_v3 = ['%s: OK' % path for _, path in V3]
item('J05', v3_out == want_v3 and v3_rc[0] == '0', '%s, rc 0' % want_v3, '%s, rc %s' % (v3_out, v3_rc[0]), 'install:19-21, 24; CL574 s3 A')
try:
    avail = int(df[0])
    df_ok = avail - QUOTA >= FLOOR
except ValueError:
    avail, df_ok = df[0], False
item('J06', df_ok, 'available - %d >= %d' % (QUOTA, FLOOR), 'available %s' % avail, 'CL574 s3 A; start:11-12, 27-28')
item('J07', job[0] == 'alive', 'PID 3011940 alive with argv element /home/thsxw/cl417_exposure/mx_r2/code/job_formal_local.py', job[0],
     'CL574 s3 A')
item('J08', term[0] == 'absent', 'mx_r2/code/job/terminal.json absent', term[0], 'CL574 s3 A')
want_rb = ['%s: OK' % path for _, path in RB]
item('J09', b1 == want_rb and b1_rc[0] == '0', '15 lines "<path>: OK" in start:136-152 order, rc 0',
     '%d lines, %d OK in order, rc %s; not OK: %s' % (len(b1), sum(1 for a, b in zip(b1, want_rb) if a == b), b1_rc[0],
                                                     [x for x in b1 if not x.endswith(': OK')] or 'none'), 'start:136-152; CL574 s3 B')
bodies = re.findall(r"<<'(CPU_PROBE_SHA_EOF|CPU_PROBE_EOF)'\n(.*?)(?<=\n)\1\n", query, re.S)
static_ok = len(bodies) == 2 and all(sha(b.encode('utf-8')) == PROBE_SHA for _, b in bodies)
item('J10', sent[0] == PROBE_SHA and static_ok, 'probe text SHA on 241 = %s, and both embedded copies hash to it' % PROBE_SHA,
     'on 241 %s; embedded copies %s' % (sent[0], [sha(b.encode('utf-8')) for _, b in bodies]), 'CL574 s3 B')
item('J11', m_end.group(1) == '0', 'probe rc 0', 'rc %s' % m_end.group(1), 'CL574 s3 B')
probe_out = lines[b_begin[0] + 1:b_end[0]]
item('J12', len(probe_out) == 1 and probe_out[0].startswith(PREFIX), 'exactly one line, beginning %r' % PREFIX, probe_out, 'CL574 s3 B')

by = {}
for e in env:
    if e.get('label') in by:
        bail('C_ENV label %r twice' % e.get('label'))
    by[e.get('label')] = {'status': e.get('status'), 'pid': e.get('pid'), 'count': e.get('count'), 'vars': {}}
for v in var:
    if v.get('label') not in by:
        bail('C_VAR for a label without C_ENV')
    by[v['label']]['vars'].setdefault(v['name'], []).append(v)
mis_class = []
for label, d in by.items():
    n = sum(len(x) for x in d['vars'].values())
    if d['status'] == 'read' and n != d['count']:
        bail('label %s: %d C_VAR lines for count %s' % (label, n, d['count']))
    for name, vs in d['vars'].items():
        for v in vs:
            if (v['kind'] == 'plain') != bool(PAT.search(name)) and v['kind'] != 'no_equals':
                mis_class.append('%s:%s:%s' % (label, name, v['kind']))
reader_ok = query.count("PAT = re.compile(r'%s')" % PATTERN) == 1
item('J14', not mis_class and reader_ok, "the reader in the query uses the ruling's pattern; every value printed plain has a name matching "
     'it, every other one is printed as a SHA-256',
     'reader pattern %s; %s' % ('= the ruling\'s' if reader_ok else 'DIFFERS from the ruling\'s',
                                mis_class or 'all %d variables classified as the pattern says' % len(var)), 'CL574 s3 C')


def plain(label, name):
    return [v.get('value') for v in by[label]['vars'].get(name, [])]


gate_ok, compared, diffs = False, [], []
if 'shell' in by and 'job' in by and by['shell']['status'] == 'read' and by['job']['status'] == 'read':
    names = sorted(n for n in set(by['shell']['vars']) | set(by['job']['vars']) if PAT.search(n) and n != 'LC_ALL')
    for n in names:
        a, b = plain('shell', n), plain('job', n)
        compared.append(n)
        if a != b:
            diffs.append('%s: shell %s, job %s' % (n, a or 'unset', b or 'unset'))
    gate_ok = not diffs
item('J13', gate_ok, 'for every name matching the pattern except LC_ALL, the shell and PID 3011940 agree (both unset or the same value)',
     'shell %s, job %s; compared %d names %s; differing: %s' % (by.get('shell', {}).get('status'), by.get('job', {}).get('status'),
                                                               len(compared), compared, diffs or 'none'), 'CL574 s3 C (gates the send)')

# ---- record, not judged
print('RECORD gpu1_processes %s' % only('A1_PROC|'))
print('RECORD gpu_lines %s' % only('A1_GPU|'))
print('RECORD probe_output %s elapsed_ms=%s' % (probe_out, m_end.group(2)))
print('RECORD pgrep_user %s' % m_pg.group(2))
print('RECORD entry %s worker %s children %s' % (only('A4_ENTRY|'), only('C_WORKER|'), only('C_CHILDREN|')))
for label, d in sorted(by.items()):
    pn = sorted(n for n in d['vars'] if PAT.search(n))
    print('RECORD env %s pid=%s status=%s count=%s pattern_names=%d hashed=%d' % (
        label, d['pid'], d['status'], d['count'], len(pn), sum(1 for n in d['vars'] if not PAT.search(n))))
    for n in pn:
        print('RECORD env %s %s=%s' % (label, n, json.dumps(plain(label, n))))
if 'job' in by and 'entry' in by:
    for n in sorted(n for n in set(by['job']['vars']) | set(by['entry']['vars']) if PAT.search(n)):
        if plain('job', n) != plain('entry', n):
            print('RECORD job_vs_entry %s job=%s entry=%s' % (n, json.dumps(plain('job', n)), json.dumps(plain('entry', n))))
print('RECORD c_attr_lines %d (raw in the saved output)' % len(only('C_ATTR|')))
print('RECORD query_sha256 %s stdout_sha256 %s' % (sha(qbytes), sha(out.encode('utf-8'))))
failed = [i['id'] for i in items if i['verdict'] != 'PASS']
with open(out_path, 'x', encoding='utf-8') as f:
    json.dump({'items': items, 'failed': failed, 'query_sha256': sha(qbytes)}, f, indent=1)
print('JUDGE %s items=%d failed=%s' % ('PASS' if not failed else 'FAIL', len(items), failed))
sys.exit(0 if not failed else 10)
