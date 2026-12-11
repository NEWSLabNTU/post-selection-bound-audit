"""CL602 section 4 item 1: the replays' configuration, made by the generator that regen_check_cl602.py showed byte-equal to out_r2
(launch/make_payload_cl417.py, d7775971...), with only --arm-dir and --version changed, and the difference list against each arm.

Replays: M_X -> --arm mx --arm-dir mx_rp1 --version rp1 (run cl417-mx-s20261007-rp1); M_Y -> --arm my --arm-dir my_rp1 --version rp1.
Every other argument is the arm's own (host 241, placement_241_r2.json, bus 00000000:04:00.0, by-bus).
The difference list flattens job_payload.json, job.json, formal_application.json and frozen_roots.json as launch/config_diff.py does
(roots keyed by root_id) and puts every differing leaf in one class:
  N  name or directory: the replay's value equals the arm's with the arm folder and the run identity replaced (mx_r2 -> mx_rp1,
     cl417-mx-s20261007-v2 -> cl417-mx-s20261007-rp1; and for M_Y my_r2 -> my_rp1, cl417-my-s20261007-v1 -> cl417-my-s20261007-rp1);
  D  digest of a generated file: the SHA of a file whose own bytes equal the arm's after the same replacement (checked here);
  UNEXPECTED  anything else.
Writes only under OUT_ROOT (new).  Sends nothing.

usage: python -I -B gen_replay_configs_cl602.py OUT_ROOT"""
import hashlib, json, os, subprocess, sys

C = 'D:/Codex/2026-10-23/task-5/cl417_exposure_retraining/'
GEN = C + 'launch/make_payload_cl417.py'
GEN_SHA = 'd7775971ce0aca338cf1967871f3cf506459abd143103f28e9bcc197f4fd485e'
PLACE = C + 'launch/placement_241_r2.json'
PLACE_SHA = '13bf6dc35fa23d776dc578ff9aaeaf8651de5c40666a4cde4750072e84c7b458'
OUT_R2 = C + 'launch/out_r2/241/00000000_04_00.0/'
H = '/home/thsxw/cl417_exposure/'
ARMS = (('mx', 'mx_r2', 'cl417-mx-s20261007-v2', 'mx_rp1', 'rp1', 'cl417-mx-s20261007-rp1'),
        ('my', 'my_r2', 'cl417-my-s20261007-v1', 'my_rp1', 'rp1', 'cl417-my-s20261007-rp1'))
JSONS = ('job_payload.json', 'job.json', 'formal_application.json', 'frozen_roots.json')
sha = lambda b: hashlib.sha256(b).hexdigest()
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
out_root = sys.argv[1]
for p, h in ((GEN, GEN_SHA), (PLACE, PLACE_SHA)):
    with open(p, 'rb') as f:
        if sha(f.read()) != h:
            sys.exit('STOP: %s is not %s' % (p, h))


def flat(x, p='', out=None):  # as launch/config_diff.py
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


os.makedirs(out_root)
report, unexpected = {}, 0
for arm, arm_dir, arm_id, rp_dir, version, rp_id in ARMS:
    argv = [sys.executable, '-B', GEN, '--arm', arm, '--host', '241', '--arm-dir', rp_dir, '--version', version, '--placement', PLACE,
            '--by-bus', '--bus', '00000000:04:00.0', '--out-root', out_root]
    r = subprocess.run(argv, stdin=subprocess.DEVNULL, capture_output=True, text=True)
    print('RUN %s rc=%d' % (rp_id, r.returncode))
    print('  ' + r.stdout.strip().replace('\n', '\n  '))
    if r.returncode != 0:
        print('  stderr: ' + r.stderr.strip()[-800:])
        sys.exit(3)
    rp_out = os.path.join(out_root, '241', '00000000_04_00.0', rp_id)

    def sub(s):
        return s.replace(H + arm_dir + '/', H + rp_dir + '/').replace(H + arm_dir, H + rp_dir).replace(arm_id, rp_id) if isinstance(s, str) else s

    file_sha = {}
    for name in JSONS + ('start_241.sh',):
        with open(os.path.join(OUT_R2, arm_id, name), 'rb') as f:
            a = f.read()
        with open(os.path.join(rp_out, name), 'rb') as f:
            b = f.read()
        file_sha[name] = (sha(a), sha(b), sha(sub(a.decode('utf-8')).encode('utf-8')) == sha(b))
        print('FILE %s %s arm=%s replay=%s replay_equals_arm_after_replacement=%s' % (rp_id, name, sha(a), sha(b), file_sha[name][2]))
    rows = []
    for name in JSONS:
        with open(os.path.join(OUT_R2, arm_id, name), 'rb') as f:
            fa = flat(json.loads(f.read()))
        with open(os.path.join(rp_out, name), 'rb') as f:
            fb = flat(json.loads(f.read()))
        for k in sorted(set(fa) | set(fb)):
            va, vb = fa.get(k, '<absent>'), fb.get(k, '<absent>')
            if va == vb:
                continue
            if isinstance(va, str) and sub(va) == vb:
                cls = 'N'
            elif isinstance(va, str) and isinstance(vb, str) and len(va) == 64 and len(vb) == 64:
                cls = 'D?'
            else:
                cls = 'UNEXPECTED'
            rows.append({'file': name, 'key': k, 'arm': va, 'replay': vb, 'class': cls})
    # a digest leaf is D only if it is the SHA of one of the generated files whose bytes equal the arm's after the replacement
    gen = {}
    for base in ('formal_application.json', 'frozen_roots.json', 'job_payload.json', 'job.json'):
        gen[file_sha[base][1]] = (base, file_sha[base][0], file_sha[base][2])
    for row in rows:
        if row['class'] == 'D?':
            hit = gen.get(row['replay'])
            ok = bool(hit) and hit[1] == row['arm'] and hit[2]
            row['class'] = 'D' if ok else 'UNEXPECTED'
            row['digest_of'] = hit[0] if hit else None
    counts = {}
    for row in rows:
        counts[row['class']] = counts.get(row['class'], 0) + 1
    unexpected += counts.get('UNEXPECTED', 0)
    print('DIFF %s against %s: leaves differing %d, by class %s' % (rp_id, arm_id, len(rows), json.dumps(counts, sort_keys=True)))
    for row in rows:
        print('  %s %s %s | arm %s | replay %s%s' % (row['class'], row['file'], row['key'], json.dumps(row['arm'])[:110], json.dumps(row['replay'])[:110],
                                                 (' | digest of %s' % row['digest_of']) if row.get('digest_of') else ''))
    report[rp_id] = {'arm': arm_id, 'files_sha256': {k: {'arm': v[0], 'replay': v[1], 'equal_after_replacement': v[2]} for k, v in file_sha.items()},
                     'rows': rows, 'counts': counts}
data = json.dumps(report, indent=1, sort_keys=True, ensure_ascii=False).encode('utf-8') + b'\n'
with open(os.path.join(out_root, 'REPLAY_CONFIG_DIFF.json'), 'xb') as f:
    f.write(data)
print('REPLAY_CONFIG_DIFF.json %s' % sha(data))
print('UNEXPECTED %d' % unexpected)
sys.exit(0 if unexpected == 0 else 10)
