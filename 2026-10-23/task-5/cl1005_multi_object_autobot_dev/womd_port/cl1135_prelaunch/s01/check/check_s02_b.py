"""P-1 to P-9 and Q-1 from the fetched raw outputs: observed against expected, item by item.  P-1 to P-3 and Q-1 from the first run (s01), P-4 to P-9 from the second (s02).
usage: check_s02.py FETCHED_S01 FETCHED_S02"""
import glob
import hashlib
import json
import os
import re
import sys

R = sys.argv[1]
R2 = sys.argv[2]
rb = lambda n: open(os.path.join(R, n), 'rb').read()  # noqa: E731
rd = lambda n: rb(n).decode('utf-8')  # noqa: E731
sha = lambda n: hashlib.sha256(rb(n)).hexdigest()  # noqa: E731
st = lambda n: hashlib.sha256(open(('stage/' if n == 'preflight_b_r3.py' else 'stage_r2/') + n, 'rb').read()).hexdigest()  # noqa: E731
bad, count = [], 0


def eq(k, want, got):
    global count
    count += 1
    if want != got:
        bad.append(k)
    print('%s | expected %s | observed %s | %s' % (k, str(want)[:700], str(got)[:700], 'OK' if want == got else 'DIFFERENT'))


log = rd('chain.log')
W = '/home/thsxw/cl131/cl1005_multiobj/womd'
D = W + '/cl1135/s02'
eq('chain reached its end', 1, len(re.findall(r' chain end$', log, re.M)))
# Q-1
sel = json.loads(rd('SELECTED.json'))
eq('Q-1 chosen, spare', (200, 2), (len(sel['chosen']), len(sel['spare'])))
eq('Q-1 the failing scene of the earlier run is excluded by name', True, '00020' in {x['shard'] for x in sel['excluded']} and all(x['reason'].startswith('IndexError') for x in sel['excluded']))
eq('Q-1 no excluded scene among the chosen', 0, len({x['scenario_id'] for x in sel['excluded']} & {x['scenario_id'] for x in sel['chosen'] + sel['spare']}))
eq('Q-1 guard refusals during the choice', '0', re.search(r'guard refusals (\d+)', rd('select.log')).group(1))
old = open('../fetched/pre_b_r2.log', encoding='utf-8').read()
eq('Q-1 must fail, existing output: with such a scene in the set the scan stops', True, '"stopped": "IndexError: index 0 is out of bounds for axis 0 with size 0"' in old)
# P-1 to P-3
for c, names in (('positive', ['P1_state_before_the_load', 'P1_registered_load_in_formal_order', 'P2_training_scenes', 'P3_no_access', 'run_reached_the_opening']), ('neg_load', ['P1_must_fail', 'P1_state_before_the_load', 'P3_no_access', 'run_reached_the_opening']),
                 ('neg_mask', ['P1_registered_load_in_formal_order', 'P1_state_before_the_load', 'P2_must_fail', 'P3_no_access', 'run_reached_the_opening']), ('neg_guard', ['P3_must_fail'])):
    b = json.loads(rd('pre_%s/PREFLIGHT_B.json' % c))
    eq('P-1..3 %s: check groups' % c, sorted(names), sorted(b['checks']))
    eq('P-1..3 %s: false items' % c, [], [(n, k) for n, x in b['checks'].items() for k, v in x.items() if v is False])
    eq('P-1..3 %s: verdict, script' % c, (True, st('preflight_b_r3.py')), (b['as_it_must_be'], b['script_sha256']))
