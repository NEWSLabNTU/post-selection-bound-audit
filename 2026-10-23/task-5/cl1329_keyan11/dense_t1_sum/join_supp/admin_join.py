"""Administrative check of the supplementary joint reading, r1 and r2 (research 11, 2026-12-22). Prints digests, file
names, the projection status and presence flags only: never a point, band, count, sentence or summary value.
r1 (ssh_log #10572): event folder holds request.sh and sent only; logged stdout is exactly b'HOLD schema\\n'; rc 1.
r2 (ssh_log #10587): event folder and log folder hold exactly the expected files, all owner-only (owner_only.py);
sha256(joinx.json) equals the accepted digest; b'JOIN ' + joinx.json + b'\\n' equals the logged stdout and its digest;
request.sh equals request.txt and the sent digest; stderr empty; meta rc 0; validate_join_r2 accepts the groups;
the record names the r2 folder, the deployed FILES.json digest and the addendum digest.
usage (from T5): python -I -B cl1329_keyan11/dense_t1_sum/join_supp/admin_join.py <accepted sha256>"""
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

T = Path(r'D:\Codex\2026-10-23\task-5')
HERE = T / 'cl1329_keyan11/dense_t1_sum/join_supp'
DSUM = HERE.parent
LOG = T / 'cl131_post_seed2_tools/phase_b/ssh_log'
accepted = sys.argv[1]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def module(path, key, pin):
    src = path.read_bytes()
    assert sha(src) == pin
    spec = importlib.util.spec_from_file_location(key, path)
    m = importlib.util.module_from_spec(spec)
    exec(compile(src, str(path), 'exec'), m.__dict__)
    return m


acl = module(T / 'cl1330_keyan10/t1/exit_custody/owner_only.py', 'acl_admin',
             '25a74dce42e47dea3f954ccbf4b435c81a7e48ae6a3025c8ce8258bf29ca2064')
v = module(HERE / 'validate_join_r2.py', 'validate_admin',
           'c4f87bbfccd20165e5850c095376c7d5a8e9a5e512fb5750c2250448b3e0edd6')
rows = []


def line(name, observed, expected):
    rows.append((name, observed == expected, observed, expected))


# r1
E1 = DSUM / 'DenseTNT-CL1330-T1-a01-joinx-r1'
L1 = LOG / '10572_10.4.42.241'
line('r1 event files', sorted(p.name for p in E1.iterdir()), ['request.sh', 'sent'])
m1 = json.loads((L1 / 'meta.json').read_bytes())
line('r1 stdout', (L1 / 'stdout.txt').read_bytes(), b'HOLD schema\n')
line('r1 meta rc / n / request', [m1['rc'], m1['n'], m1['request_sha256']],
     [1, 10572, sha((E1 / 'request.sh').read_bytes())])
# r2
E2 = DSUM / 'DenseTNT-CL1330-T1-a01-joinx-r2'
L2 = LOG / '10587_10.4.42.241'
ev = sorted(p.name for p in E2.iterdir())
lg = sorted(p.name for p in L2.iterdir())
line('r2 event files', ev, ['joinx.json', 'request.sh', 'sent'])
line('r2 log files', lg, ['meta.json', 'request.txt', 'stderr.txt', 'stdout.txt'])
private = []
for p, folder in [(E1, True), (E2, True), (L2, True)] + [(E2 / x, False) for x in ev] + [(L2 / x, False) for x in lg]:
    try:
        acl.private(p, folder)
        private.append(True)
    except Exception:
        private.append(False)
line('owner-only ACL on 3 folders and %d files' % (len(ev) + len(lg)), all(private), True)
body = (E2 / 'joinx.json').read_bytes()
meta = json.loads((L2 / 'meta.json').read_bytes())
req = (E2 / 'request.sh').read_bytes()
line('sha256(joinx.json)', sha(body), accepted)
line('stdout.txt equals JOIN + joinx.json + newline', (L2 / 'stdout.txt').read_bytes() == b'JOIN ' + body + b'\n', True)
line('meta stdout_sha256', meta['stdout_sha256'], sha(b'JOIN ' + body + b'\n'))
line('meta rc', meta['rc'], 0)
line('stderr bytes', len((L2 / 'stderr.txt').read_bytes()), 0)
line('request.sh equals request.txt', req == (L2 / 'request.txt').read_bytes(), True)
line('sent equals sha256(request)', (E2 / 'sent').read_bytes().decode('ascii'), sha(req))
line('meta request_sha256 / n', [meta['request_sha256'], meta['n']], [sha(req), 10587])
r = json.loads(body)
g = r['groups']
line('validate_join_r2 accepts', v.accepted(g), True)
line('extraction / attempt', [r['extraction'], r['attempt']], ['DenseTNT-CL1330-T1-a01-joinx-r2', 'DenseTNT-CL1330-T1-a01'])
rec = g['record']
line('record folder', rec['folder'], '/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1_joinx_r2')
line('record code_files / added', [rec['code_files'], rec['added_sha256']],
     ['6ebf28f63d4a0e39feee51aa4b9a6c37669e80647fda60bff4c185432ffb3aa2',
      '3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b'])
p = g['projection']
for name, ok, obs, exp in rows:
    print('%s | %s | observed %s | expected %s' % ('ok' if ok else 'MISMATCH', name, obs, exp))
print('times', meta['start'], meta['end'], '| request', sha(req), '| bytes', len(body), '| binding', r['binding'])
print('record: result_sha256 %s record_sha256 %s first_read_sha256 %s' % (
    rec['result_sha256'], rec['record_sha256'], rec['first_read_sha256']))
flags = {'status': p['status']}
if p['status'] == 'complete':
    flags.update(L_point=p['L']['point'] is not None, K_point=p['K']['point'] is not None,
                 L_band='suppressed' if (p['L']['band'] or {}).get('suppressed') else
                 ('present' if p['L']['band'] else None),
                 K_band='suppressed' if (p['K']['band'] or {}).get('suppressed') else
                 ('present' if p['K']['band'] else None),
                 support_seeds=sum(1 for x in p['support'].values() if x is not None),
                 sentence_B_clause=p['sentence_B_clause'] is not None, reading_text=p['reading_text'] is not None,
                 reason=p['reason'] is not None)
else:
    flags.update(failure=p['failure'], analysis_status=p['analysis_status'])
print('projection (status and presence only):', json.dumps(flags, sort_keys=True))
for s, row in sorted(g['summary'].items()):
    al = [k for k in row if k.startswith('alignment_')]
    small = sorted(k for k, c in row.items() if c is not None and set(c) == {'n'})
    none = sorted(k for k, c in row.items() if c is None)
    print('summary %s: alignment items %d (raw %d, abstain %d); statistics present %s; small cells kept as n only: %s;'
          ' absent: %s' % (s, len(al), sum(k.startswith('alignment_raw_') for k in al),
                           sum(k.startswith('alignment_abstain_') for k in al),
                           sorted(k for k in ('R2', 'R2_above_09', 'holdout_R2', 'interaction_rms', 'W')
                                  if row.get(k) is not None), small, none))
print('RESULT: ' + ('PASS' if all(x[1] for x in rows) else 'FAIL'))
