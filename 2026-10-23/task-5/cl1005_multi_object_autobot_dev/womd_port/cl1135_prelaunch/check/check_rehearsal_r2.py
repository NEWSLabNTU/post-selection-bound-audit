"""P-1 to P-8 from the fetched raw outputs (results/): prints observed and expected for every item.
usage: check_rehearsal.py RESULTS_DIR"""
import hashlib
import json
import os
import re
import sys

R = sys.argv[1]
rd = lambda n: open(os.path.join(R, n), encoding='utf-8').read()  # noqa: E731
sha = lambda n: hashlib.sha256(open(os.path.join(R, n), 'rb').read()).hexdigest()  # noqa: E731
bad = []


def eq(k, want, got):
    ok = want == got
    if not ok:
        bad.append(k)
    print('%s | expected %s | observed %s | %s' % (k, want, got, 'OK' if ok else 'DIFFERENT'))


b = json.loads(rd('pre_b_r2/PREFLIGHT_B.json'))
eq('P-1..3 preflight verdict', True, b['pass'])
eq('P-1..3 checks in it', 9, len(b['checks']))
for n, c in b['checks'].items():
    eq('  %s: false items' % n, [], [k for k, v in c.items() if v is False])
log = rd('chain.log')
ref = re.findall(r'args: \[(.*?)\]\n(.*?)\nrc=(\d+)', log)
eq('P-4 formal bytes, calls that must not start', 6, len(ref))
eq('P-4 all refused with rc 3', [('NOT STARTED', '3')] * 6, [(x[1][:11], x[2]) for x in ref])
eq('P-4 argument counts named', ['got 0', 'got 1', 'got 2', 'got 4'], [re.search(r'got \d', x[1]).group(0) for x in ref if 'got ' in x[1]])
eq('P-5/P-8 no formal folder after the refusals', 3, len(re.findall(r"cannot access '/home/thsxw/cl131/cl1005_multiobj/womd/formal(?:_release|_launch)?'", log)))
for name, text, rc in (('two arguments', 'got 2', 3), ('wrong digest', 'release digest differs', 3), ('high gate', 'MiB free, the gate is 40000 MiB', 3), ('second start', 'run folder exists', 3)):
    m = re.search(r'(NOT STARTED: [^\n]*)\n%s rc=(\d+)' % name, log)
    eq('P-5 %s' % name, (True, rc), (bool(m) and text in m.group(1), int(m.group(2)) if m else None))
eq('P-7 launcher answer', 'STARTED\nstart rc=0', (re.search(r'^STARTED\nstart rc=0$', log, re.M) or [None])[0])
pid = re.search(r'^pid: (\d+)$', log, re.M).group(1)
eq('P-7 pid file', pid, rd('launch/PID').strip())
p = re.search(r'^process: (.*)$', log, re.M).group(1).split()
eq('P-7 process line: pid, account, nice', [pid, 'thsxw', '19'], p[:3])
first = re.search(r'^first log line: (.*)$', log, re.M).group(1)
eq('P-7 first log line is the first event', rd('run/EVENTS.jsonl').splitlines()[0], first)
rel = re.search(r'^launcher_sha256=(\S+) release_sha256=(\S+) start_line_sha256=(\S+)$', rd('launch/BEFORE.txt'), re.M)
W = '/home/thsxw/cl131/cl1005_multiobj/womd'
eq('P-4 arguments of the running process', ('python -B wmo_label.py --mode standin --config %s/cl1135/config_reh.json --config-sha %s --root %s/cl1135/reh/formal/root --release %s/cl1135/reh/formal_release/RELEASE.json --release-sha %s --shared-line %s'
                                           % (W, sha('config_reh.json'), W, W, rel.group(2), rel.group(3))).split(), p[8:])
eq('P-4 launcher digest in the evidence', hashlib.sha256(open('stage/launch_rehearsal.sh', 'rb').read()).hexdigest(), rel.group(1))
eq('P-8 release digest', sha('RELEASE.json'), rel.group(2))
for n in ('BEFORE.txt', 'AFTER.txt'):
    t = rd('launch/' + n)
    eq('P-6 %s: card, two disks, RAM' % n, [1, 2, 1], [len(re.findall(r'gpu0 free_mib=\d+ used_mib=\d+', t)), len(re.findall(r'^/(?:mnt/evo|home) +\d+', t, re.M)), len(re.findall(r'^MemAvailable: +\d+ kB', t, re.M))])
d = rd('launch/DURING.txt').splitlines()
rows = [x for x in d if x.startswith('  pid=')]
eq('P-6 during: every process row has pid, account, memory', len(rows), sum(bool(re.fullmatch(r'  pid=\d+ user=\S+ used_mib=\d+', x)) for x in rows))
eq('P-6 during: our forward child was seen on the card', True, any('user=thsxw' in x for x in rows))
e = json.loads(rd('launch/END_FACTS.json'))
done = json.loads(rd('run/DONE.json'))
eq('P-6 exit code, three places', (0, 0, 0), (e['exit_code'], int(rd('launch/EXIT')), done['exit_code']))
eq('P-6 digests in END_FACTS', (sha('run/DONE.json'), done['results']['RESULTS_MAIN.json'], done['results']['RESULTS_DESCRIPTIVE.json'], sha('ACCESS_LOG_WOMD_MULTI.jsonl'), sha('run/ACCESS_20261212.jsonl')),
   (e['final_record_sha256'], e['results_main_sha256'], e['results_descriptive_sha256'], e['server_log_sha256'], e['access_record_sha256']))
fl = [x.split(' ', 4) for x in rd('launch/FILES.txt').splitlines()]
eq('P-6 file list: files', sorted(['ACCESS_LOG_WOMD_MULTI.jsonl', 'root/RESULTS_DESCRIPTIVE.json', 'root/RESULTS_MAIN.json', 'root/SCENE_TOTALS_MAIN.csv', 'root/run/ACCESS_20261212.jsonl', 'root/run/DONE.json', 'root/run/EVENTS.jsonl',
                                   'root/work/child.err', 'root/work/child_cpu.json', 'root/work/child_gpu.json']), sorted(x[4] for x in fl if x[0] == 'f'))
eq('P-6 no file readable by others', [], [x for x in fl if x[0] == 'f' and x[1] != '600'])
eq('P-8 release fields gate', 1, log.count('CHECK_RELEASE PASS'))
eq('P-8 release maker refusals', ['four arguments are needed', 'ruling file absent or digest differs', 'config digest differs', 'release file exists'], re.findall(r'^NOT WRITTEN: (.*)$', log, re.M))
eq('chain reached its end', 1, len(re.findall(r' chain end$', log, re.M)))
print('CHECK_REHEARSAL', 'FAIL: %s' % bad if bad else 'PASS')
