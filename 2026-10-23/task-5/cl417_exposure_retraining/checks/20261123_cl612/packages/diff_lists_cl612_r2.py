"""r2 (supersedes diff_lists_cl612.py, which stays with its record packages_01): one change, the revision folder is entry_rev11_cl612_r3/src.

CL612 constraint 3 and 4, and SUPPLEMENT_01 item 6: the configuration difference lists, made by script.

Pairs (old = launch/out_r2, the registered configurations; new = this package's out folder):
  P1 v3 against M_X v2                       (cl417-mx-s20261007-v3 vs cl417-mx-s20261007-v2)
  P2 new M_Y against the packaged M_Y         (cl417-my-s20261007-v3 vs cl417-my-s20261007-v1)
  P3 new start check b2 against the old b2    (cl417-my-smokeb2-s20261007-v3 vs cl417-my-smokeb2-s20261007-v1); P4 the same for b3
  P5 new start check b2 against the new M_Y   (what differs between M_Y's start check and its formal run); P6 the same for b3
For each pair the four JSON files are flattened (roots keyed by root_id) and every differing leaf gets one class:
  N  names, directories and identities: equal after replacing the old arm folder and run identity by the new ones;
  E  the entry-code digest the launcher checks: common.entry_code_sha256.train_entry.py, old = rev11 a93c6010..., new = the revision;
  D  the digest of a generated file whose own bytes equal the old file's after the N and E replacements (checked here);
  UNEXPECTED  anything else.  A field added for the revision would appear here as UNEXPECTED: there must be none.
The start scripts are compared line by line with their embedded files decoded: shell lines N/D (DEPLOY_WANT digests, and the job start
line's two config digests), embedded code byte-identical except train_entry.py, which must decode to the revision (E) or to rev11.
Constraint 4: the leaves in which v3 differs from the new M_Y must be exactly the leaves in which v2 differs from the old M_Y, with the
same arm values after the name replacement.  Writes only OUT (a new JSON) and stdout.

usage: python -I -B diff_lists_cl612.py NEW_OUT_DIR REVISION_TRAIN_ENTRY_SHA256 OUT_JSON"""
import base64, hashlib, json, os, sys

C = 'D:/Codex/2026-10-23/task-5/cl417_exposure_retraining/'
OLD = C + 'launch/out_r2/241/00000000_04_00.0/'
REV11_SRC = 'D:/Codex/2026-10-23/task-5/cl117_port_entry/rev11/src/'
REVISION_SRC = C + 'entry_rev11_cl612_r3/src/'  # r2
H = '/home/thsxw/cl417_exposure/'
JSONS = ('job_payload.json', 'job.json', 'formal_application.json', 'frozen_roots.json')
REV11_TE = 'a93c60108867f9b2309cca907f1f9205826f9a92f055a42a175f978b16f71592'
sha = lambda b: hashlib.sha256(b).hexdigest()
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
new_dir, rev_te, out_json = sys.argv[1:4]
if sha(open(REVISION_SRC + 'train_entry.py', 'rb').read()) != rev_te or sha(open(REV11_SRC + 'train_entry.py', 'rb').read()) != REV11_TE:
    sys.exit('STOP: train_entry.py digests are not the given ones')
CODE = {'rev11': open(REV11_SRC + 'train_entry.py', 'rb').read(), 'revision': open(REVISION_SRC + 'train_entry.py', 'rb').read()}


def flat(x, p='', out=None):  # as launch/config_diff.py and gen_replay_configs_cl602.py
    out = {} if out is None else out
    if isinstance(x, dict):
        for k, v in x.items():
            flat(v, p + '.' + k, out)
    elif isinstance(x, list) and x and all(isinstance(v, dict) and 'root_id' in v for v in x):
        for v in x:
            flat(v, p + '[' + v['root_id'] + ']', out)
    elif isinstance(x, list) and x and all(isinstance(v, dict) for v in x):
        for i, v in enumerate(x):
            flat(v, p + '[%d]' % i, out)
    else:
        out[p] = x
    return out


def split_script(data):
    shell, blobs, cur, name = [], [], None, None
    for line in data.decode('ascii').split('\n'):
        if cur is not None:
            if line == 'B64_EOF':
                blobs.append((name, base64.b64decode(''.join(cur))))
                cur = None
            else:
                cur.append(line)
            continue
        if line.startswith('base64 -d > "$DDIR/') and line.endswith("\" <<'B64_EOF'"):
            name = line[len('base64 -d > "$DDIR/'):-len("\" <<'B64_EOF'")]
            cur = []
        shell.append(line)
    return shell, blobs


