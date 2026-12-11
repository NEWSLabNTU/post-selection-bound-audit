"""CL613: check the claims block of ANSWERS_CL417_CL612_QUESTIONS.md (fc597048...) and set each answer beside what the CL612 build does.
Read-only.  Part 1 parses the ```claims block of the answers file itself (after checking its SHA-256) and checks every claim:
  sha    | PATH | HEX            the file's SHA-256
  line   | PATH | N | contains "TEXT"   line N (1-based) contains TEXT
  output | PATH | regex R | exactly K   K lines match R
Part 2 prints, from the delivered CL612 files, the lines each answer touches, observed beside what the answer says, so a difference
between an answer and the build is visible.  Prints only.

usage: python -I -B verify_answers_cl613.py"""
import hashlib, re, sys

T5 = 'D:/Codex/2026-10-23/task-5/'
ANSWERS = T5 + 'cl613_cl417_cl612_gate/ANSWERS_CL417_CL612_QUESTIONS.md'
ANSWERS_SHA = 'fc597048b839c16d1ccb8fdc8302ddede81317a59a4f5c2cf669e92436936a6d'
G3 = T5 + 'cl417_exposure_retraining/checks/20261123_cl612/'
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
sha = lambda b: hashlib.sha256(b).hexdigest()
path_of = lambda p: T5 + p.strip()[len('T5\\'):].replace('\\', '/') if p.strip().startswith('T5\\') else p.strip()
raw = open(ANSWERS, 'rb').read()
print('ANSWERS %s sha256 %s | expected %s | %s' % (ANSWERS, sha(raw), ANSWERS_SHA, 'ok' if sha(raw) == ANSWERS_SHA else 'MISMATCH'))
if sha(raw) != ANSWERS_SHA:
    sys.exit(10)
text = raw.decode('utf-8')
block = re.search(r'```claims\n(.*?)\n```', text, re.S).group(1)
bad = 0
for ln in block.split('\n'):
    parts = [p.strip() for p in ln.split('|')]
    cid, kind, path = parts[0], parts[1], path_of(parts[2])
    try:
        data = open(path, 'rb').read()
    except OSError as exc:
        print('FAIL %s %s | %s | observed=%r' % (cid, kind, path, exc))
        bad += 1
        continue
    if kind == 'sha':
        ok = sha(data) == parts[3]
        print('%s %s sha | %s | observed=%s | expected=%s' % ('PASS' if ok else 'FAIL', cid, path, sha(data), parts[3]))
    elif kind == 'line':
        n = int(parts[3])
        want = re.match(r'^contains "(.*)"$', parts[4]).group(1)
        lines = data.decode('utf-8').split('\n')
        got = lines[n - 1] if 0 < n <= len(lines) else '<no such line>'
        ok = want in got
        print('%s %s line | %s:%d | observed=%r | expected to contain %r | file sha256 %s' % ('PASS' if ok else 'FAIL', cid, path, n, got.rstrip()[:240], want, sha(data)))
    elif kind == 'output':
        rx = re.compile(re.match(r'^regex (.*)$', parts[3]).group(1))
        k = int(re.match(r'^exactly (\d+)$', parts[4]).group(1))
        hits = [l for l in data.decode('utf-8').split('\n') if rx.search(l)]
        ok = len(hits) == k
        print('%s %s output | %s | observed=%d lines match %r | expected exactly %d | file sha256 %s' % ('PASS' if ok else 'FAIL', cid, path, len(hits), rx.pattern, k, sha(data)))
        for h in hits:
            print('      %s' % h[:200])
    else:
        ok = False
        print('FAIL %s unknown claim kind %r' % (cid, kind))
    bad += not ok
print('CLAIMS failed=%d' % bad)


def show(label, path, needles, answer):
    lines = open(path, encoding='utf-8').read().split('\n')
    print('BUILD %s | %s sha256 %s' % (label, path.replace(T5, ''), sha(open(path, 'rb').read())))
    for i, l in enumerate(lines, 1):
        if any(n in l for n in needles):
            print('      %5d %s' % (i, l.rstrip()[:200]))
    print('      answer says: %s' % answer)


print('PART 2: the build beside the answers (observed lines; the comparison is read off them)')
show('A1 installer r2 bytes the pinned wrapper names', G3 + 'records/installer_02/output.txt', ['INSTALLER '], 'the wrapper pins installer r2 (C04)')
show('A2/A5 watcher: release accepted whenever written after start; gate holds on any end but completed_finished', G3 + 'packages/watch_241_v5r2.py',
     ["problems.append('written before this watcher started')", "SUCCESS = 'completed_finished'", "if rec['state'] != SUCCESS:"],
     'A2: M_Y release written only after the 100-epoch comparison passed (the lead writes it; no watcher change); A5: a hold')
show('A3 new M_Y start script has no step 6b', G3 + 'records/cl526_step6b_01/output.txt', ['CHECK new M_Y'], 'step 6b stays out')
show('A4/A7 installer copies the inputs and compares find -type f sha256', G3 + 'packages/installer_r2/install_watch5_241.sh',
     ['cp -a "$H/mx_r2/inputs"', 'cp -a "$H/my_r2/inputs"', 'tree_of() {'], 'copies accepted; installing while v2 runs allowed')
show('A6 r3 stop set', T5 + 'cl417_exposure_retraining/entry_rev11_cl612_r3/src/train_entry.py',
     ["failed = [k for k in ('pl_module_is_built_model'", "failed.append('rng_unchanged')", "failed.append('a random state moved",
      "failed.append('the first forward is at", "failed.append('values differ from", "raise RuntimeError('CL612: the first-forward check did not fire"],
     'accepted as built; build point and the RNG between record and forward stay recorded')
show('A8 init judge r2: I6 checks', G3 + 'compare/judge_init_records_cl612_r2.py',
     ["for i, (key, val) in enumerate((('param_bytes_sha256', rec_pb), ('state_file_sha256'", "check('I6_REBUILD'", "if st == 'read' and not ok:"],
     'I6: param_bytes_sha256 against the rebuild decides; the state-file SHA against the rebuild is RECORDED, NOT a stop; X1 state files stay a check')
print('PART 2 end')
sys.exit(0 if bad == 0 else 10)
