"""Every fact of the step-4 report that is not another saved script's output, re-derived from the named raw files (rule 10).

Part N: the correction note's statements that were unchecked at its delivery (CL534 section 4).  Part P: package facts.  Part T: the three
rehearsals' own records.  Part E: M_X's finish estimate (an estimate, no verdict).  Expectations are written here before this script's run;
for part N they were written after a first inline look at the same files, and the report says so.

Opens: this task's files, the seven cited ssh_log calls' saved copies, named lines of this session's record, the bound rev11 sources by name.
From assistant lines that are interim working text only the block type is taken, not the text.

usage: python -I -B check_report_facts.py SESSION_JSONL"""
import datetime, fnmatch, hashlib, json, os, re, sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
T5 = 'D:/Codex/2026-10-23/task-5/'
C = T5 + 'cl417_exposure_retraining/'
O = C + 'checks/20261122_cl526/'
D = C + 'checks/20261123_cl534/'
N1, N2 = D + 'records/note_sources_01/', D + 'records/note_sources_01b/'
total = failed = 0


def check(cid, text, ok, value=''):
    global total, failed
    total += 1
    failed += not ok
    print('%s %s %s%s' % ('PASS' if ok else 'FAIL', cid, text, ' | %s' % (value,) if value != '' else ''))


def rd(path, want=None):
    with open(path, 'rb') as f:
        data = f.read()
    if want and hashlib.sha256(data).hexdigest() != want:
        sys.exit('STOP: %s is not the bound file' % path)
    return data.decode('utf-8', 'replace').replace('\r\n', '\n')


def local(ts):
    return datetime.datetime.strptime(ts[:19], '%Y-%m-%dT%H:%M:%S') + datetime.timedelta(hours=8)


lines = {}
with open(sys.argv[1], encoding='utf-8', errors='replace') as f:
    for no, ln in enumerate(f, 1):
        if no > 2310:
            break
        try:
            lines[no] = json.loads(ln)
        except ValueError:
            pass


def blocks(no):
    c = (lines.get(no, {}).get('message') or {}).get('content')
    return [{'type': 'text', 'text': c}] if isinstance(c, str) else [x for x in c or [] if isinstance(x, dict)]


def visible(no):
    out = []
    for x in blocks(no):
        if x.get('type') == 'text':
            out.append(x['text'])
        elif x.get('type') == 'tool_use':
            out.append(json.dumps(x.get('input'), ensure_ascii=False))
        elif x.get('type') == 'tool_result':
            out.append(x['content'] if isinstance(x.get('content'), str) else json.dumps(x.get('content'), ensure_ascii=False))
    return '\n'.join(out)


req = {n: rd((N1 if n not in (704, 877) else N2) + 'ssh_%04d_request.txt' % n) for n in (701, 702, 703, 704, 706, 874, 877)}
ans = {n: rd((N1 if n not in (704, 877) else N2) + 'ssh_%04d_stdout.txt' % n) for n in req}
meta = {n: json.loads(rd((N1 if n not in (704, 877) else N2) + 'ssh_%04d_meta.json' % n)) for n in req}
for n in sorted(req):
    owned = any('[ssh_log] #%d host=10.4.42.241' % n in visible(k) for k in range(700, 1800) if k in lines)
    check('N0.%d' % n, 'the cited call is in this session\'s own record', owned, meta[n]['start'])
check('N1', '#701: six extensions, depth 3, -size -2M, head -40, three CL286 folders',
      all(x in req[701] for x in ('-maxdepth 3', '-size -2M', 'head -40', "'*.toml'", "'*.yaml'")) and len(re.findall(r"-name '\*\.(\w+)'", req[701])) == 6
      and len(re.findall(r'/cl286_', req[701])) == 3)