b = json.loads(rd('pre_positive/PREFLIGHT_B.json'))
p2 = b['checks']['P2_training_scenes']
eq('P-2 scenes, native branch at least once, each item count', (202, True, [p2['native_branch']] * 9), (p2['scenes'], p2['native_branch'] >= 1, list(p2['items'].values())))
eq('P-1 native modules loaded before the call', [], [k for k in ('window_candidates_stage0_v2', 'unitraj', 'unitraj.datasets.base_dataset', 'unitraj.datasets.common_utils', 'metadrive', 'scenarionet', 'causal_labels_pb2') if b['modules'][k]['loaded_before_the_call']])
eq('P-1 types returned', ('window_candidates_stage0_v2.Stage0Dataset', 'CausalLabels'), (b['checks']['P1_registered_load_in_formal_order']['dataset_type'], b['checks']['P1_registered_load_in_formal_order']['annotation_type']))
eq('P-1 must fail, reason', 'Stop: provider_setup: Stage0 module binds another UniTraj root', json.loads(rd('pre_neg_load/PREFLIGHT_B.json'))['checks']['P1_must_fail']['said'])
eq('P-2 must fail, reason', 'Stop: mask_identity: native mask differs from source validity', json.loads(rd('pre_neg_mask/PREFLIGHT_B.json'))['checks']['P2_must_fail']['said'])
R, log = R2, open(os.path.join(R2, 'chain.log'), encoding='utf-8').read()
eq('second chain reached its end', 1, len(re.findall(r' chain end$', log, re.M)))
# unit cases of P-5 to P-7
unit = [x for x in log.splitlines() if ' | expected ' in x and x.rsplit('| ', 1)[-1] in ('OK', 'DIFFERENT')]
sec = lambda a, z: log.split(a, 1)[1].split(z, 1)[0]  # noqa: E731
g = [x for x in sec('== P-5, P-7 unit cases', '== P-8').splitlines() if ' | ' in x]
eq('P-5, P-7 unit cases', (11, 11), (len(g), sum(x.endswith('| OK') for x in g)))
v = [x for x in sec('== P-6, P-7 evidence cases', 'formal folders').splitlines() if ' | ' in x]
eq('P-6, P-7 evidence cases', (4, 4), (len(v), sum(x.endswith('| OK') for x in v)))
# P-8
s8 = sec('== P-8 release', '== P-4 refusals')
rc = dict(re.findall(r'^([a-z][a-z ]+) rc=(\d+)$', s8, re.M))
eq('P-8 return codes', {'digest not filled in': '3', 'four arguments': '3', 'signature digest differs': '3', 'config digest differs': '3', 'registered digest differs': '3', 'release': '0', 'second release': '3', 'verify': '0', 'verify with another line': '3'}, rc)
eq('P-8 reasons', ['the digest of the signature record is not filled in', 'five arguments are needed', 'signature record differs from the approved digest', 'config digest differs', 'registered release absent or digest differs', 'release file exists'], re.findall(r'^NOT WRITTEN: (.*)$', s8, re.M))
eq('P-8 the frozen gate', (1, 1, 1), (s8.count('RELEASE ACCEPTED, locators 5867'), s8.count('RELEASE REFUSED: start line of the shared access log not bound'), s8.count('CHECK_RELEASE PASS')))
rel = json.loads(rd('RELEASE.json'))
eq('P-8 fields', sorted(['purpose', 'mode', 'run_root', 'config_sha256', 'registered_release', 'owner_ruling', 'shared_log_start_line_sha256']), sorted(rel))
line = open('stage_r2/REH_LINE_SHA.txt').read().strip()
eq('P-8 the line read back on the PC is the one in the release', line, rel['shared_log_start_line_sha256'])
eq('P-8 digest file kept', sha('RELEASE.json'), rd('RELEASE.json.sha256').split()[0])
# P-4
s4 = sec('== P-4 refusals', '== quick exit')
eq('P-4 refusals', {'two arguments': '3', 'release digest differs': '3', 'environment script fails': '3', 'environment script absent': '3', 'common file differs': '3'}, dict(re.findall(r'^([a-z][a-z ]+) rc=(\d+)$', s4, re.M)))
eq('P-4 reasons', ['three arguments are needed', 'release digest differs', 'environment script failed', 'environment script failed', 'common file absent or digest differs'], [re.match('|'.join(['three arguments are needed', 'release digest differs', 'environment script failed', 'common file absent or digest differs']), x).group(0) for x in re.findall(r'NOT STARTED: ([^\n]*)', s4)])
eq('P-4 no run folder after the refusals', 3, len(re.findall(r"cannot access '%s/[a-z_]+/formal'" % re.escape(D), s4)))
# quick exit
q = sec('== quick exit', '== rehearsal')
eq('P-7 a process that leaves at once: not confirmed, rc 4; its own status 3; openings 0', (1, '4', '3', 0), (q.count('NOT CONFIRMED'), re.search(r'quick exit rc=(\d+)', q).group(1), re.search(r'^rc=(\d+) signal=none', q, re.M).group(1), json.loads(q[q.index('\n{') + 1:q.rindex('}') + 1])['label_openings']))
# rehearsal
s = sec('== rehearsal, synthetic labels', '== P-6, P-7 evidence cases')
eq('P-7 started and read back', 1, len(re.findall(r'^STARTED\nstart rc=0$', s, re.M)))
eq('P-5 second start refused', (True, '3'), (bool(re.search(r'NOT STARTED: run root exists', s)), re.search(r'second start rc=(\d+)', s).group(1)))
pid = rd('ev/PID').strip()
p = re.search(r'^pid=(\d+) ppid=(\d+) comm=(\S+) exe=\S+ cmd=(.*)$', rd('ev/PROCESS.txt'), re.M)
eq('P-7 pid, program', (pid, 'python'), (p.group(1), os.path.basename(p.group(3))))
eq('P-4, P-7 command line of the running process', 'python -B wmo_label.py --mode standin --config %s/config_reh.json --config-sha %s --root %s/reh/formal/root --release %s/reh/formal_release/RELEASE.json --release-sha %s --shared-line %s' % (D, st('config_reh.json'), D, D, sha('RELEASE.json'), line), p.group(4))
eq('P-7 first log line shown is the first event', rd('run/EVENTS.jsonl').splitlines()[0], re.search(r'^first log line: (.*)$', s, re.M).group(1))
srv = [json.loads(x) for x in rd('ACCESS_LOG_WOMD_MULTI.jsonl').splitlines()]
eq('P-7 pid equals the one the label process wrote itself', pid, str(srv[0]['pid']))
eq('P-4 digests in the evidence: caller, release, start line', (st('call_rehearsal.sh'), sha('RELEASE.json'), line), re.search(r'^caller \S+ (\S+) release (\S+) start_line (\S+) ', rd('ev/CALL.txt')).groups())
e, done = json.loads(rd('ev/POST_EXIT.json')), json.loads(rd('run/DONE.json'))
eq('P-6, P-7 exit status in three places', ('0', 0, 0), (re.search(r'^rc=(\d+) ', rd('ev/EXIT')).group(1), e['4_exit']['returncode'], done['exit_code']))
acc = [os.path.basename(x) for x in glob.glob(os.path.join(R, 'run', 'ACCESS_*'))]
eq('P-6 four items, digests', (acc, sha('run/' + acc[0]), True, True, ['reserved_before_open', 'closed'], sha('ACCESS_LOG_WOMD_MULTI.jsonl'), sha('run/DONE.json'), done['results']['RESULTS_MAIN.json'], done['results']['RESULTS_DESCRIPTIVE.json'], 1, []),
   (e['1_access_record']['names'], e['1_access_record']['sha256'], e['2_event_log']['scan_started'], e['2_event_log']['scan_finished'], e['3_server_log']['events'], e['3_server_log']['sha256'], e['final_record']['sha256'], e['results_main_sha256'], e['results_descriptive_sha256'], e['label_openings'], e['disagreements']))
