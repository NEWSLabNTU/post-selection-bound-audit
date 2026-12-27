"""P-1 to P-7 (dispatch CL1164) and what held before, from the fetched raw outputs: observed against expected, item by item.
usage: check_s05.py FETCHED"""
import datetime
import hashlib
import json
import os
import re
import sys

G = sys.argv[1]
rb = lambda n: open(os.path.join(G, n), 'rb').read()  # noqa: E731
rd = lambda n: rb(n).decode('utf-8')  # noqa: E731
sha = lambda n: hashlib.sha256(rb(n)).hexdigest()  # noqa: E731
st = lambda n: hashlib.sha256(open('stage/' + n, 'rb').read()).hexdigest()  # noqa: E731
T = datetime.datetime.fromisoformat
W = '/home/thsxw/cl131/cl1005_multiobj/womd'
D = W + '/cl1135/s05'
U = '未知'
bad, count = [], 0


def eq(k, want, got):
    global count
    count += 1
    if want != got:
        bad.append(k)
    print('%s | expected %s | observed %s | %s' % (k, str(want)[:700], str(got)[:700], 'OK' if want == got else 'DIFFERENT'))


log = rd('chain.log')
sec = lambda a, z: log.split(a, 1)[1].split(z, 1)[0]  # noqa: E731
judged = lambda s: [x for x in s.splitlines() if ' | ' in x and x.rsplit('| ', 1)[-1] in ('OK', 'DIFFERENT')]  # noqa: E731


def cases(k, s, n):
    g = judged(s)
    eq(k, (n, n, []), (len(g), sum(x.endswith('| OK') for x in g), [x.split(' | ')[0] for x in g if not x.endswith('| OK')]))


def rcs(s):
    return dict(re.findall(r'^([a-z][a-z0-9 ,]+) rc=(\d+)$', s, re.M))


eq('chain reached its end, without a stop', (1, 0), (len(re.findall(r' chain end$', log, re.M)), log.count('CHAIN STOP')))
eq('formal folders absent at the start and at the end', [''] * 2, re.findall(r'none may be there\): \[(.*)\]$', log, re.M))

# ---- P-1 to P-3 on the PC (records written by test_shared_log_s05.py)
for f, n in (('P123_CASES.txt', 'cases'), ('P123_REHEARSE.txt', 'rehearse'), ('P123_CLOSE.txt', 'close')):
    x = open('records/' + f, encoding='utf-8').read()
    eq('P-1 to P-3 %s: all as expected' % f, (1, 0), (len(re.findall(r'^TEST_SHARED_LOG %s \d+ checks PASS$' % n, x, re.M)), len(re.findall(r'\| DIFFERENT$', x, re.M))))
x = open('records/P123_CASES.txt', encoding='utf-8').read()
ok = lambda t, s: bool(re.search(r'^' + re.escape(s) + r'.*\| OK$', t, re.M))  # noqa: E731
eq('P-1 pass and must fail', (True, True, True), (ok(x, 'P-1 line once in the log, digest in the record'), ok(x, 'P-1 must fail: the folder of the record is absent'), ok(x, 'P-1 must fail: bytes of the log')))
eq('P-2 pass and must fail', (True, True), (ok(x, 'P-2 others before and after'), ok(x, 'P-2 must fail: own line twice')))
x = open('records/P123_CLOSE.txt', encoding='utf-8').read()
eq('P-3 pass and must fail', (True, True), (ok(x, 'P-3 end from the report of the rehearsal'), ok(x, 'P-3 must fail: report of the rehearsal for the formal start line')))

# ---- what held before: gates, release, refusals
cases('unit cases of the gate', sec('== unit cases of the gate', '== P-8 release'), 11)
s = sec('== P-8 release', '== refusals')
eq('release return codes', {'digest not filled in': '3', 'four arguments': '3', 'signature digest differs': '3', 'config digest differs': '3', 'registered digest differs': '3', 'release': '0', 'second release': '3', 'verify': '0', 'verify with another line': '3'}, rcs(s))
eq('the frozen release gate', (1, 1, 1), (s.count('RELEASE ACCEPTED, locators 5867'), s.count('RELEASE REFUSED: start line of the shared access log not bound'), s.count('CHECK_RELEASE PASS')))
rel = json.loads(rd('RELEASE.json'))
line = open('stage/REH_LINE_SHA.txt').read().strip()
eq('the line read back on the PC is the one in the release', line, rel['shared_log_start_line_sha256'])
s = sec('== refusals', '== not started')
eq('refusals', {'two arguments': '3', 'release digest differs': '3', 'environment script fails': '3', 'environment script absent': '3', 'common file differs': '3'}, rcs(s))
eq('refusals, reasons', ['three arguments are needed', 'release digest differs', 'environment script failed', 'environment script failed', 'common file absent or digest differs'],
   [re.match('three arguments are needed|release digest differs|environment script failed|common file absent or digest differs|.*', y).group(0) for y in re.findall(r'NOT STARTED: ([^\n]*)', s)])