exts = re.findall(r"--include='\*\.(\w+)'", req[702])
check('N2', "#702 searched four extensions; the note says three: the note is WRONG", exts == ['py', 'sh', 'json', 'txt'], exts)
dirs = re.search(r'for d in (cache_v2[^;]*);', req[702]).group(1).split()
check('N3', "#702 read one sampled file's access time in each of eight folders; the note says 'one file': IMPRECISE", len(dirs) + req[702].count('womd_probe -type f | head -1') == 8, dirs)
second = [x for x in ans[703].split('\n') if x.startswith('/home/') and ':' not in x]
check('N4', '#703 stopped at 20 names, its cap', len(second) == 20 and req[703].count('head -20') == 2, len(second))
pats = re.findall(r'(/home/thsxw/cl131/\S+)', req[704].split('2>/dev/null')[0])
hit = [x for x in second if any(fnmatch.fnmatch(x, p) for p in pats)]
check('N5', '#704 examined 6 of those 20, so 14 never', len(hit) == 6, len(second) - len(hit))
check('N6', '#706 has no content search', 'grep -r' not in req[706] and 'xargs' not in req[706])
span = (datetime.datetime.fromisoformat(meta[874]['end']) - datetime.datetime.fromisoformat(meta[874]['start'])).total_seconds()
check('N7', '#874 timed out at about 300 s; neither the CL436 result nor the process list printed',
      meta[874]['rc'] == 'timeout' and 298 <= span <= 305 and '-- /home/thsxw/cl436' not in ans[874] and 'running thsxw python' not in ans[874], span)
check('N8', '#877: CL436 depth 3, 1 MiB, first 300; rehearsals three extensions, 60 s; 15 process lines',
      all(x in req[877] for x in ('-maxdepth 3', '-size -2M', 'head -300', 'timeout 60', 'head -15')) and len(re.findall(r'--include', req[877])) == 3)
bound_cfg = set(re.findall(r'configs/(womd-s\d+-v2)\.json', visible(1739)))
check('N9', "two WOMD training configs were bound into CL308's sandbox", len(bound_cfg) == 2, sorted(bound_cfg))
check('N10', "01:36 chat (L1810) named four tasks' code and this account's processes; the note's 'the same in chat' is too wide: IMPRECISE",
      'no CL308, CL436, CL286 or CL417 code or config references it' in visible(1810) and 'No process of this account has it open' in visible(1810)
      and local(lines[1810]['timestamp']).strftime('%H:%M') == '01:36')
check('N11', "the recap beside it (L1805) made the wide claim, which the note does not name: OMITTED", 'after checks showed nothing uses it' in visible(1805))
t = visible(1126)
check('N12', "option A covered four named start scripts, unchanged, one SSH per launch", 'launch the four start scripts' in t and 'one SSH per launch' in t and 'start scripts unchanged' in t and visible(1139) == 'A: seed-2 style runner')
types = {k: sorted({x.get('type') for x in blocks(k)}) for k in (1111, 1752, 2038, 2092, 2228, 2252)}
check('N13', "L1111, L1752, L2038, L2092, L2228, L2252 are interim working text, shown as no message; the note calls or quotes them as notes: WEAKER EVIDENCE",
      all(v == ['thinking'] for v in types.values()), types)
check('N14', "'notes at 18:00 and 18:15 called these readings post-stop' is in no message of 18:15: NOT SUPPORTED by visible records",
      'stop' not in visible(2096).lower() and types[2092] == ['thinking'], local(lines[2096]['timestamp']).isoformat())
check('N15', 'L2065 (18:02) made the false comparison and called 46 MB/s post-stop',
      'against about 11 MB/s on the same root while it was running' in visible(2065) and '46 MB/s with the old M_X stopped' in visible(2065))
check('N16', 'L2263 (22:05) made the false comparison and said the poll stops at 500 steps',
      'had been copying at about 11' in visible(2263) and 'stops at 500 steps' in visible(2263))
check('N17', 'L2306 (22:16) made the withdrawn contrasts', 'against 9.6 s' in visible(2306) and 'the old run took about 30' in visible(2306))
asked = [k for k in range(1869, 1962) if k in lines and lines[k].get('type') == 'user' and visible(k).startswith("How's the progress now?")]
found = [k for k in range(1869, 1962) if k in lines and lines[k].get('type') == 'user' and visible(k).startswith('Traceback')]
check('N18', 'the user asked at 17:47 and the copy\'s failure was seen after that',
      len(asked) == 1 and local(lines[asked[0]]['timestamp']).strftime('%H:%M') == '17:47' and bool(found) and found[0] > asked[0],
      [local(lines[k]['timestamp']).strftime('%H:%M:%S') for k in asked + found[:1]])
