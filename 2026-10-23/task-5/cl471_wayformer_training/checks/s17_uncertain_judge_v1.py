"""Judge of the saved outputs of s17_uncertain_142_v1.sh and of s13_prefreeze_142_v1.sh (16 batches).  Expectations fixed before sending.
usage: python -B checks/s17_uncertain_judge_v1.py UNCERTAIN_RECORD PREFREEZE_RECORD"""
import json
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent.parent
t, q = [(H / a).read_text(encoding='utf-8', errors='replace').replace('\r', '') for a in sys.argv[1:3]]
stop = (H / 'remote/stop_pilot2_monitor_v2.sh').read_text(encoding='utf-8')
bad = []
count = [0]


def check(name, ok, seen=''):
    count[0] += 1
    print('%s %s | observed %s' % ('OK  ' if ok else 'DIFF', name, seen))
    if not ok:
        bad.append(name)


check('probe ran to its end', 'END_UNCERTAIN' in t)
rows = re.findall(r'^BATCH (\S+) (differences_line=\w+ compared_line=\w+ dst_line=\w+ receipt=\w+ file_list_copy=\w+) h5_bytes=(\d+)$', t, re.M)
check('release regexes and file-list copy, every repacked batch', len(rows) >= 16 and all('=no' not in r[1] for r in rows),
      (len(rows), [r[0] for r in rows if '=no' in r[1]]))
m = re.search(r'^PREFREEZE products=(\d+) records=(\d+) of 705832 differences=(\d+)', q, re.M)
check('prefreeze: keys, h5 paths, counts, every repacked batch', bool(m) and int(m.group(1)) == len(rows) and m.group(3) == '0', m and m.groups())
m = re.search(r'^BOUND files=(\d+) differ=(\d+)', t, re.M)
check('inputs the launch checker wants equal to gate 2b', bool(m) and m.group(2) == '0' and int(m.group(1)) == 42, m and m.groups())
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