def compare(tag, a_dir, a_id, b_dir, b_id, pairs, a_entry, b_entry):
    """a = reference (old, or the formal run), b = the new one; pairs = the folder replacements (old prefix, new prefix), applied in order."""
    def sub(s):
        if not isinstance(s, str):
            return s
        for old, new in pairs:
            s = s.replace(old, new)
        s = s.replace(a_id, b_id)
        if a_entry != b_entry:
            s = s.replace(sha(CODE[a_entry]), sha(CODE[b_entry]))
        return s
    rows, files = [], {}
    for name in JSONS + ('start_241.sh',):
        a = open(os.path.join(a_dir, name), 'rb').read()
        b = open(os.path.join(b_dir, name), 'rb').read()
        files[name] = (sha(a), sha(b), sub(a.decode('utf-8')).encode('utf-8') == b)
    for name in JSONS:
        fa = flat(json.loads(open(os.path.join(a_dir, name), 'rb').read()))
        fb = flat(json.loads(open(os.path.join(b_dir, name), 'rb').read()))
        for k in sorted(set(fa) | set(fb)):
            va, vb = fa.get(k, '<absent>'), fb.get(k, '<absent>')
            if va == vb:
                continue
            if k == '.common.entry_code_sha256.train_entry.py' and va == sha(CODE[a_entry]) and vb == sha(CODE[b_entry]) and a_entry != b_entry:
                cls = 'E'
            elif isinstance(va, str) and sub(va) == vb:
                cls = 'N'
            elif isinstance(va, str) and isinstance(vb, str) and len(va) == 64 and len(vb) == 64:
                gen = dict((files[n][1], (n, files[n][0], files[n][2])) for n in JSONS)
                hit = gen.get(vb)
                cls = 'D' if hit and hit[1] == va and hit[2] else 'UNEXPECTED'
            else:
                cls = 'UNEXPECTED'
            rows.append({'file': name, 'key': k, 'a': va, 'b': vb, 'class': cls})
    # start scripts
    sa, ba = split_script(open(os.path.join(a_dir, 'start_241.sh'), 'rb').read())
    sb, bb = split_script(open(os.path.join(b_dir, 'start_241.sh'), 'rb').read())
    script_rows = []
    if len(sa) != len(sb):
        script_rows.append({'line': None, 'class': 'UNEXPECTED', 'what': 'shell line counts %d / %d' % (len(sa), len(sb))})
    gen_sha = dict((files[n][0], files[n][1]) for n in JSONS)
    gen_sha[sha(CODE[a_entry])] = sha(CODE[b_entry])
    for i, (x, y) in enumerate(zip(sa, sb), 1):
        if x == y:
            continue
        z = sub(x)
        for old, new in gen_sha.items():
            z = z.replace(old, new)
        script_rows.append({'line': i, 'class': 'N/D/E' if z == y else 'UNEXPECTED', 'a': x[:300], 'b': y[:300]})
    if [n for n, _ in ba] != [n for n, _ in bb]:
        script_rows.append({'line': None, 'class': 'UNEXPECTED', 'what': 'embedded names differ'})
    for (n, x), (_, y) in zip(ba, bb):
        if n in ('job/job_payload.json', 'job/job.json', 'frozen/formal_application.json', 'frozen/frozen_roots.json'):
            ok = y == open(os.path.join(b_dir, os.path.basename(n)), 'rb').read()
            script_rows.append({'embedded': n, 'class': 'D' if ok else 'UNEXPECTED', 'what': 'equals the new generated file' if ok else 'differs from the new generated file'})
        elif n == 'train_entry.py':
            want = CODE[b_entry]
            ok = y == want and x == CODE[a_entry]
            script_rows.append({'embedded': n, 'class': ('E' if a_entry != b_entry else 'same') if ok else 'UNEXPECTED',
                                'what': 'a=%s b=%s (expected a=%s b=%s)' % (sha(x)[:16], sha(y)[:16], a_entry, b_entry)})
        elif x != y:
            script_rows.append({'embedded': n, 'class': 'UNEXPECTED', 'what': 'embedded code differs'})
    counts = {}
    for r in rows + script_rows:
        counts[r['class']] = counts.get(r['class'], 0) + 1
    print('PAIR %s: %s (%s) -> %s (%s): config leaves %d, start-script items %d, by class %s' % (
        tag, a_id, a_entry, b_id, b_entry, len(rows), len(script_rows), json.dumps(counts, sort_keys=True)))
    for name in JSONS + ('start_241.sh',):
        print('  FILE %s a=%s b=%s equal_after_replacement=%s' % (name, files[name][0], files[name][1], files[name][2]))
    for r in rows:
        print('  %s %s %s | a %s | b %s' % (r['class'], r['file'], r['key'], json.dumps(r['a'])[:110], json.dumps(r['b'])[:110]))
    for r in script_rows:
        print('  SCRIPT %s %s' % (r['class'], json.dumps({k: v for k, v in r.items() if k != 'class'})[:400]))
    return {'a': a_id, 'b': b_id, 'rows': rows, 'script_rows': script_rows, 'counts': counts}


NEW = lambda rid: os.path.join(new_dir, '241', '00000000_04_00.0', rid)
report = {}
report['P1_v3_vs_v2'] = compare('P1', OLD + 'cl417-mx-s20261007-v2', 'cl417-mx-s20261007-v2', NEW('cl417-mx-s20261007-v3'), 'cl417-mx-s20261007-v3',
                                [(H + 'mx_r2', H + 'mx_r3')], 'rev11', 'revision')