check('N19', 'the 10:49 poll tested no PID', 'pgrep' not in visible(1868) and '/proc/' not in visible(1868) and 'copy.pid' not in visible(1868))

SRC = T5 + 'cl117_port_entry/rev11/src/'
budget = rd(SRC + 'entry_budget.py', '98c38758bfe7d89b1011e315d9ae58feb5eb9b10c823a6e8048a72b4bac19219')
entry = rd(SRC + 'train_entry.py', 'a93c60108867f9b2309cca907f1f9205826f9a92f055a42a175f978b16f71592')
ckpt = rd(SRC + 'entry_checkpoint.py', 'c9ab6d4a26f023afb3ddd7f59bc6f078eb9613efb12c69ed9aea8e1036bfe400')
check('P1', 'each timing row is one whole line written by append_row, stated flushed and fsynced (red-team 3: a narrow race, no block buffering)',
      'One complete JSON line, flushed and fsynced' in budget and 'files.append_row(self.timing_path' in entry)
check('P2', "the success record's checkpoint object has no float field (red-team 15: no NaN source there)",
      "ctx.last_complete = {'epoch': epoch, 'checkpoint_path': final, 'checkpoint_sha256': digest, 'global_step': trainer.global_step}" in ckpt)
plain = O + 'records/package_build_01/package/plain/'
limits = {n: re.findall(r'"wait": \{\s*"interval": (\d+),\s*"limit": (\d+)', rd(plain + n))
          for n in ('start_241_my_cl526.plain.txt', 'cl417-my-smokeb2-s20261007-v1.start_241.plain.txt', 'cl417-my-smokeb3-s20261007-v1.start_241.plain.txt')}
check('P3', 'wait limit 86400 s in all three payloads, above the 14400 s start-check timeout (red-team 6 holds)',
      all(v and all(x == ('1800', '86400') for x in v) for v in limits.values()), limits)
v3 = rd(C + 'launch/install_watch3_241.sh', 'ae7ad32ef91dd51032439e44d7b913c68c1c75eab8b26779e7a8e2b98c8ea24c').split('\n')
check('P4', "v3's installer started the watcher with nice -n 10 (line 31773)", 'nohup setsid nice -n 10 python3 -B -I "$W/watch_241_v3.py"' in v3[31773 - 1])
shell, inside = [], False
for x in v3:
    if inside:
        inside = x != 'B64_EOF'
        continue
    shell.append(x)
    inside = 'base64 -d >' in x and "<<'B64_EOF'" in x
j = '\n'.join(shell)
check('P5', "v3's installer had no nvidia-smi, no priority test, no test of M_Y's paths, no check of the dry run's exit",
      all(x not in j for x in ('nvidia-smi', '$(nice)', 'my_r2', 'PIPESTATUS')))
pay = json.loads(rd(D + 'records/harness_v2_static_04/fixtures/job/mx_v2.job_payload.json', '6ea5b9af75388eaff3bfc4f3cfbbe484ea955657405d7f18fdea13808a0f16e8'))
check('P6', "M_X v2's step id is the one case 032 expects", pay['steps'][0]['id'] == 'cl417-mx-s20261007-v2')
check('P7', 'GPU1 at the 00:23 query, less M_X: 23453 MiB free', 32607 - 19412 + 10258 == 23453 and '10258MiB' in rd(D + 'records/query_241_01/query.stdout.txt'))

