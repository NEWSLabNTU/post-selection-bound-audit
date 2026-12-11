"""CL436, CL542: the points the reviewer lists as unchecked, and point 6. Local files and this session's record only.

Expectations, written before the run:
A  nothing in womdr binds the configuration as a whole. The entry takes no digest of it; the compared inputs and the run
   record are blind to a change of chunk or budget; the joint verifies no release or manifest. The one exception: a
   configuration stored inside the package tree would be hashed by code_tree, after it was parsed, for seeds only.
B  no script that would launch the real read exists in this task. Every existing caller puts the options before the step,
   and so do the usage lines of the dev32 candidate and the drafts; entry.py:3 is the one wrong line.
C  the 2,318,336 bytes are lines 310, 315, 332 of the r11 record, whose body is the wrapper's logged stdout (#1769).
D  the edge of a pre-access refusal: a state that cannot be written is only marked unrecorded.
E  the permission: at least one message typed by the user with that sentence is later than the message that sent
   supplement 12 and earlier than the Workflow call. The harness's ultracode notices are listed apart, not as the user's.
F  the space reading of the ended wait, beside the gate that formal_run will meet. No verdict: that check runs on 241.
"""
import hashlib
import importlib
import json
import pathlib
import re
import sys

sys.dont_write_bytecode = True
S = pathlib.Path(__file__).resolve().parents[1]
R = S.parent
T5 = R.parent
D = S / 'stage/dev33'
SESSION = pathlib.Path(r'C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\5fb93c94-6156-4b8b-95ec-a6e74bfd5adf.jsonl')
n = failed = 0


def ok(cond, what):
    global n, failed
    n += 1
    failed += not cond
    print(('ok   ' if cond else 'FAIL ') + what)


def text(p):
    return p.read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')


def at(base, rel, line, part, what):
    lines = text(base / rel).split('\n')
    ok(line <= len(lines) and part in lines[line - 1], '%s | %s:%d %r' % (what, rel, line, part[:100]))


print('## A whole-configuration binding')
womdr = {p.name: text(p) for p in sorted((D / 'womdr').glob('*.py'))}
rx = re.compile(r'sha256_file\([^)\n]*config|json\.dumps\(\s*cfg\b|\bc(on)?f(i)?g_sha')
hits = ['%s:%d' % (k, i + 1) for k, v in womdr.items() for i, line in enumerate(v.split('\n'))
        if rx.search(line) and 'tcfg' not in line]
ok(not hits, 'A %d womdr files searched, digests of the whole configuration 0 %r' % (len(womdr), hits))
ok('sha256' not in womdr['entry.py'], 'A entry.py computes no SHA-256')
at(D, 'womdr/entry.py', 59, 'cfg = json.load(f)', 'A parsed before any check')
sys.path.insert(0, str(D))
REL = importlib.import_module('womdr.release')
h = 'a' * 64
base = {'stage0': ['x', h], 'addendum': ['y', h], 'chunk': 64, 'budget': {'ram_bytes': 1, 'disk_bytes': 1}}
other = dict(base, chunk=-5, budget={'ram_bytes': 99, 'disk_bytes': 99})
ok(REL.cfg_inputs(base) == REL.cfg_inputs(other) and len(REL.cfg_inputs(base)) == 2,
   'A compared inputs equal although chunk and budget differ')
ok(all(REL.configured_digests(base, s) == REL.configured_digests(other, s) for s in (20261006, 20261007, 20261008)),
   'A per-seed bound digests equal although chunk and budget differ')
keys = re.search(r"keys = \(([^)]*)\)", womdr['seed_main.py']).group(1)
ok('config' not in keys, 'A run record compares no configuration: %s' % ' '.join(keys.split()))
ok('match_manifest' not in womdr['joint_main.py'] and 'verify_release' not in womdr['joint_main.py'],
   'A the joint verifies neither manifest nor release')
tree = REL.code_tree(str(D))
inside = sorted(k for k in tree if k.endswith('.json'))
ok(inside, 'A exception: code_tree hashes json files inside the package (%d today, e.g. %s)' % (len(inside), inside[:1]))
at(D, 'womdr/release.py', 327, "if {k: v for k, v in files.items() if not os.path.isabs(k)} != tree", 'A that tree is compared')
for i, line in enumerate(womdr['release.py'].split('\n')):
    if re.search(r'\bcfg\b', line):
        print('note release.py:%d %s' % (i + 1, line.strip()[:150]))

print('## B argument order')
at(D, 'womdr/entry.py', 50, "ap.add_argument('--release')", 'B parent parser')
at(D, 'womdr/entry.py', 3, 'seed SEED [--release', 'B the wrong usage line')
at(D, 'standin/harness.py', 33, "'--root', run] + list(extra) + step", 'B options, then step')
at(D, 'standin/harness.py', 59, "rel_args = ['--release', rel[0], '--release-sha', rel[1]]", 'B that extra')
at(D, 'standin/dev_spine.py', 43, "'--root', run, 'seed', str(seed)]", 'B options, then seed')
at(D, 'standin/dev_spine.py', 55, "'--root', run, 'joint']", 'B options, then joint')
at(D, 'standin/entry_counted.py', 155, 'rc = entry.main(rest)', 'B passes its arguments through')
at(R, 's11/tests/m_run.py', 33, "'standin', '--root', run] + (['joint'] if step == 'joint' else ['seed', step])",
   'B options, then step')