eq('P-6 copy of the server-side log is byte-equal', sha('ACCESS_LOG_WOMD_MULTI.jsonl'), sha('ev/SERVER_LOG_LINES.txt'))
eq('P-6 check of the evidence', 'EVIDENCE COMPLETE', rd('ev/EVIDENCE_CHECK.txt').splitlines()[-1])
eq('P-6 no file of the run readable by others', [], [x for x in rd('ev/FILES.txt').splitlines() if x.startswith('f') and x.split()[1] != '600'])
d = rd('ev/DURING.txt')
eq('P-6 during: our forward child was seen on the card, last event has a time', (True, True), ('user=thsxw' in d, bool(re.search(r'^last_event "time": "', d, re.M))))
eq('evidence folder outside the run folder', True, bool(re.search(r'^evidence: %s/reh/formal_launch/' % re.escape(D), s, re.M)))
eq('formal folders absent at the end', 3, len(re.findall(r"cannot access '%s/formal(?:_launch|_release)?'" % re.escape(W), log.split('formal folders (must be absent)')[1])))
free = [int(x) for x in re.findall(r'free_mib=(\d+)', d + rd('ev/BEFORE.txt') + rd('ev/AFTER.txt'))]
print('information: GPU 0 free memory during the rehearsal, smallest', min(free), 'MiB; failed samples', (d + rd('ev/BEFORE.txt') + rd('ev/AFTER.txt')).count('SAMPLE FAILED'))
print('CHECK_S01', count, 'items,', len(bad), 'different', 'FAIL: %s' % bad if bad else 'PASS')
sys.exit(1 if bad else 0)