report['P2_my_new_vs_packaged'] = compare('P2', OLD + 'cl417-my-s20261007-v1', 'cl417-my-s20261007-v1', NEW('cl417-my-s20261007-v3'), 'cl417-my-s20261007-v3',
                                          [(H + 'my_r2', H + 'my_r3')], 'rev11', 'revision')
for tag, t in (('P3', 'b2'), ('P4', 'b3')):
    report['%s_smoke%s_new_vs_old' % (tag, t)] = compare(tag, OLD + 'cl417-my-smoke%s-s20261007-v1' % t, 'cl417-my-smoke%s-s20261007-v1' % t,
                                                         NEW('cl417-my-smoke%s-s20261007-v3' % t), 'cl417-my-smoke%s-s20261007-v3' % t,
                                                         [(H + 'smoke/my_r2_' + t, H + 'smoke/my_r3_' + t), (H + 'my_r2', H + 'my_r3')], 'rev11', 'rev11')
for tag, t in (('P5', 'b2'), ('P6', 'b3')):  # the start check keeps the arm's inputs; only its code and runtime folders are its own
    report['%s_smoke%s_vs_my_formal' % (tag, t)] = compare(tag, NEW('cl417-my-s20261007-v3'), 'cl417-my-s20261007-v3', NEW('cl417-my-smoke%s-s20261007-v3' % t),
                                                           'cl417-my-smoke%s-s20261007-v3' % t,
                                                           [(H + 'my_r3/code', H + 'smoke/my_r3_%s/code' % t), (H + 'my_r3/runtime', H + 'smoke/my_r3_%s/runtime' % t)],
                                                           'revision', 'rev11')
# constraint 4: v3 vs new M_Y differ in the same leaves, with the same arm values, as v2 vs old M_Y
arm_old, arm_new, c4 = {}, {}, []
for name in ('job_payload.json', 'frozen_roots.json'):
    v2 = flat(json.loads(open(OLD + 'cl417-mx-s20261007-v2/' + name, 'rb').read()))
    myo = flat(json.loads(open(OLD + 'cl417-my-s20261007-v1/' + name, 'rb').read()))
    v3 = flat(json.loads(open(NEW('cl417-mx-s20261007-v3') + '/' + name, 'rb').read()))
    myn = flat(json.loads(open(NEW('cl417-my-s20261007-v3') + '/' + name, 'rb').read()))

    def norm(v, arm_dir, rid):
        return v.replace(H + arm_dir, H + '<ARM>').replace(rid, '<ID>') if isinstance(v, str) else v
    keys = sorted(set(v2) | set(myo) | set(v3) | set(myn))
    for k in keys:
        old_pair = (norm(v2.get(k), 'mx_r2', 'cl417-mx-s20261007-v2'), norm(myo.get(k), 'my_r2', 'cl417-my-s20261007-v1'))
        new_pair = (norm(v3.get(k), 'mx_r3', 'cl417-mx-s20261007-v3'), norm(myn.get(k), 'my_r3', 'cl417-my-s20261007-v3'))
        if k.endswith('.entry_code_sha256.train_entry.py'):
            continue  # the same in both arms within each package (checked in P1/P2), different between packages by design
        if old_pair != new_pair:
            c4.append({'file': name, 'key': k, 'old_pair': old_pair, 'new_pair': new_pair})
print('CONSTRAINT_4 leaves where (v3, new M_Y) differ from (v2, old M_Y) after normalising names: %d' % len(c4))
for r in c4[:50]:
    print('  C4 %s' % json.dumps(r)[:400])
mx_te = flat(json.loads(open(NEW('cl417-mx-s20261007-v3') + '/job_payload.json', 'rb').read()))['.common.entry_code_sha256.train_entry.py']
my_te = flat(json.loads(open(NEW('cl417-my-s20261007-v3') + '/job_payload.json', 'rb').read()))['.common.entry_code_sha256.train_entry.py']
print('CONSTRAINT_4 entry digest v3 %s new M_Y %s same=%s' % (mx_te, my_te, mx_te == my_te))
report['constraint_4'] = {'differences': c4, 'entry_digest_v3': mx_te, 'entry_digest_my': my_te}
unexpected = sum(r['counts'].get('UNEXPECTED', 0) for k, r in report.items() if k.startswith('P'))
data = json.dumps(report, indent=1, sort_keys=True, ensure_ascii=False).encode('utf-8') + b'\n'
with open(out_json, 'xb') as f:
    f.write(data)
print('DIFF_LISTS %s sha256=%s' % (out_json, sha(data)))
print('UNEXPECTED %d CONSTRAINT_4_DIFFERENCES %d ENTRY_SAME_BOTH_ARMS %s' % (unexpected, len(c4), mx_te == my_te))
sys.exit(0 if unexpected == 0 and not c4 and mx_te == my_te else 10)