eq('no run folder after the refusals', 3, len(re.findall(r"cannot access '%s/[a-z_]+/formal'" % re.escape(D), s)))

# ---- P-4
s = sec('== quick exit', '== P-6')
eq('P-4 a process that leaves before it makes a folder: not confirmed, status 3, openings unknown, evidence complete', (1, '4', True, True, True, 'COMPLETE'),
   (s.count('NOT CONFIRMED'), rcs(s)['quick exit'], 'rc=3 signal=none' in s, '"label_openings": "%s"' % U in s, 'EVIDENCE COMPLETE' in s, re.search(r'^marks in t_config: (.*?) ?$', s, re.M).group(1)))
s = sec('== P-4 exit report cases', '== not started cases')
cases('P-4 exit report cases', s, 31)
eq('P-4 pass: 1 for the complete run, 0 for the two runs stopped before the opening; must fail: no run folder and status 0', (True,) * 4,
   tuple(bool(re.search(r'^%s \| .*\| OK$' % k, s, re.M)) for k in ('complete', 'stopped_before_the_reservation', 'stopped_after_the_reservation', 'run_folder_absent_rc_0')))
s = sec('== stops before the opening', 'rehearsal, synthetic labels, real tmux')
eq('P-4 real stops before the opening: openings 0, status 3, evidence complete', (2, 2, 2), (len(re.findall(r'^stop .*rc=3 signal=none', s, re.M)), len(re.findall(r'"label_openings": 0,', s)), s.count('| EVIDENCE COMPLETE')))
cases('not started, the report', sec('== not started cases', '== numbers'), 8)

# ---- P-5
s = sec('== P-5 a terminal that blocks', 'gpu0 free_mib')
end = {v: re.search(r'^block %s EXIT rc=(\d+) signal=\S+ ended=(\S+)$' % v, s, re.M) for v in ('r3', 'r2')}
host = {v: dict((b, T(a)) for a, b in re.findall(r'^block %s host (\S+) (terminal opened|terminal closed|session ended)' % v, s, re.M)) for v in ('r3', 'r2')}
eq('P-5 2 MB of errors into a terminal nobody reads: the third version ends with 0 while the terminal is still blocked', ('0', True), (end['r3'].group(1), T(end['r3'].group(2)) < host['r3']['terminal closed']))
eq('P-5 the same case on the second version: not before the terminal is closed (the case can tell them apart)', True, T(end['r2'].group(2)) >= host['r2']['terminal closed'])
eq('P-5 nothing of the output is lost', ('2048000', '1024000'), re.search(r'^block r3 stderr bytes (\d+) stdout bytes (\d+)$', s, re.M).groups())
s = sec('rehearsal, synthetic labels, real tmux', 'gpu0 free_mib')
m = re.search(r'^label process after the keys:\s+(\d+) (\S+)\s+(\S+)\s+(\d+)$', s, re.M)
eq('P-5 ctrl-Z, ctrl-C, ctrl-\\ and ctrl-S in the real session: the process runs on, has no terminal and its own session', (rd('ev/PID').strip(), False, '?', rd('ev/PID').strip()), (m.group(1), 'T' in m.group(2), m.group(3), m.group(4)))
s = sec('== P-5 rehearsal, synthetic labels, the terminal blocks', '== evidence cases')
h = dict((b, T(a)) for a, b in re.findall(r'^(\S+) (terminal opened|terminal no longer read|terminal closed|session ended)', rd('t_term/formal_host.log'), re.M))
e = re.search(r'^rc=(\d+) signal=(\S+) ended=(\S+)$', rd('t_term/EXIT'), re.M)
eq('P-5 the whole stand-in run with the terminal blocked and then lost: status 0, ended after the loss, openings 1, evidence complete', ('0', 'none', True, True, True, 'COMPLETE'),
   (e.group(1), e.group(2), T(e.group(3)) > h['terminal closed'], '"label_openings": 1' in s, '| EVIDENCE COMPLETE' in s, re.search(r'^marks in t_term: (.*?) ?$', s, re.M).group(1)))

# ---- P-6
s = sec('== P-6 the way inside', '== P-7 the evidence program')
cases('P-6 cases', s, 19)
eq('P-6 no evidence folder and no run folder after the two refusals', 2, len(re.findall(r'^after the two refusals: .*(?:cannot access)', s, re.M)))
eq('P-6 must fail: the variable points to an old folder; pass: the new folder of the call', (2, 1), (len(re.findall(r'^variable_points_to_an_old_folder.*\| OK$', s, re.M)), len(re.findall(r'^new_folder_with_its_token.*\| OK$', s, re.M))))