R2 = D + 'records/rehearsal_02/'
obs = sorted(os.listdir(R2 + 'observations'))
docs = [json.loads(rd(R2 + 'observations/' + n)) for n in obs]
check('T1', 'rehearsal_02: 136 observation files, every verdict PASS, numbered 1-136', [d['n'] for d in docs] == list(range(1, 137)) and all(d['verdict'] == 'PASS' for d in docs))
check('T2', 'the 132 cases saved an observation without error', sum(1 for d in docs if isinstance(d.get('observation'), dict) and 'case_error' not in d['observation']) == 132)
check('T3', 'rehearsal_02: rc 0, final rc 0', rd(R2 + 'rc.txt').strip() == 'rc=0' and rd(R2 + 'final_rc.txt').strip() == 'final_rc=0')
o = {d['n']: d.get('observation') or {} for d in docs}
for n, want in ((75, [340]), (88, [349, 307, 105, 100]), (89, [349, 271, 105, 100])):
    check('T4.%d' % n, 'case %03d: the line chain inside the watcher' % n, o[n]['raised']['lines'] == want, o[n]['raised']['lines'])
check('T5', 'post-start verifier rehearsals: 200/200, and 206/206 with the real 241 output',
      'REHEARSAL cases=200 failed=0' in rd(D + 'records/poststart_rehearsal_01/output.txt') and 'REHEARSAL cases=206 failed=0' in rd(D + 'records/poststart_rehearsal_02/output.txt'))
L4 = D + 'part5/poll4/frozen/records/rehearsal_01/'
check('T6', 'poll4: 53 states, 829/829', 'WORLD_END|53|0|' in rd(L4 + 'world_output.txt') and 'REHEARSAL cases=829 failed=0' in rd(L4 + 'output.txt'))
check('T7', 'effects extraction: 8 checks pass, the installer would be refused at lines 61, 260, 268',
      'RESULT PASS checks=8 failed=0' in rd(D + 'records/effects_01/output.txt') and re.search(r'WOULD_REFUSE .*lines=61,260,268 .*install_watch4_241\.sh', rd(D + 'records/effects_01/output.txt')) is not None)
now_my = rd(D + 'records/collectors_241_01/my.stdout.txt')
check('T8', 'the collector on 241 before deployment: watcher absent, job absent, complete', all(x in now_my for x in ('WATCH|absent|-|absent', 'JOB|-|absent', 'COLLECT_END|')))

P = C + 'checks/20261122_cl514/records/poll_03/'
pts, gaps = [], []
for n in sorted(os.listdir(P)):
    m = re.fullmatch(r'done_(\d{5})\.txt', n)
    if not m:
        continue
    t = rd(P + 'tick_%s.txt' % m.group(1))
    a, b = re.search(r'^time=(\S+)$', t, re.M), re.search(r'^steps=(\d+)$', t, re.M)
    if a and b:
        pts.append((datetime.datetime.fromisoformat(a.group(1)), int(b.group(1))))
left = 413700 - pts[-1][1]
gaps = [(b[0] - a[0]).total_seconds() for a, b in zip(pts, pts[1:])]
print('ESTIMATE latest probe %s steps=%d of 413700 left=%d probes=%d probe_gap_s min=%.0f max=%.0f' % (pts[-1][0].isoformat(), pts[-1][1], left, len(pts), min(gaps), max(gaps)))
hour = []
for i, a in enumerate(pts):
    b = next((x for x in pts[i + 1:] if (x[0] - a[0]).total_seconds() >= 3600), None)
    if b and b[1] > a[1]:
        hour.append((b[0] - a[0]).total_seconds() / (b[1] - a[1]))
since = (pts[-1][0] - pts[0][0]).total_seconds() / (pts[-1][1] - pts[0][1])
launch = datetime.datetime.fromisoformat('2026-11-21T22:04:00+08:00')
avg = (pts[-1][0] - launch).total_seconds() / pts[-1][1]
for name, rate in (('fastest hour since 22:19', min(hour)), ('average since 22:19', since), ('average since launch 22:04', avg), ('slowest hour since 22:19', max(hour))):
    print('ESTIMATE %s: %.3f s/step, end %s' % (name, rate, (pts[-1][0] + datetime.timedelta(seconds=rate * left)).isoformat(timespec='minutes')))
print('RESULT %s checks=%d failed=%d' % ('FAIL' if failed else 'PASS', total, failed))
sys.exit(10 if failed else 0)
