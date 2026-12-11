"""Pre-release judge (CL555 ruling 3 item 1) of one run each of s17_uncertain_142_v1.sh and s13_prefreeze_142_v1.sh over ALL 20 batches.
Built from checks/s18_uncertain_judge_v2.py; only tightened: exactly 20 repacked batches, and the prefreeze run covers all 705832 records.
usage: python -B checks/s18_prerelease_judge_v1.py UNCERTAIN_RECORD PREFREEZE_RECORD"""
import json
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent.parent
t, q = [(H / a).read_text(encoding='utf-8', errors='replace').replace('\r', '') for a in sys.argv[1:3]]
stop = (H / 'remote/stop_pilot2_monitor_v2.sh').read_text(encoding='utf-8')
bad = []
count = [0]


def bound_expected():
    """Distinct paths of the pinned config's bound files, built as the probe builds its map."""
    p = H / 'records/s11_fixtures/home/thsxw/wf_train/configs/gate2b_s1_pin.json'
    f = {k: v['value'] for k, v in json.loads(p.read_text(encoding='utf-8'))['fields'].items()}
    lib, root = f['site_pth_bindings']['purelib'], f['unitraj_root']
    want = {lib + '/' + k for k in f['site_pth_bindings']['files']} | {lib + '/' + k for k in f['bound_import_sha256']}
    want |= {root + '/' + k for k in f['bound_source_sha256']} | {f[k]['path'] for k in ('upstream_config_yaml', 'method_yaml')}
    return len(want)


BOUND_EXPECTED = bound_expected()
print('BOUND_EXPECTED %d (from the pinned config)' % BOUND_EXPECTED)


def check(name, ok, seen=''):
    count[0] += 1
    print('%s %s | observed %s' % ('OK  ' if ok else 'DIFF', name, seen))
    if not ok:
        bad.append(name)


check('probe ran to its end', 'END_UNCERTAIN' in t)
rows = re.findall(r'^BATCH (\S+) (differences_line=\w+ compared_line=\w+ dst_line=\w+ receipt=\w+ file_list_copy=\w+) h5_bytes=(\d+)$', t, re.M)
check('release regexes and file-list copy, every repacked batch', len(rows) == 20 and all('=no' not in r[1] for r in rows),
      (len(rows), [r[0] for r in rows if '=no' in r[1]]))
m = re.search(r'^PREFREEZE products=(\d+) records=(\d+) of 705832 differences=(\d+)', q, re.M)
check('prefreeze: keys, h5 paths, counts, every repacked batch', bool(m) and int(m.group(1)) == len(rows) == 20 and m.group(2) == '705832' and m.group(3) == '0', m and m.groups())
m = re.search(r'^BOUND files=(\d+) differ=(\d+)', t, re.M)
check('inputs the launch checker wants equal to gate 2b', bool(m) and m.group(2) == '0' and int(m.group(1)) == BOUND_EXPECTED, m and m.groups())
P = '/tmp3/thsxw_wf/pilot2'
pilot = re.findall(r'^PILOT pid=(\d+) cwd=(\S+) fd1=(\S+) ppid=(\d+)$', t, re.M)
check('pilot stop: cwd and fd 1 of both', len(pilot) == 2 and all(p[1] == P and p[2] == P + '/run_dual.log' for p in pilot), pilot)
check('pilot stop: parent', len(pilot) == 2 and pilot[1][3] == pilot[0][0])
check('pilot stop: script digest', re.search(r'^S_SHA=([0-9a-f]{64})', stop, re.M).group(1) in t)
check('pilot stop: two ends', '\nPILOT_ENDS 2\n' in t)
e = re.search(r'^MIG_EVENT (\{.*\})$', t, re.M)
check('the bus check passed on the MIG instance', bool(e) and json.loads(e.group(1)).get('bus_id') == '00000000:01:00.0', e and e.group(1))
print('UNCERTAIN items=%d differences=%d %s' % (count[0], len(bad), bad))
print('H5_BYTES batches=%d total=%d' % (len(rows), sum(int(r[2]) for r in rows)))
sys.exit(1 if bad else 0)
