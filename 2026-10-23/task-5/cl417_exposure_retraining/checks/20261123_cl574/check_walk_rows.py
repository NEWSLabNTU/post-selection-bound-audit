"""CL574 section 0 item 4: re-derive, from the cited lines themselves, each point against a WALK or EVIDENCE row that enters the delivery.
The points came from workflow wf_2bc8e7e1-dde (agents); none is used on their word.  Each check names file:line and the text that must
stand there; the claim it supports is printed beside it.  CONFIRMED = every cited line holds its text; NOT CONFIRMED = report it as such.
The expected texts are the agents' quotations of these lines, written here before this script ran; I did not open the lines for it.

usage: python -I -B check_walk_rows.py"""
import hashlib, sys

C = 'D:/Codex/2026-10-23/task-5/cl417_exposure_retraining/'
T5 = 'D:/Codex/2026-10-23/task-5/'
F = {'job': (C + 'checks/20261123_cl574/records/decoded_01/job_formal_local.py', 'a85d4d20af7cbe8af762a93c7770564a80494d8bd482c35ac987870bb3f8e533'),
     'watch': (C + 'package_my/watch_241_v4.py', 'ce7cacdd8eadd7ac42b0068a1307ba52259c49751dac111862dff81515b87fb4'),
     'install': (C + 'package_my/install_watch4_241.sh', 'cd256a0e750cc78e1fb0b34f6170e140481c28a9532ab236d8d9261aa953ad0d'),
     'start': (C + 'package_my/start_241_my_cl526.sh', 'fd95500e61211271b5fca61d307656300a1d72bf92863b0ef5ab682b3e6b4119'),
     'collect': (C + 'checks/20261123_cl534/part5/poststart/frozen/collect_poststart_my.sh', '968599a0489a7dc23259a2b462903b0e56e40a3cab6ddac8287f89ee98b5fead'),
     'test_pinned': (T5 + 'cl574_cl417_my_prelaunch/test_pinned.py', '37612f8888cd03dd4d123fbfe07329eacde694d6257b50219381ff54cb2dae73'),
     'pinned': (T5 + 'cl574_cl417_my_prelaunch/ssh_log_pinned_cl574.py', '6d906d7de759c012e25fe1f87e8008f6e7ce6d8e9dd4b1d4cf87905bfcf7b3cb'),
     'note': (C + 'CORRECTION_NOTE_CL417_SUPP09_S3.md', '3879f9d25742ad2795c6a36a3978883455fc0c2ac9f7d62126f3970f32e52170'),
     'train': (C + 'checks/20261123_cl574/records/decoded_01/train_entry.py', 'a93c60108867f9b2309cca907f1f9205826f9a92f055a42a175f978b16f71592')}
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
L = {}
for k, (p, h) in F.items():
    with open(p, 'rb') as f:
        b = f.read()
    if hashlib.sha256(b).hexdigest() != h:
        sys.exit('STOP: %s is not %s' % (p, h))
    L[k] = b.decode('utf-8').split('\n')