at(R, 's11/tests/m_timed.py', 59, 'rc = entry.main(rest)', 'B passes its arguments through')
at(R, 's12/tests/t33_make.py', 78, "'--root', run] + ([] if step == 'joint' else extra) + tail", 'B options, then step')
at(R, 's12/tests/t33_make.py', 91, "argv += ['womdr.entry'] + args", 'B that order reaches the entry')
at(R, 's12/src/SECTION_PROCESS_ORDER_r2.md', 12, '--release P --release-sha S seed 20261006', 'B draft process table')
at(R, 's12/src/DESIGN_T1D_REAL_PROVIDER_DRIVER_r3.md', 68, '--release-sha <RELEASE_SHA> seed 20261006', 'B draft design r3')
at(R, 'FREEZE_CANDIDATE_CL436_dev32.md', 17, '[--release P --release-sha S] seed SEED', 'B dev32 candidate')
pre = text(S / 'preaccess/s1_prepare_check_r2.py')
ok('entry.main' not in pre and "'womdr.entry'" not in pre, 'B the pre-access self-check does not call the entry')
scanned, real = 0, []
for sub in ('s11/tests', 's11/preaccess', 's11/remote', 's12/tests', 's12/preaccess', 's12/remote', 's12/stage/dev33/standin'):
    for p in sorted((R / sub).glob('*')):
        if p.suffix in ('.py', '.sh'):
            scanned += 1
            for i, line in enumerate(text(p).split('\n')):
                if re.search(r"--mode['\",\s]+real\b|\bmode\s*=\s*['\"]real['\"]", line):
                    real.append((sub, p.name, i + 1, line.strip()[:130]))
for x in real:
    print('note real mode | %s/%s:%d %s' % x)
ok(all(x[0].endswith('standin') for x in real),
   'B %d scripts searched, real-mode invocations outside the stand-in package 0 (inside %d)' % (scanned, len(real)))

print('## C the stored joint')
rec = S / 'records/SSH_r11_memory_state.txt'
for line, part in ((310, '"maxrss": 763723776'), (315, '"peak_upper": 763723776'), (332, '"sampled_peak": 766042112')):
    at(S, 'records/SSH_r11_memory_state.txt', line, part, 'C')
log = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log/1769_10.4.42.241'
raw = (log / 'stdout.txt').read_bytes()
meta = json.loads(text(log / 'meta.json'))
ok(hashlib.sha256(raw).hexdigest() == meta['stdout_sha256'], 'C logged stdout digest %s' % meta['stdout_sha256'])
ok(text(rec).startswith(raw.decode('utf-8', 'replace').replace('\r\n', '\n')),
   'C record %s begins with exactly that stdout' % hashlib.sha256(rec.read_bytes()).hexdigest())
print('note 766042112 - 763723776 = %d' % (766042112 - 763723776))

print('## D unrecorded refusal')
at(D, 'womdr/seed_main.py', 335, "rec['state_recorded'] = False", 'D a failed state write is only marked')
at(D, 'womdr/writers.py', 156, 'self._capacity(len(data))', 'D the state write itself meets the disk reserve')

print('## E permission')
sentence = 'now I permit you to use them to help you work efficiently'
typed, notices, flows = {}, [], []
with open(str(SESSION), encoding='utf-8') as f:
    for line in f:
        try:
            r = json.loads(line)
        except ValueError:
            continue
        ts, body = r.get('timestamp') or '', None
        a = r.get('attachment') if isinstance(r.get('attachment'), dict) else {}
        c = (r.get('message') or {}).get('content') if isinstance(r.get('message'), dict) else None
        if r.get('type') == 'queue-operation' and r.get('operation') == 'enqueue':
            q = str(r.get('content') or '')
            if not q.lstrip().startswith('<'):
                typed[(ts, q)] = 1
        if a.get('type') == 'ultra_effort_enter':
            notices.append(ts)
        for x in c if isinstance(c, list) else ():
            if isinstance(x, dict) and x.get('type') == 'tool_use' and x.get('name') == 'Workflow':
                flows.append(ts)
msgs = sorted(typed)
sent = [ts for ts, q in msgs if 'PROMPT_CL436_SUPPLEMENT_12.md' in q]
ok(len(sent) >= 1, 'E supplement 12 was sent by a typed message at %s' % sent[:1])
since = sent[0] if sent else '9'
grants = [ts for ts, q in msgs if sentence in q]
for ts, q in msgs:
    if ts >= since:
        head = re.split(r'[\\/]', q.split('\n', 1)[0])[-1][:95]
        print('note typed %s | permission %s | %s' % (ts, 'yes' if sentence in q else 'no', head))
last_flow = max(flows) if flows else ''
ok(any(since < g < last_flow for g in grants),
   'E permission sentences typed at %s; last Workflow call %s' % ([g for g in grants if g > since], last_flow))
print('note ultracode notices of the harness since supplement 12 (not typed by the user): %s' % [t for t in notices if t > since])

print('## F the ended wait')
wait = text(S / 'records/SSH_s11_r10_wait_formal_cohort.txt').split('== capacity now', 1)[1]
free = {m.group(2): int(m.group(1)) for m in re.finditer(r'^\s*(\d+) (/\S+)$', wait, re.M)}
free['mem'] = int(re.search(r'MemAvailable:\s+(\d+) kB', wait).group(1)) * 1024
sys.path.insert(0, str(R / 's11/tests'))
cap = importlib.import_module('expect11').CAPACITY
for key, k in (('/mnt/evo', 'evo_free'), ('/home', 'home_free'), ('mem', 'mem_available')):
    print('note %s | read %d | gate %d | margin %d bytes (%.2f GiB)' % (
        k, free[key], cap[k], free[key] - cap[k], (free[key] - cap[k]) / float(1 << 30)))

print('## CL542 open points: compared %d, failed %d' % (n, failed))
sys.exit(1 if failed else 0)