# ---- P-7
s = sec('== P-7 the evidence program', '== P-5 a terminal')
eq('P-7 must fail: evidence program fails on the way: the other mark, no mark of completion, before and after the later reading', (['EVIDENCE_INCOMPLETE'], ['EVIDENCE_INCOMPLETE'], True, 'EVIDENCE NOT COMPLETE'),
   (re.findall(r'^marks in t_evfail: (.*?) ?$', s, re.M), re.findall(r'^marks of the first evidence now: (.*?) ?$', s, re.M), bool(re.search(r' failed: post:1 check:5$', s, re.M)), re.search(r'^EVIDENCE .*$', s, re.M).group(0)))
eq('P-7 the later reading: a new folder, the first evidence unchanged', ('0', 1, True), (rcs(s)['later reading'], len(re.findall(r'^first evidence after the later reading .*\| OK$', s, re.M)), bool(re.search(r'^FILES.txt POST_EXIT.json SERVER_LOG_LINES.txt SUPPLEMENT_COMPLETE ?$', s, re.M))))
cases('P-7 evidence cases', sec('== evidence cases', '== P-4 exit report cases'), 6)

# ---- the rehearsal itself
s = sec('rehearsal, synthetic labels, real tmux', 'gpu0 free_mib')
eq('started and read back', 1, len(re.findall(r'^STARTED\nstart rc=0$', s, re.M)))
eq('second start, later reading while it runs, "not started" while and after', ('3', '3', '5', '5'), (rcs(s)['second start'], rcs(s)['later reading while it runs'], rcs(s)['not started, while it runs'], rcs(s)['not started, after the run']))
pid = rd('ev/PID').strip()
p = re.search(r'^pid=(\d+) ppid=(\d+) comm=(\S+) exe=\S+ cmd=(.*)$', rd('ev/PROCESS.txt'), re.M)
eq('pid, program', (pid, 'python'), (p.group(1), p.group(3)))
eq('command line of the running process', 'python -B wmo_label.py --mode standin --config %s/config_reh.json --config-sha %s --root %s/reh/formal/root --release %s/reh/formal_release/RELEASE.json --release-sha %s --shared-line %s' % (D, st('config_reh.json'), D, D, sha('RELEASE.json'), line), p.group(4))
r = json.loads(rd('ev/RUN.json'))
eq('RUN.json', ('standin', D + '/reh/formal', st('config_reh.json'), sha('RELEASE.json'), line, st('call_rehearsal.sh'), st('wmo_start_common.sh'), st('wmo_evidence.py')),
   tuple(r[k] for k in ('mode', 'run_dir', 'config_sha256', 'release_sha256', 'shared_log_start_line_sha256', 'caller_sha256', 'common_sha256', 'evidence_program_sha256')))
srv = [json.loads(y) for y in rd('ACCESS_LOG_WOMD_MULTI.jsonl').splitlines()]
eq('pid equals the one the label process wrote itself', pid, str(srv[0]['pid']))
e, done = json.loads(rd('ev/POST_EXIT.json')), json.loads(rd('run/DONE.json'))
acc = sorted(y for y in os.listdir(os.path.join(G, 'run')) if y.startswith('ACCESS_'))
eq('exit report: status in three places, four items, digests', ('0', 0, 0, acc, sha('run/' + acc[0]), True, True, ['reserved_before_open', 'closed'], sha('ACCESS_LOG_WOMD_MULTI.jsonl'), sha('run/DONE.json'), done['results']['RESULTS_MAIN.json'], done['results']['RESULTS_DESCRIPTIVE.json'], 1, []),
   (re.search(r'^rc=(\d+) ', rd('ev/EXIT')).group(1), e['4_exit']['returncode'], done['exit_code'], e['1_access_record']['names'], e['1_access_record']['sha256'], e['2_event_log']['scan_started'], e['2_event_log']['scan_finished'], e['3_server_log']['events'], e['3_server_log']['sha256'],
    e['final_record']['sha256'], e['results_main_sha256'], e['results_descriptive_sha256'], e['label_openings'], e['disagreements']))
eq('check of the evidence', 'EVIDENCE COMPLETE', rd('ev/EVIDENCE_CHECK.txt').splitlines()[-1])
eq('no file of the run readable by others', [], [y for y in rd('ev/FILES.txt').splitlines() if y.startswith('f') and y.split()[1] != '600'])
s = sec('== numbers', 'names that begin with formal')
cases('numbers of both rehearsals equal those of the second version', s, 6)
v4 = dict(reversed(y.split()) for y in rd('V4_SHA256.txt').splitlines())
eq('frozen package and config unchanged', ('c870ea671892d7ed1a2df2c4b809cb251d54ce3715c436e1d327d080ef3cec73', '071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77'), (v4['deploy.tar'], v4['../cfg_v4/config_real.json']))
code = json.load(open('../../results/v4/cfg_v4/config_real.json', encoding='utf-8'))['code']
eq('frozen code files', code, {k: v4.get(k) for k in code})
eq('nothing of this round still runs', '', rd('STILL_RUNNING.txt').strip())
print('CHECK_S05', count, 'items,', len(bad), 'different', 'FAIL: %s' % bad if bad else 'PASS')
sys.exit(1 if bad else 0)