POINTS = [
    ('P1', 'WALK row 10 and section 5 (6b STOP): a SHA mismatch at start:154 stops before start:155 makes my_r2/prestart, so that STOP leaves no prestart '
           '(the arm still cannot start again: ctl/watch4 exists, install:15)',
     [('start', 154, 'STOP: a pre-start program or input differs'), ('start', 155, 'mkdir "$PRE"'), ('install', 15, '[ ! -e "$W" ] || stop')]),
    ('P2', 'WALK row 13: only free_short_wait waits; mps, owner_unknown and the other stop states end the job stopped_card at once',
     [('job', 47, "WAIT_STATES = ('free_short_wait',)"), ('job', 299, "for state in ('query_unknown', 'card_mismatch', 'mps', 'compute_mode', 'own_process', 'owner_unknown')"),
      ('job', 316, 'WAIT_STATES'), ('job', 317, "'stopped_card'")]),
    ('P3', "WALK row 5a: after the run, card_mismatch and this run's own leftovers (own_process) also give stopped_card",
     [('job', 945, 'after = card_check(run, run_pid=pid)'), ('job', 965, "after['stops']"), ('job', 966, "'stopped_card'")]),
    ('P4', 'WALK row 5: watch:328 (the start log) is before the try at 329, and only Exception is caught (344)',
     [('watch', 328, "log(event='watch_start'"), ('watch', 329, 'try:'), ('watch', 344, 'except Exception')]),
    ('P5', 'WALK rows 6 and 8: nvidia-smi runs with a 60 s limit and the card wait runs after the gate\'s try, so a time-out or a bad row ends the '
           'watcher with no hold',
     [('watch', 60, 'timeout=60'), ('watch', 349, 'do_arm(')]),
    ('P6', "WALK row 7: the b2 start check is v3's script copied unchanged; only the arm script gets 6b and the three-line record",
     [('install', 26, 'cp "$V3/scripts/00000000_04_00.0/cl417-my-smokeb2-s20261007-v1/start_241.sh"'), ('install', 448, '"$SNAP" "$CPU_REC" "$RB_REC"')]),
    ('P7', 'WALK row 1 and ruling section 4: test_pinned.py replaces subprocess.run inside the process; no ssh program runs, so the ssh argv, the '
           'time-out branch and the folder collision are not exercised',
     [('test_pinned', 8, 'W.subprocess.run = fake_run'), ('pinned', 50, 'p = subprocess.run(cmd, input=data, stdin=None, capture_output=True, timeout=a.timeout)')]),
    ('P8', 'WALK row 12: launched is saved after 120 s without a look at whether the job lives',
     [('watch', 311, 'time.sleep(120)'), ('watch', 316, "phase='launched'")]),
    ('P9', 'EVIDENCE row 12: the start script sleeps 10 s after starting the job, so launched comes at least about 130 s after the job starts',
     [('start', 7704, 'nohup setsid env -u ATEN_CPU_CAPABILITY -u MKL_CBWR'), ('start', 7705, 'sleep 10')]),
    ('P10', 'EVIDENCE row 2: the inherited values are recorded only (start:158); start:161 judges the probe output, which runs under env -u, so an '
            'inherited setting is no STOP',
     [('start', 158, 'inherited_ATEN_CPU_CAPABILITY=$(state_of ATEN_CPU_CAPABILITY)'), ('start', 161, 'ATEN_CPU_CAPABILITY=unset MKL_CBWR=unset cpu_capability=AVX2 torch=2.11.0+cu128 ')]),
    ('P11', 'EVIDENCE row 11 (my own collector): its 16 .pyc include two cpython-39 files, which the python3.10 entry does not load',
     [('collect', 224, 'autobot_dataset.cpython-39.pyc'), ('collect', 224, 'base_dataset.cpython-39.pyc')]),
    ('P12', 'EVIDENCE row 9: compute_apps and mps in line 1 of start_gpu.txt are counted over all cards, not card 1',
     [('start', 22, 'nvidia-smi --query-compute-apps=pid --format=csv,noheader < /dev/null | grep -c .'), ('start', 23, "grep -cE ' M |nvidia-cuda-mps-server'")]),
    ('P13', 'EVIDENCE row 10: part of the input check is printed (bad_links, manifest) and saved by the watcher in start_<run>.out',
     [('start', 78, 'echo "bad_links=$nbad"'), ('start', 129, 'echo "manifest=$fm"'), ('watch', 107, "'start_%s.out'")]),
    ('P14', 'EVIDENCE row 1: the formal flow is set at train_entry.py:931, not :930',
     [('train', 931, "flow = args.test_submode if args.mode == 'test' else args.mode"), ('train', 845, "if flow == 'segment':")]),
    ('P15', 'WALK section 4: M_X v2 was sent 11-21 22:03:52, about 39 h before 13:07 on 11-23, not two days',
     [('note', 146, '11-21 22:03:52')]),
]
nconf = 0
for pid, claim, cites in POINTS:
    rows, ok = [], True
    for k, n, text in cites:
        line = L[k][n - 1] if n <= len(L[k]) else '<no such line>'
        hit = text in line
        ok = ok and hit
        rows.append('    %s %s:%d expects %r | line: %s' % ('ok ' if hit else 'NOT', k, n, text, line.strip()[:220]))
    nconf += ok
    print('%s %s | %s' % (pid, 'CONFIRMED' if ok else 'NOT CONFIRMED', claim))
    print('\n'.join(rows))
print('POINTS %d confirmed=%d' % (len(POINTS), nconf))
