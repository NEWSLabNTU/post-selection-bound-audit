"""Administrative check of one bandx-r1 return (research 11, 2026-12-23).  Prints file names, digests, status and
window counts only: never a point, band, mean or any other value of a cell (the DenseTNT values stay in its restricted
event folder; the dispatch gives the coordinator only status, digests, window counts and which model lacks data).
Checks: event and log folders hold exactly the expected files, all owner-only (owner_only.py); sha256(bandx.json) is
the accepted digest; b'BAND ' + bandx.json + b'\\n' is the logged stdout; request.sh equals request.txt and the sent
digest; stderr empty; meta rc 0 and log number; validate_band accepts; extraction, attempt, binding.
presence(groups) is the only text built from the return: model, pooled status and reasons, window and aligned counts,
and per cell whether a value is present or count only.
usage (from T5): python -I -B cl1329_keyan11/dense_bands/admin_band.py <dt|ab|wf> <accepted sha256> <log n> <binding>"""
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

T = Path(r'D:\Codex\2026-10-23\task-5')
HERE = T / 'cl1329_keyan11/dense_bands'
LOG = T / 'cl131_post_seed2_tools/phase_b/ssh_log'
NAMES = {'dt': ('DenseTNT', 'DenseTNT-CL1330-T1-a01-bandx-r1', 'DenseTNT-CL1330-T1-a01'),
         'ab': ('AutoBot', 'AutoBot-WOMD-CL436-bandx-r1', 'AutoBot-WOMD-CL436-formal_dev35_evo20'),
         'wf': ('Wayformer', 'Wayformer-WOMD-CL1313-bandx-r1', 'WF-MAIN-CL1313-a01')}
CHECK = '281f997ce4a8278a12fd6c82d930c364d9e96aff9ac54a1dac8cd49e1852366d'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def module(path, key, pin):
    src = path.read_bytes()
    assert sha(src) == pin
    spec = importlib.util.spec_from_file_location(key, path)
    m = importlib.util.module_from_spec(spec)
    exec(compile(src, str(path), 'exec'), m.__dict__)
    return m


def presence(g):
    """Status, counts and presence only (no value of any cell)."""
    out = ['model %s; ordered window lists the same in the three seeds: %s' % (g['model'], g['ordered_ids_same'])]
    for s in sorted(g['seeds']):
        x = g['seeds'][s]
        cells = {c: ('value present' if 'mean' in v else 'count only') for c, v in sorted(x['cells'].items())}
        out.append('seed %s: windows %d, windows with at least 32 candidates %d; reproduced the stored %d keys; '
                   'cells %s' % (s, x['windows'], x['aligned'], x['reproduce']['stored_keys'], cells))
    p = g['pooled']
    if p['status'] == 'pooled':
        cells = {c: ('value present' if 'point' in v else 'count only') for c, v in sorted(p['cells'].items())}
        out.append('pooled: windows %d, windows with at least 32 candidates %d; cells %s' % (
            p['windows'], p['aligned'], cells))
    else:
        out.append('not pooled: %s' % '; '.join(p['reasons']))
    return out


def main(model, accepted, n, binding):
    acl = module(T / 'cl1330_keyan10/t1/exit_custody/owner_only.py', 'acl_admin',
                 '25a74dce42e47dea3f954ccbf4b435c81a7e48ae6a3025c8ce8258bf29ca2064')
    v = module(HERE / 'validate_band.py', 'validate_admin', CHECK)
    name, extraction, attempt = NAMES[model]
    rows = []

    def line(label, observed, expected):
        rows.append((label, observed == expected, observed, expected))
    E = HERE / ('%s-bandx-r1' % name)
    L = LOG / ('%04d_10.4.42.241' % n)
    ev = sorted(p.name for p in E.iterdir())
    lg = sorted(p.name for p in L.iterdir())
    line('event files', ev, ['bandx.json', 'request.sh', 'sent'])
    line('log files', lg, ['meta.json', 'request.txt', 'stderr.txt', 'stdout.txt'])
    private = []
    for p, folder in [(E, True), (L, True)] + [(E / x, False) for x in ev] + [(L / x, False) for x in lg]:
        try:
            acl.private(p, folder)
            private.append(True)
        except Exception:
            private.append(False)
    line('owner-only ACL on 2 folders and %d files' % (len(ev) + len(lg)), all(private), True)
    body = (E / 'bandx.json').read_bytes()
    meta = json.loads((L / 'meta.json').read_bytes())
    req = (E / 'request.sh').read_bytes()
    line('sha256(bandx.json)', sha(body), accepted)
    line('stdout.txt equals BAND + bandx.json + newline', (L / 'stdout.txt').read_bytes() == b'BAND ' + body + b'\n', True)
    line('meta stdout_sha256', meta['stdout_sha256'], sha(b'BAND ' + body + b'\n'))
    line('meta rc', meta['rc'], 0)
    line('stderr bytes', len((L / 'stderr.txt').read_bytes()), 0)
    line('request.sh equals request.txt', req == (L / 'request.txt').read_bytes(), True)
    line('sent equals sha256(request)', (E / 'sent').read_bytes().decode('ascii'), sha(req))
    line('meta request_sha256 / n', [meta['request_sha256'], meta['n']], [sha(req), n])
    r = json.loads(body)
    g = r['groups']
    line('validate_band accepts', v.accepted(g, name), True)
    line('extraction / attempt / binding', [r['extraction'], r['attempt'], r['binding']], [extraction, attempt, binding])
    for label, okk, obs, exp in rows:
        print('%s | %s | observed %s | expected %s' % ('ok' if okk else 'MISMATCH', label, obs, exp))
    print('times', meta['start'], meta['end'], '| request', sha(req), '| bytes', len(body))
    for x in presence(g):
        print(x)
    print('RESULT: ' + ('PASS' if all(x[1] for x in rows) else 'FAIL'))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4])
