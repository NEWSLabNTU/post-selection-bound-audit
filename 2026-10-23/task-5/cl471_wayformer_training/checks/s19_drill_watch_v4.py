"""CL565 section 1 C + CL570 X1: drill v4 of watcher v5.4, alarm v3.1, process check v3 (unchanged) and probe v5.3, on this PC, on
synthetic rounds and with a replaced ssh.  Nothing is sent to 142.  Expectations are fixed here before the first run.
Every item of checks/s18_drill_watch_v3.py is kept with its expectation, except the lines listed in checks/s19_watch_v5_4.reason.txt
(section W4) and in CHANGED_V3 below; the item "V3 items kept verbatim" checks every other line against the v3 file (sha256 pinned).
 A  replay: v3's cases (B7 now reports row numbers), then for every new or changed v3.1 event a case that must fire and one that must not.
 B  the process: v3's items, then: a repeated seq after the acknowledged row (ALARM_V3-2), stale_log's row number, old_probe with a row
    appended after ARMED (fires) and with a v5.3 row appended (does not).
 C  watcher v5.4: v3's items with --probe-sha256, then (CL570 X1): wrong digest at start (exit 3, nothing sent), probe replaced while
    running (exit 4, next round not sent), digest in pid file and rows, absolute LOG, malformed option.
 D  process check v3: v3's items, then main() on the pid file watcher v5.4 really wrote (ALARM_V3-12).
 E  constants against records/s18_deadlines_1.txt (v3's item) and records/s19_deadlines_2.txt.
 F  probe v5.3 against probe v5.2 (v5.1 lies inside v5.2, drill 3); ecc_both with stand-ins and one real hanging child; last_epoch; flags.
Not covered: the real ssh to 142 and the probe's main() (pgrep, /proc, os.statvfs, nvidia-smi exist only there); the combined ECC query on
real hardware; real watcher and alarm processes over days; pid reuse under tasklist.
usage (from the task directory): python -B checks/s19_drill_watch_v4.py s19_watch_drill_4"""
import contextlib
import copy
import hashlib
import importlib.util
import io
import json
import os
import pathlib
import re
import subprocess
import sys
import threading
import time
import types

H = pathlib.Path(__file__).resolve().parent.parent
OUT = H / 'records' / sys.argv[1]
OUT.mkdir()


def module(name, rel):
    spec = importlib.util.spec_from_file_location(name, H / rel)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


A = module('alarm', 'checks/s19_watch_alarm_v3_1.py')
V = module('watcher', 'remote/watch_v5_4.py')
LINE = 82000000000
P = ['train-s02-batch-%04d-wayformer-full' % i for i in range(1, 21)]
R1, R2, R3 = 'formal-s20261006-v1', 'formal-s20261007-v1', 'formal-s20261008-v1'
BASE = dict(daemon=[10], other_daemons=[], repack=1, repack_processes=1, trainers=0, trainer_processes=0, log_present=True, loop_errors=0,
            loop_error_last=None, last='', exit_line=False, alert_lines=0, state_readable=True, prepared=False, blocked=None, runs={},
            interrupted=[], alerts=[], first1000=[], status_lines=0, nonfinite=0, ok=P[:15], failed=[], running=[], hold=True, verified=P[:15],
            sums=False, home_avail=100000000000, tmp3_avail=3900000000000, root_avail=55000000000,
            identity={'task_dir': '2080:1:0:40755', 'new_root': '2080:2:0:40700'})
ERR = 'error'


def d(**kw):
    x = copy.deepcopy(BASE)
    x.update(kw)
    return x


def rows(seq):
    now = time.time()
    return [dict(seq=i + 1, epoch=now, **({'error': 'x'} if x == ERR else {'data': x})) for i, x in enumerate(seq)]


bad, done, shown = [], [0], set()


def case(name, seq, *expect):
    done[0] += 1
    got = [set(e) for _, e in A.replay(rows(seq))]
    want = [set(e.split(',')) if e else set() for e in expect]
    shown.update(*got)
    ok = got == want
    print('%s %-48s | observed %s' % ('OK  ' if ok else 'DIFF', name, [sorted(x) for x in got]))
    if not ok:
        bad.append(name)


low = dict(home_avail=LINE - 1)
finished = dict(daemon=[], exit_line=True, runs={R1: 'finished', R2: 'finished', R3: 'finished'})
started = dict(prepared=True, sums=True, hold=False, repack=0, runs={R1: 'running', R2: 'running'})

case('nothing', [d(), d()], '', '')
case('daemon gone', [d(), d(daemon=[]), d(daemon=[])], '', 'daemon_gone', '')
case('daemon gone twice', [d(), d(daemon=[]), d(), d(daemon=[])], '', 'daemon_gone', '', 'daemon_gone')
case('three finished is not daemon gone', [d(**dict(started, runs=finished['runs'])), d(**dict(started, **finished))],
     'sums_written,frozen,run_started', 'all_three_finished')
case('exit line with two seeds is daemon gone', [d(), d(daemon=[], exit_line=True, runs={R1: 'finished', R2: 'finished'})], '', 'daemon_gone,run_started')
case('three finished after a second version', [d(daemon=[], exit_line=True, runs={R1: 'interrupted_unused', 'formal-s20261006-v2': 'finished', R2: 'finished', R3: 'finished'})],
     'all_three_finished,run_started,second_run_version')
case('a second daemon', [d(), d(daemon=[10, 11])], '', 'other_or_second_daemon')
case('another daemon', [d(), d(other_daemons=[12])], '', 'other_or_second_daemon')
case('state unreadable', [d(), d(state_readable=False)], '', 'state_unreadable')
case('blocked', [d(), d(blocked='first'), d(blocked='first')], '', 'blocked', '')
case('/home zero', [d(**low), d(home_avail=0), d(home_avail=0)], '', 'home_zero', '')
case('/home zero at arming', [d(home_avail=0)], 'home_zero')
case('/home recovered at the line', [d(**low), d(home_avail=LINE)], '', 'home_recovered')
case('/home high at arming is no recovery', [d(home_avail=LINE)], '')
case('/home recovered twice', [d(**low), d(), d(**low), d()], '', 'home_recovered', '', 'home_recovered')
case('19 while low', [d(**low), d(ok=P[:19], **low)], '', 'ok19_while_home_low')
case('19 while high', [d(), d(ok=P[:19])], '', '')
case('18 while low', [d(**low), d(ok=P[:18], **low)], '', '')
edge = A.TMP3_BASE + 5 * A.TMP3_PER_BATCH
case('/tmp3 one under its line', [d(), d(tmp3_avail=edge - 1)], '', 'tmp3_low')
case('/tmp3 at its line', [d(), d(tmp3_avail=edge)], '', '')
case('repack failed', [d(), d(failed=[P[3] + '.FAILED'])], '', 'repack_failed')
case('repack daemon gone', [d(), d(repack=0)], '', 'repack_daemon_not_one')
case('two repack daemons', [d(), d(repack=2)], '', 'repack_daemon_not_one')
case('repack jobs are not second daemons (CL536 2.4)', [d(), d(repack=1, repack_processes=7, running=[P[15] + '.running'])], '', '')
case('repack daemon ends after the sums', [d(sums=True, hold=False), d(sums=True, hold=False, repack=0)], 'sums_written', '')
case('duplicate batch repacked', [d(), d(ok=P[:15] + ['train-s02-batch-0007-wayformer-full-a2'])], '', 'duplicate_batch')
case('duplicate batch transferred', [d(), d(verified=P[:15] + ['train-s02-batch-0007-wayformer-full-a2'])], '', 'duplicate_batch')
case('twenty repacked', [d(), d(ok=P, verified=P)], '', 'twenty_batches_repacked')
case('twenty with a duplicate are not twenty', [d(), d(ok=P[:19] + ['train-s02-batch-0007-wayformer-full-a2'])], '', 'duplicate_batch')
case('both first seeds 1000 steps', [d(), d(first1000=[R1]), d(first1000=[R1, R2])], '', '', 'both_first_seeds_1000_steps')
case('third seed does not count as first', [d(), d(first1000=[R1, R3])], '', '')
case('alert file', [d(), d(alerts=['ALERT_20261006.txt'])], '', 'alert')
case('alert only in the log', [d(), d(alert_lines=1)], '', 'alert')
case('a second alert wakes again', [d(), d(alerts=['a']), d(alerts=['a', 'b'])], '', 'alert', 'alert')
case('interruption', [d(), d(interrupted=[R1])], '', 'interruption')
case('every interruption', [d(), d(interrupted=[R1]), d(interrupted=[R1, R2])], '', 'interruption', 'interruption')
case('first launch', [d(), d(runs={R1: 'running', R2: 'running'})], '', 'run_started')
case('restart is a second version', [d(runs={R1: 'running'}), d(runs={R1: 'interrupted_unused', 'formal-s20261006-v2': 'running'})], 'run_started', 'run_started,second_run_version')
case('a run seen only in the log', [d(), d(runs={R1: 'in_log_only'})], '', 'run_started')
case('status line', [d(), d(status_lines=1), d(status_lines=1)], '', 'status_line', '')
case('loss not finite', [d(status_lines=1), d(status_lines=2, nonfinite=1)], 'status_line', 'status_line,loss_not_finite')
case('sums written', [d(hold=True), d(hold=False, sums=True)], '', 'sums_written')
case('frozen', [d(), d(prepared=True)], '', 'frozen')
case('hold lost', [d(), d(hold=False), d(hold=False)], '', 'hold_absent', '')
case('hold absent at arming', [d(hold=False)], 'hold_absent')
case('identity changed', [d(), d(identity=dict(BASE['identity'], task_dir='2080:9:0:40755'))], '', 'tmp3_identity_changed')
case('log shrank', [d(loop_errors=2), d(loop_errors=1)], 'loop_error', 'daemon_log_shrank')
case('log vanished', [d(), d(log_present=False)], '', 'daemon_log_shrank')
case('gap 1: an error that is no longer the last line', [d(), d(loop_errors=1, last='x conditions A(lzf sums)=False')], '', 'loop_error')
case('errors going on wake once', [d(), d(loop_errors=1), d(loop_errors=4), d(loop_errors=4), d(loop_errors=5)], '', 'loop_error', '', '', 'loop_error')
case('gap 2: one failed reading', [d(), ERR, d()], '', '', '')
case('gap 2: two failed readings', [d(), ERR, ERR, ERR, d(), ERR, ERR], '', '', 'unreadable_twice', '', '', '', 'unreadable_twice')
case('a change across a failed reading', [d(**low), ERR, d()], '', '', 'home_recovered')
case('gap 4: hold and repack together', [d(), d(hold=False, repack=0)], '', 'hold_absent,repack_daemon_not_one')

# ---- v3 (sealed B1-B11): a probe v5.2 reading carries server_epoch and six more fields; the deadlines are A's constants
ECC_REC = (H / 'records/s18_ecc_query_142_1.txt').read_text(encoding='utf-8').splitlines()
GPUS = [x for x in ECC_REC if x.startswith(('GPU ', '  MIG '))]
T0 = 1795400000.0
NEW = dict(gpu_list=GPUS, ecc_gpu0={'uncorrected': 0, 'corrected': 0, 'mode': 'Enabled'}, timing={}, finished=[])
S, F, L, FS, ST, SS = A.D_SUMS, A.D_FREEZE, A.D_LAUNCH, A.D_FIRST_STEP, A.D_STALL, A.D_STATE
R2V = 'formal-s20261006-v2'
# ---- v3.1 (CL565 W1, W3): a probe v5.3 reading carries four more fields; D_RESTART and D_THIRD are A's constants
NEW.update(ecc_gpu1={'uncorrected': 0, 'corrected': 0, 'mode': 'Enabled'}, restart_pending=[], third_started=False, alerted=[])
RS, DT = A.D_RESTART, A.D_THIRD


def e(t=0, **kw):
    """A probe v5.2 reading t seconds after T0 on 142's clock; the daemon saved its state and logged 60 s before."""
    x = d(**copy.deepcopy(NEW))
    x.update(server_epoch=T0 + t, state_mtime=T0 + t - 60, log_last_epoch=T0 + t - 60)
    x.update(kw)
    return x


def tm(off):
    """A timing file as probe v5.2 reports it, last written at T0 + off."""
    return {'dirs': 1, 'mtime': T0 + off, 'bytes': 1000}


gone = dict(hold=False)
summed = dict(hold=False, sums=True, repack=0)
frozen = dict(summed, prepared=True)
two = dict(frozen, runs={R1: 'running', R2: 'running'}, trainers=2)
START = 'sums_written,frozen,run_started'


def train(t, **kw):
    """Both first seeds training at T0 + t, each timing file written 5 s before the reading."""
    x = dict(two, timing={R1: tm(t - 5), R2: tm(t - 5)})
    x.update(kw)
    return e(t, **x)


case('v3 B1 sums overdue', [e(0), e(10, **gone), e(10 + S + 1, **gone)], '', 'hold_absent', 'sums_overdue')
case('v3 B1 sums not overdue at the deadline', [e(0), e(10, **gone), e(10 + S, **gone)], '', 'hold_absent', '')
case('v3 B1 sums overdue wakes once', [e(0), e(10, **gone), e(10 + S + 1, **gone), e(10 + S + 700, **gone)], '', 'hold_absent', 'sums_overdue', '')
case('v3 B1 sums in time', [e(0, **gone), e(S + 1, hold=False, sums=True)], 'hold_absent', 'sums_written')
case('v3 B1 start kept across a failed reading', [e(0, **gone), ERR, e(S + 1, **gone)], 'hold_absent', '', 'sums_overdue')
case('v3 B1 freeze overdue', [e(0, **summed), e(F + 1, **summed)], 'sums_written', 'freeze_overdue')
case('v3 B1 freeze not overdue at the deadline', [e(0, **summed), e(F, **summed)], 'sums_written', '')
case('v3 B1 frozen in time', [e(0, **summed), e(F + 1, **frozen)], 'sums_written', 'frozen')
case('v3 B1 launch overdue', [e(0, **frozen), e(L + 1, **frozen)], 'sums_written,frozen', 'launch_overdue')
case('v3 B1 launch not overdue at the deadline', [e(0, **frozen), e(L, **frozen)], 'sums_written,frozen', '')
case('v3 B1 launched in time', [e(0, **frozen), e(L + 1, **two)], 'sums_written,frozen', 'run_started')
case('v3 B1 first step overdue', [e(0, **two), e(FS + 1, **two)], START, 'first_step_overdue')
case('v3 B1 first step not before its deadline', [e(0, **two), e(FS - 600, **two), e(FS, **two)], START, '', '')
case('v3 B1 first step in time', [e(0, **two), e(FS + 1, timing={R1: tm(FS - 4), R2: tm(FS - 4)}, **two)], START, '')
case('v3 B1 first step: one run late wakes once', [e(0, **two), e(FS + 1, timing={R1: tm(FS - 4)}, **two), e(FS + 600, timing={R1: tm(FS + 595)}, **two)],
     START, 'first_step_overdue', '')
case('v3 B1 first step: a restarted run has its own deadline',
     [e(0, runs={R1: 'running', R2: 'running'}, trainers=2, timing={R1: tm(-5), R2: tm(-5)}, **frozen),
      e(600, runs={R1: 'interrupted_unused', R2V: 'running', R2: 'running'}, trainers=2, timing={R1: tm(-5), R2: tm(595)}, interrupted=[R1], **frozen),
      e(600 + FS + 1, runs={R1: 'interrupted_unused', R2V: 'running', R2: 'running'}, trainers=2, timing={R1: tm(-5), R2: tm(600 + FS - 4)},
        interrupted=[R1], **frozen)],
     START, 'interruption,run_started,second_run_version', 'first_step_overdue')
case('v3 B2 training stalled', [train(0), train(600, timing={R1: tm(600 - ST - 1), R2: tm(595)})], START, 'training_stalled')
case('v3 B2 not stalled at the limit', [train(0), train(600, timing={R1: tm(600 - ST), R2: tm(595)})], START, '')
case('v3 B2 stalled wakes once while it lasts', [train(0), train(600, timing={R1: tm(600 - ST - 1), R2: tm(595)}),
                                                  train(1200, timing={R1: tm(600 - ST - 1), R2: tm(1195)})], START, 'training_stalled', '')
case('v3 B2 a second run stalling wakes again', [train(0), train(600, timing={R1: tm(600 - ST - 1), R2: tm(595)}),
                                                  train(1200, timing={R1: tm(600 - ST - 1), R2: tm(1200 - ST - 1)})], START, 'training_stalled', 'training_stalled')
case('v3 B2 a run that is not running is not stalled', [train(0), e(600, runs={R1: 'interrupted_unused', R2: 'running'}, trainers=1, interrupted=[R1],
                                                                     timing={R1: tm(600 - ST - 100), R2: tm(595)}, **frozen)], START, 'interruption')
case('v3 B3 one mismatching reading does not wake', [train(0), train(600, trainers=1), train(1200)], START, '', '')
case('v3 B3 two mismatching readings in a row wake', [train(0), train(600, trainers=1), train(1200, trainers=1)], START, '', 'trainers_mismatch')
case('v3 B3 a failed reading between neither counts nor resets', [train(0), train(600, trainers=1), ERR, train(1800, trainers=1)],
     START, '', '', 'trainers_mismatch')
case('v3 B3 wakes once while it lasts, again after clearing', [train(0), train(600, trainers=3), train(1200, trainers=3), train(1800, trainers=3),
                                                               train(2400), train(3000, trainers=1), train(3600, trainers=1)],
     START, '', 'trainers_mismatch', '', '', '', 'trainers_mismatch')
case('v3 B4 seed finished', [train(0), train(600, runs={R1: 'finished', R2: 'running'}, finished=[R1], trainers=1)], START, 'seed_finished')
case('v3 B4 a finished seed wakes once', [train(0), train(600, runs={R1: 'finished', R2: 'running'}, finished=[R1], trainers=1),
                                          train(1200, runs={R1: 'finished', R2: 'running'}, finished=[R1], trainers=1)], START, 'seed_finished', '')
case('v3 B4/B5 the path to the third seed',
     [train(0), train(600, runs={R1: 'finished', R2: 'running'}, finished=[R1], trainers=1, first1000=[R1, R2]),
      train(1200, runs={R1: 'finished', R2: 'running', R3: 'running'}, finished=[R1], trainers=2, first1000=[R1, R2], timing={R2: tm(1195), R3: tm(1195)}),
      train(1800, runs={R1: 'finished', R2: 'running', R3: 'running'}, finished=[R1], trainers=2, first1000=[R1, R2, R3], timing={R2: tm(1795), R3: tm(1795)})],
     START, 'seed_finished,both_first_seeds_1000_steps', 'run_started', 'third_seed_1000_steps')
case('v3 B5 third seed past 1,000 steps', [train(0), train(600, first1000=[R1, R3])], START, 'third_seed_1000_steps')
case('v3 B5 a second version of the third seed counts', [train(0), train(600, first1000=['formal-s20261008-v2'])], START, 'third_seed_1000_steps')
case('v3 B5 the first seeds are not the third', [train(0), train(600, first1000=[R1, R2])], START, 'both_first_seeds_1000_steps')
case('v3 B5 wakes once', [train(0), train(600, first1000=[R3]), train(1200, first1000=[R3])], START, 'third_seed_1000_steps', '')
case('v3 B6 daemon pid changed', [e(0), e(600, daemon=[11])], '', 'daemon_pid_changed')
case('v3 B6 across a failed reading', [e(0), ERR, e(1200, daemon=[11])], '', '', 'daemon_pid_changed')
case('v3 B6 a second daemon is a change too', [e(0), e(600, daemon=[10, 11])], '', 'other_or_second_daemon,daemon_pid_changed')
case('v3 B6 gone, then back: one side empty, not judged', [e(0), e(600, daemon=[]), e(1200, daemon=[11])], '', 'daemon_gone', '')
case('v3 B6 the same pid', [e(0), e(600), e(1200)], '', '', '')
case('v3 B9 unreadable again after 2 + 6 failures', [d()] + [ERR] * 14, *([''] * 2 + ['unreadable_twice'] + [''] * 5 + ['unreadable_again'] + [''] * 5 + ['unreadable_again']))
case('v3 B9 not before 2 + 6', [d()] + [ERR] * 7, *([''] * 2 + ['unreadable_twice'] + [''] * 5))
case('v3 B9 a good reading starts the count again', [d()] + [ERR] * 5 + [d()] + [ERR] * 8,
     *([''] * 2 + ['unreadable_twice'] + [''] * 3 + [''] + [''] + ['unreadable_twice'] + [''] * 5 + ['unreadable_again']))
case('v3 B10 state stale while waiting', [e(0), e(600, state_mtime=T0 + 600 - SS - 1)], '', 'state_stale')
case('v3 B10 not stale at the limit', [e(0), e(600, state_mtime=T0 + 600 - SS)], '', '')
case('v3 B10 stale wakes once while it lasts', [e(0), e(600, state_mtime=T0 - SS), e(1200, state_mtime=T0 - SS)], '', 'state_stale', '')
case('v3 B10 not in the launch window', [e(0, **frozen), e(600, state_mtime=T0 + 600 - SS - 100, **frozen)], 'sums_written,frozen', '')
case('v3 B10 not in the freeze window (added)', [e(0, **summed), e(600, state_mtime=T0 + 600 - SS - 100, **summed)], 'sums_written', '')
case('v3 B10 judged again once training runs', [train(0), train(600, state_mtime=T0 + 600 - SS - 1)], START, 'state_stale')
case('v3 B10 not without a daemon', [e(0), e(600, daemon=[], state_mtime=T0 - SS)], '', 'daemon_gone')


def ecc(u, c=0):
    return {'uncorrected': u, 'corrected': c, 'mode': 'Enabled'}


case('v3 B11 uncorrected ECC grew', [e(0), e(600, ecc_gpu0=ecc(1))], '', 'ecc_uncorrected_grew')
case('v3 B11 corrected only does not wake', [e(0), e(600, ecc_gpu0=ecc(0, 5))], '', '')
case('v3 B11 a failed query is skipped, growth still seen', [e(0), e(600, ecc_gpu0='query failed: x'), e(1200, ecc_gpu0=ecc(2))], '', '', 'ecc_uncorrected_grew')
case('v3 B11 the same count does not wake again', [e(0), e(600, ecc_gpu0=ecc(1)), e(1200, ecc_gpu0=ecc(1))], '', 'ecc_uncorrected_grew', '')
case('v3 B11 GPU list changed (a card dropped)', [e(0), e(600, gpu_list=GPUS[:2])], '', 'gpu_list_changed')
case('v3 B11 MIG line changed', [e(0), e(600, gpu_list=[GPUS[0], GPUS[1].replace('7g.40gb', '3g.20gb'), GPUS[2]])], '', 'gpu_list_changed')
case('v3 B11 the same list', [e(0), e(600), e(1200)], '', '', '')
case('v3 a v5.1 round after a v5.2 round', [e(0), d(), d()], '', 'probe_fields_missing', '')
case('v3 v5.1 rounds before v5.2 rounds are fine', [d(), e(600)], '', '')


def rows_at(seqs, seq):
    now = time.time()
    return [dict(seq=s, epoch=now, **({'error': 'x'} if x == ERR else {'data': x})) for s, x in zip(seqs, seq)]


def case_at(name, seqs, seq, want_seqs, *expect):
    done[0] += 1
    result = A.replay(rows_at(seqs, seq))
    got = [set(e) for _, e in result]
    want = [set(e.split(',')) if e else set() for e in expect]
    shown.update(*got)
    ok = got == want and [s for s, _ in result] == want_seqs
    print('%s %-48s | observed %s seqs %s' % ('OK  ' if ok else 'DIFF', name, [sorted(x) for x in got], [s for s, _ in result]))
    if not ok:
        bad.append(name)


case_at('v3 B7 the same seq twice', [1, 2, 2], [d(), d(), d()], [1, 2, 3], '', '', 'duplicate_seq')
case_at('v3 B7 a lower seq comes after the largest', [1, 3, 2, 4], [d(), d(), d(), d()], [1, 2, 3, 4], '', '', 'duplicate_seq', '')
case_at('v3 B7 increasing seqs with a gap', [1, 2, 5], [d(), d(), d()], [1, 2, 3], '', '', '')
case_at('v3 B7 on a failed reading too', [1, 2, 2], [d(), ERR, ERR], [1, 2, 3], '', '', 'duplicate_seq,unreadable_twice')

# ---- v3.1 new and changed events (CL565 W3): each a case that must fire and one that must not
ended = dict(frozen, runs={R1: 'interrupted_unused', R2: 'running'}, trainers=1, interrupted=[R1])
one = dict(frozen, runs={R1: 'finished', R2: 'running'}, finished=[R1], trainers=1)
left = dict(frozen, runs={R1: 'finished', R2: 'interrupted_unused'}, finished=[R1], alerted=[R2], interrupted=[R2], third_started=True,
            trainers=0)


def endt(t, **kw):
    """20261006 v1 interrupted, 20261007 training (its timing file 5 s old) at T0 + t."""
    x = dict(ended, timing={R2: tm(t - 5)})
    x.update(kw)
    return e(t, **x)


def onet(t, **kw):
    """20261006 v1 finished, 20261007 training (its timing file 5 s old) at T0 + t."""
    x = dict(one, timing={R2: tm(t - 5)})
    x.update(kw)
    return e(t, **x)


case('v31 restart_overdue: pending past D_RESTART', [train(0), endt(600, restart_pending=[R1]), endt(600 + RS + 1, restart_pending=[R1])],
     START, 'interruption', 'restart_overdue')
case('v31 restart_overdue: not at the deadline', [train(0), endt(600, restart_pending=[R1]), endt(600 + RS, restart_pending=[R1])],
     START, 'interruption', '')
case('v31 restart_overdue: once per run', [train(0), endt(600, restart_pending=[R1]), endt(600 + RS + 1, restart_pending=[R1]),
                                            endt(600 + RS + 601, restart_pending=[R1])], START, 'interruption', 'restart_overdue', '')
case('v31 restart_overdue: a lost restart (no flag, no alert)', [train(0), endt(600), endt(600 + RS + 1)], START, 'interruption', 'restart_overdue')
case('v31 restart_overdue: not for an alerted run', [train(0), endt(600, alerted=[R1]), endt(600 + RS + 1, alerted=[R1])],
     START, 'interruption', '')
case('v31 restart_overdue: not once the next version is in the state',
     [train(0), endt(600, restart_pending=[R1]),
      e(600 + RS + 1, runs={R1: 'interrupted_unused', R2V: 'running', R2: 'running'}, trainers=2, interrupted=[R1],
        timing={R2V: tm(600 + RS - 4), R2: tm(600 + RS - 4)}, **frozen)],
     START, 'interruption', 'run_started,second_run_version')
case('v31 third_seed_overdue past D_THIRD', [train(0), onet(600), onet(600 + DT + 1)], START, 'seed_finished', 'third_seed_overdue')
case('v31 third_seed_overdue: not at the deadline', [train(0), onet(600), onet(600 + DT)], START, 'seed_finished', '')
case('v31 third_seed_overdue: not once third_started', [train(0), onet(600), onet(600 + DT + 1, third_started=True)], START, 'seed_finished', '')
case('v31 no_run_left once nothing can start again', [train(0), e(600, **left), e(600 + DT + 1, **left)],
     START, 'interruption,seed_finished', 'no_run_left')
case('v31 no_run_left: not inside the third-seed window', [train(0), e(600, **left), e(600 + DT, **left)], START, 'interruption,seed_finished', '')
case('v31 no_run_left: not while a restart is pending', [train(0), e(600, **dict(left, alerted=[], restart_pending=[R2])),
                                                          e(600 + RS + 1, **dict(left, alerted=[], restart_pending=[R2]))],
     START, 'interruption,seed_finished', 'restart_overdue')
case('v31 no_run_left: not when all three finished', [train(0), e(600, runs={R1: 'finished', R2: 'finished', R3: 'finished'},
                                                                  finished=[R1, R2, R3], third_started=True, trainers=0, **frozen)],
     START, 'run_started,seed_finished')
case('v31 state_stale in the launch window after D_LAUNCH', [e(0, **frozen), e(L + 1, state_mtime=T0 + L + 1 - SS - 1, **frozen)],
     'sums_written,frozen', 'launch_overdue,state_stale')
case('v31 state_stale in the freeze window after D_FREEZE', [e(0, **summed), e(F + 1, state_mtime=T0 + F + 1 - SS - 1, **summed)],
     'sums_written', 'freeze_overdue,state_stale')
case('v31 state_stale: not inside a restart window', [train(0), endt(600, state_mtime=T0 + 600 - SS - 1)], START, 'interruption')
case('v31 state_stale after the restart window', [train(0), endt(600), endt(600 + RS + 1, state_mtime=T0 + 600 + RS + 1 - SS - 1)],
     START, 'interruption', 'restart_overdue,state_stale')
case('v31 state_stale: not inside the third-seed window', [train(0), onet(600, state_mtime=T0 + 600 - SS - 1)], START, 'seed_finished')
case('v31 state_stale after the third-seed window', [train(0), onet(600), onet(600 + DT + 1, state_mtime=T0 + 600 + DT + 1 - SS - 1)],
     START, 'seed_finished', 'third_seed_overdue,state_stale')
case('v31 ECC: GPU 1 uncorrected grew', [e(0), e(600, ecc_gpu1=ecc(1))], '', 'ecc_uncorrected_grew')
case('v31 ECC: GPU 1 corrected only does not wake', [e(0), e(600, ecc_gpu1=ecc(0, 5))], '', '')
case('v31 ECC: a failed GPU 1 query is skipped, growth still seen', [e(0), e(600, ecc_gpu1='query failed: x'), e(1200, ecc_gpu1=ecc(2))],
     '', '', 'ecc_uncorrected_grew')
case('v31 freeze_overdue: not on an unreadable state after the freeze',
     [train(0), train(F + 1, state_readable=False, prepared=False, runs={R1: 'in_log_only', R2: 'in_log_only'}, timing={})],
     START, 'state_unreadable')
case('v31 launch_overdue: not on an unreadable state and a missing log',
     [train(0), train(L + 1, state_readable=False, prepared=False, runs={}, timing={}, log_present=False)],
     START, 'daemon_log_shrank,state_unreadable')


def case_armed(name, seq, armed, *expect):
    """As case(), with the number of rows the alarm process found when it armed (old_probe)."""
    done[0] += 1
    got = [set(e) for _, e in A.replay(rows(seq), armed)]
    want = [set(e.split(',')) if e else set() for e in expect]
    shown.update(*got)
    ok = got == want
    print('%s %-48s | observed %s' % ('OK  ' if ok else 'DIFF', name, [sorted(x) for x in got]))
    if not ok:
        bad.append(name)


case_armed('v31 old_probe: first good round after arming lacks server_epoch', [d(), d()], 1, '', 'old_probe')
case_armed('v31 old_probe: first good round after arming has it', [d(), e(600)], 1, '', '')
case_armed('v31 old_probe: rounds before arming are not judged', [d(), d(), e(1200)], 2, '', '', '')
case_armed('v31 old_probe: a failed reading is not a good round', [d(), ERR, d()], 1, '', '', 'old_probe')
case_armed('v31 old_probe: judged once per arming', [d(), d(), d()], 1, '', 'old_probe', '')
case_armed('v31 old_probe: an empty log at arming', [d()], 0, 'old_probe')

src = (H / 'checks/s19_watch_alarm_v3_1.py').read_text(encoding='utf-8')
every = set(re.findall(r"\.add\('([a-z0-9_]+)'\)", src))
done[0] += 1
print('%s every event has a positive case | observed %d events, not shown %s' % ('OK  ' if every <= shown else 'DIFF', len(every), sorted(every - shown)))
if not every <= shown:
    bad.append('coverage')


def check(name, ok, seen):
    done[0] += 1
    print('%s %-48s | observed %r' % ('OK  ' if ok else 'DIFF', name, seen))
    if not ok:
        bad.append(name)


def write_log(name, seq, tail=''):
    p = OUT / name
    with open(p, 'x', encoding='utf-8', newline='\n') as f:
        for r in rows(seq):
            f.write('ROUND %s\n' % json.dumps(r))
        f.write(tail)
    return p


k = [0]


def alarm(log, *args, pid=None):
    k[0] += 1
    pid = pid or OUT / ('alarm_%d.pid' % k[0])
    p = subprocess.run([sys.executable, '-B', str(H / 'checks/s19_watch_alarm_v3_1.py'), '--log', str(log), '--pid-file', str(pid), '--poll', '0.2'] + list(args),
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30)
    m = re.search(r'EVENT seq=(\d+) (\S+)', p.stdout.decode())
    return p.returncode, (int(m.group(1)), m.group(2)) if m else None


log = write_log('rounds.log', [d(), d(hold=False), d(hold=False, interrupted=[R1]), d(hold=False, interrupted=[R1])])
check('B wakes at the first event', alarm(log) == (10, (2, 'hold_absent')), k)
got = alarm(log, '--after', '2')
check('B gap 3: re-arm loses no round', got == (10, (3, 'interruption')), got)
got = alarm(log, '--after', '3', '--until-idle')
check('B idle', got == (0, None), got)
got = alarm(log, '--after', '3', '--stale', '1')
check('B stale', got[0] == 11, got)
got = alarm(write_log('bad.log', [d()], 'ROUND {broken\n'))
check('B bad line', got[0] == 12, got)
got = alarm(write_log('incomplete.log', [d()], 'ROUND {"seq": 2, "da'), '--until-idle')
check('B incomplete last line waits', got == (0, None), got)
got = alarm(OUT / 'none.log', '--until-idle')
check('B no log yet', got == (0, None), got)
used = OUT / 'used.pid'
used.write_text('WINPID 1\n', encoding='utf-8')
got = alarm(log, '--until-idle', pid=used)
check('B pid file in use refuses', got[0] not in (0, 10, 11, 12), got)

# ---- v3 through the process (B7, B8, a malformed v5.2 round)
log3 = write_log('rounds_v3.log', [e(0), e(600), e(1200)])
got = alarm(log3, '--after', '4')
check('B v3 B8 --after beyond the newest seq exits 12', got == (12, (4, 'after_beyond_log')), got)
got = alarm(log3, '--after', '3', '--until-idle')
check('B v3 B8 --after at the newest seq is accepted', got == (0, None), got)
got = alarm(OUT / 'none_v3.log', '--after', '9', '--until-idle')
check('B v3 B8 no log yet: --after is not judged', got == (0, None), got)
dup = OUT / 'dup.log'
with open(dup, 'x', encoding='utf-8', newline='\n') as f:
    for r in rows_at([1, 2, 2, 3], [d(), d(), d(), d()]):
        f.write('ROUND %s\n' % json.dumps(r))
got = alarm(dup, '--after', '1')
check('B v3 B7 a duplicate seq wakes through the process', got == (10, (3, 'duplicate_seq')), got)
got = alarm(dup, '--after', '3', '--until-idle')
check('B v3 B7 re-armed after it: nothing more', got == (0, None), got)
short = e(600)
del short['finished']
got = alarm(write_log('missing_field.log', [e(0), short]), '--until-idle')
check('B v3 a v5.2 round missing a field is a bad round', got == (12, (0, 'bad_round')), got)

# ---- v3.1 through the process (ALARM_V3-2, ALARM_V3-10, ALARM_V3-3)


def alarm_text(log, *args):
    k[0] += 1
    pid = OUT / ('alarm_%d.pid' % k[0])
    p = subprocess.run([sys.executable, '-B', str(H / 'checks/s19_watch_alarm_v3_1.py'), '--log', str(log), '--pid-file', str(pid), '--poll', '0.2']
                       + list(args), stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30)
    return p.returncode, p.stdout.decode()


def seq_log(name, seqs, seq):
    p = OUT / name
    with open(p, 'x', encoding='utf-8', newline='\n') as f:
        for r in rows_at(seqs, seq):
            f.write('ROUND %s\n' % json.dumps(r))
    return p


three = [d(), d(hold=False), d(hold=False, daemon=[])]
rc, text = alarm_text(seq_log('dup_after.log', [1, 2, 2], three), '--after', '2')
check('B v31 a repeated seq after the acknowledged row wakes with its events', rc == 10 and 'EVENT seq=3 daemon_gone,duplicate_seq own_seq=2' in text,
      (rc, text.splitlines()[-1:]))
rc, text = alarm_text(seq_log('nodup_after.log', [1, 2, 3], three), '--after', '2')
check('B v31 increasing seqs: no duplicate_seq', rc == 10 and 'EVENT seq=3 daemon_gone own_seq=3' in text, (rc, text.splitlines()[-1:]))
rc, text = alarm_text(seq_log('stale_rows.log', [1, 3, 2], [d(), d(), d()]), '--after', '3', '--stale', '1')
check('B v31 stale_log gives the row count and the own seq', rc == 11 and 'EVENT seq=3 stale_log own_seq=2' in text, (rc, text.splitlines()[-1:]))


def live(name, first, appended, *args):
    """The alarm armed on a one-row log; one row appended (as the watcher would) after it printed ARMED."""
    log = write_log(name, [first])
    k[0] += 1
    p = subprocess.Popen([sys.executable, '-B', str(H / 'checks/s19_watch_alarm_v3_1.py'), '--log', str(log), '--pid-file',
                          str(OUT / ('alarm_%d.pid' % k[0])), '--poll', '0.2'] + list(args), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    armed_line = p.stdout.readline().decode()
    with open(log, 'a', encoding='utf-8', newline='\n') as f:
        f.write('ROUND %s\n' % json.dumps(dict(seq=2, epoch=time.time(), data=appended)))
    try:
        out, _ = p.communicate(timeout=30)
    except subprocess.TimeoutExpired:
        p.kill()
        out, _ = p.communicate()
        return None, armed_line + out.decode()
    return p.returncode, armed_line + out.decode()


rc, text = live('live_old.log', d(), d())
check('B v31 old_probe: a v5.1 round after ARMED wakes', rc == 10 and 'rows=1' in text and 'EVENT seq=2 old_probe own_seq=2' in text,
      (rc, text.splitlines()))
rc, text = live('live_new.log', e(0), e(0), '--stale', '2')
check('B v31 old_probe: a v5.3 round after ARMED does not', rc == 11 and 'rows=1' in text and 'EVENT seq=2 stale_log own_seq=2' in text
      and 'old_probe' not in text, (rc, text.splitlines()))

py = [sys.executable, '-c']
WATCH = [('good', py + ["import sys; sys.stdin.read(); print('PROBE {\"ok\":[1]}')"], 'data', 0),
         ('failing command', py + ["import sys; sys.stdin.read(); sys.stderr.write('no route'); sys.exit(255)"], 'error', 1),
         ('two probe lines', py + ["import sys; sys.stdin.read(); print('PROBE {}'); print('PROBE {}')"], 'error', 1),
         ('bad json', py + ["import sys; sys.stdin.read(); print('PROBE {')"], 'error', 1),
         ('timeout', py + ['import time; time.sleep(20)'], 'error', 1),
         ('missing program', [str(OUT / 'no_such_program.exe')], 'error', 1)]
PSHA = hashlib.sha256((H / 'remote/watch_probe_v5_3.py').read_bytes()).hexdigest()  # CL570 X1: the digest given as --probe-sha256
wlog = OUT / 'watch.log'
V.TIMEOUT = 2
for i, (name, cmd, key, rc) in enumerate(WATCH, 1):
    V.COMMAND = cmd
    t0 = time.monotonic()
    got = V.main(['--log', str(wlog), '--pid-file', str(OUT / ('watch_%d.pid' % i)), '--once', '--probe-sha256', PSHA])
    last = json.loads(wlog.read_text(encoding='utf-8').strip().splitlines()[-1][6:])
    check('C ' + name, got == rc and key in last and last['seq'] == i and 'epoch' in last, (got, last.get('seq'), last.get('error', 'data')))
    if name == 'timeout':
        check('C the timeout is a timeout', last.get('error', '').startswith('timeout after') and time.monotonic() - t0 < 5,
              (last.get('error'), round(time.monotonic() - t0, 2)))
check('C LF line endings', b'\r' not in wlog.read_bytes(), 'bytes')

# ---- v3: what watcher v5.3 sends, its CLI and its ssh command line
probe = (H / 'remote/watch_probe_v5_3.py').read_bytes()
V.TIMEOUT = 10
V.COMMAND = py + ["import hashlib, sys; print('PROBE {\"sha\": \"%s\"}' % hashlib.sha256(sys.stdin.buffer.read()).hexdigest())"]
wlog2 = OUT / 'watch_v53.log'
got = V.main(['--log', str(wlog2), '--pid-file', str(OUT / 'watch_sha.pid'), '--once', '--probe-sha256', PSHA])
last = json.loads(wlog2.read_text(encoding='utf-8').strip().splitlines()[-1][6:])
check('C v5.4 sends exactly the bytes of probe v5.3', got == 0 and last.get('data', {}).get('sha') == hashlib.sha256(probe).hexdigest(),
      (got, last.get('data'), hashlib.sha256(probe).hexdigest()))
w53, w54 = [(H / r).read_text(encoding='utf-8') for r in ('remote/watch_v5_3.py', 'remote/watch_v5_4.py')]
cli = [re.findall(r"ap\.add_argument\([^\n]*\)", x) for x in (w53, w54)]
check('C v5.4 CLI is v5.3 plus --probe-sha256 (CL570 X1)', cli[1] == cli[0] + ["ap.add_argument('--probe-sha256', required=True, type=sha256_hex)"]
      and len(cli[0]) == 4, cli[1])
cmd = [re.search(r"^COMMAND = \[.*?'/usr/bin/python3 -I -S -'\]$", x, re.M | re.S).group(0) for x in (w53, w54)]
check('C v5.4 ssh command line equals v5.3', cmd[0] == cmd[1], cmd[1][-60:])
gone = [x for x in w53[w53.index('\nimport '):].splitlines() if x not in w54.splitlines()]
keys = ["read_bytes().replace(b'\\r\\n', b'\\n')", "os.getpid(), a.log))", "row = {'seq': seq}"]
check('C v5.4 drops exactly three v5.3 lines (CRLF change, pid-file write, row start)', len(gone) == 3
      and all(sum(k_ in x for x in gone) == 1 for k_ in keys), gone)

# ---- v5.4 (CL570 X1; PROBE_WATCHER-6, ALARM_V3-12): the digest at start and before every send, pid file and rows
pidtext = (OUT / 'watch_sha.pid').read_text(encoding='utf-8')
check('C v5.4 pid file: absolute LOG and the probe digest', re.search(r'^LOG (.+)$', pidtext, re.M).group(1) == str(wlog2.resolve())
      and re.search(r'^PROBE (.+) ([0-9a-f]{64})$', pidtext, re.M).group(2) == PSHA
      and re.search(r'^PROBE (.+) ', pidtext, re.M).group(1).endswith('watch_probe_v5_3.py'), pidtext.splitlines())
sent16 = [json.loads(x[6:]).get('probe_sha256_16') for p_ in (wlog, wlog2) for x in p_.read_text(encoding='utf-8').splitlines() if x.startswith('ROUND ')]
check('C v5.4 every round records the first 16 hex of the sent digest', len(sent16) == len(WATCH) + 1 and set(sent16) == {PSHA[:16]},
      (len(sent16), set(sent16)))
rel = os.path.relpath(OUT / 'watch_rel.log')
got = V.main(['--log', rel, '--pid-file', str(OUT / 'watch_rel.pid'), '--once', '--probe-sha256', PSHA])
logged = re.search(r'^LOG (.+)$', (OUT / 'watch_rel.pid').read_text(encoding='utf-8'), re.M).group(1)
check('C v5.4 a relative --log is recorded absolute', got == 0 and os.path.isabs(logged) and logged == str(pathlib.Path(rel).resolve()),
      (got, rel, logged))
mark_py, mark_ok, mark_no = OUT / 'mark_standin.py', OUT / 'sent_marker_ok.txt', OUT / 'sent_marker_wrong.txt'
with open(mark_py, 'x', encoding='utf-8', newline='\n') as f:
    f.write("import sys\nopen(sys.argv[1], 'x').close()\nsys.stdin.buffer.read()\nprint('PROBE {}')\n")
V.COMMAND = [sys.executable, '-B', str(mark_py), str(mark_ok)]
got = V.main(['--log', str(OUT / 'watch_mark.log'), '--pid-file', str(OUT / 'watch_mark.pid'), '--once', '--probe-sha256', PSHA])
check('C v5.4 matching digest: the stand-in ssh is called (control for the next item)', got == 0 and mark_ok.exists(), (got, mark_ok.exists()))
V.COMMAND = [sys.executable, '-B', str(mark_py), str(mark_no)]
wrong = '0' * 64
wlog3 = OUT / 'watch_wrong.log'
got = V.main(['--log', str(wlog3), '--pid-file', str(OUT / 'watch_wrong.pid'), '--once', '--probe-sha256', wrong])
lines3 = wlog3.read_text(encoding='utf-8').splitlines() if wlog3.exists() else []
check('C v5.4 wrong digest at start: exit 3, nothing sent, no pid file, one line why', got == 3 and not mark_no.exists()
      and not (OUT / 'watch_wrong.pid').exists() and len(lines3) == 1 and lines3[0].startswith('PROBE_MISMATCH ')
      and ' at start: ' in lines3[0] and PSHA in lines3[0] and wrong in lines3[0], (got, mark_no.exists(), lines3))
same, other = OUT / 'probe_same', OUT / 'probe_other'
same.mkdir()
other.mkdir()
with open(same / 'watch_probe_v5_3.py', 'xb') as f:
    f.write(probe)
with open(other / 'watch_probe_v5_3.py', 'xb') as f:
    f.write(probe + b'# replaced\n')
HERE0 = V.HERE
V.COMMAND = py + ["import hashlib, sys; print('PROBE {\"sha\": \"%s\"}' % hashlib.sha256(sys.stdin.buffer.read()).hexdigest())"]
wlog4 = OUT / 'watch_replaced.log'
box = {}
V.HERE = same
th = threading.Thread(target=lambda: box.update(rc=V.main(['--log', str(wlog4), '--pid-file', str(OUT / 'watch_replaced.pid'), '--interval', '3',
                                                           '--probe-sha256', PSHA])), daemon=True)
th.start()
until = time.monotonic() + 20
while time.monotonic() < until and not (wlog4.exists() and 'ROUND ' in wlog4.read_text(encoding='utf-8')):
    time.sleep(0.05)
V.HERE = other
th.join(30)
V.HERE = HERE0
lines4 = wlog4.read_text(encoding='utf-8').splitlines() if wlog4.exists() else []
r4 = [json.loads(x[6:]) for x in lines4 if x.startswith('ROUND ')]
m4 = [x for x in lines4 if x.startswith('PROBE_MISMATCH ')]
check('C v5.4 probe replaced while running: exit 4, the next round not sent', box.get('rc') == 4 and not th.is_alive() and len(r4) == 1
      and r4[0].get('data', {}).get('sha') == PSHA and len(m4) == 1 and ' before round 2: ' in m4[0], (box, len(r4), m4))
codes, buf = [], io.StringIO()
for bad_opt in (['--probe-sha256', PSHA.upper()], ['--probe-sha256', PSHA[:63]], []):
    with contextlib.redirect_stderr(buf):
        try:
            V.main(['--log', str(OUT / 'watch_opt.log'), '--pid-file', str(OUT / 'watch_opt.pid'), '--once'] + bad_opt)
            codes.append(None)
        except SystemExit as exc:
            codes.append(exc.code)
check('C v5.4 a missing or malformed --probe-sha256 is a usage error (exit 2), nothing written', codes == [2, 2, 2]
      and not (OUT / 'watch_opt.log').exists() and not (OUT / 'watch_opt.pid').exists(), codes)

# ---- D: process check v3 (sealed D1)
PC = module('procs', 'checks/s18_local_processes_v3.py')
REAL_TASKLIST = PC.tasklist_pids


def round_log(name, entries, tail=''):
    p = OUT / name
    with open(p, 'x', encoding='utf-8', newline='\n') as f:
        for seq, epoch in entries:
            f.write('ROUND %s\n' % json.dumps({'seq': seq, 'data': {}, 'at': 'x', 'epoch': epoch}))
        f.write(tail)
    return p


now = time.time()
row, lower, unread = PC.newest_round(round_log('pc_fresh.log', [(1, now - 1300), (2, now - 700), (3, now - 100)]))
check('D newest round = the last complete ROUND line', row is not None and row['seq'] == 3 and (lower, unread) == (0, 0), (row and row['seq'], lower, unread))
row, lower, unread = PC.newest_round(round_log('pc_dup.log', [(1, now - 700), (2, now - 600), (2, now - 500)], 'ROUND {broken\nROUND {"seq": 4, "ep'))
check('D repeated seq and bad line counted, incomplete tail unread', row is not None and row['seq'] == 2 and (lower, unread) == (1, 1),
      (row and row['seq'], lower, unread))
check('D no log', PC.newest_round(OUT / 'pc_none.log') == (None, 0, 0), PC.newest_round(OUT / 'pc_none.log'))
standin = OUT / 's07_standin.py'
with open(standin, 'x', encoding='utf-8', newline='\n') as f:
    f.write("print('NOW stand-in')\nprint('PIPELINE NOT_CONFIRMED (stand-in for s07, which reads raw/)')\n")
PC.S07 = standin
PC.tasklist_pids = lambda: (0, {os.getpid()})


def pidfile(name, pid, log=None):
    p = OUT / name
    with open(p, 'x', encoding='utf-8', newline='\n') as f:
        f.write('STARTED x\nWINPID %d\n' % pid + ('LOG %s\n' % log if log else ''))
    return p


def run_pc(watcher, alarm_file):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = PC.main([str(watcher), str(alarm_file)])
    return rc, buf.getvalue()


me = os.getpid()
live = round_log('pc_live.log', [(1, now - 650), (2, now - 50)])
rc, text = run_pc(pidfile('w_live.pid', me, live), pidfile('a_live.pid', me))
check('D alive: pid listed and newest round fresh', rc == 0 and 'WATCHER_V53 alive=True' in text and 'ALARM_V3 alive=True' in text
      and 'PIPELINE NOT_CONFIRMED (stand-in' in text, text.splitlines()[-3:])
old = round_log('pc_old.log', [(1, now - 2000), (2, now - PC.ROUND_AGE_MAX - 30)])
rc, text = run_pc(pidfile('w_old.pid', me, old), pidfile('a_old.pid', me))
check('D a fresh file with an old newest round: not alive', rc == 0 and time.time() - old.stat().st_mtime < 60 and 'WATCHER_V53 alive=False' in text
      and 'fresh=False' in text and 'ALARM_V3 alive=True' in text, text.splitlines()[-3:])
rc, text = run_pc(pidfile('w_gone.pid', 999999, live), pidfile('a_gone.pid', 999999))
check('D pids not listed: neither alive', rc == 0 and 'WATCHER_V53 alive=False' in text and 'ALARM_V3 alive=False' in text, text.splitlines()[-3:])
rc, text = run_pc(pidfile('w_nolog.pid', me), pidfile('a_nolog.pid', me))
check('D a watcher pid file without LOG: not alive', rc == 0 and 'WATCHER_V53 alive=False' in text and 'ALARM_V3 alive=True' in text, text.splitlines()[-3:])
PC.tasklist_pids = lambda: (1, set())
rc, text = run_pc(pidfile('w_err.pid', me, live), pidfile('a_err.pid', me))
check('D tasklist failure exits 4', rc == 4 and 'TASKLIST_ERROR rc=1' in text, text.splitlines()[-1:])
rc_t, real = REAL_TASKLIST()
check('D the real tasklist lists this drill as python.exe (listing only)', rc_t == 0 and me in real, (rc_t, len(real)))
PC.tasklist_pids = lambda: (0, {me})
rc, text = run_pc(OUT / 'watch_sha.pid', pidfile('a_real.pid', me))
check('D process check v3 on the pid file watcher v5.4 wrote (ALARM_V3-12)', rc == 0 and 'WATCHER_V53 alive=True' in text
      and ('log=%s ' % wlog2.resolve()) in text, text.splitlines()[-3:])

# ---- E: deadline constants against the derivation
deadlines = (H / 'records/s18_deadlines_1.txt').read_text(encoding='utf-8')
want = {k_: int(v) for k_, v in re.findall(r'^CONST ([A-Z_]+) (\d+)$', deadlines, re.M)}
have = {k_: getattr(A, k_) for k_ in ('D_SUMS', 'D_FREEZE', 'D_LAUNCH', 'D_FIRST_STEP', 'D_STALL', 'D_STATE', 'AGAIN_EVERY', 'MISMATCH_READINGS')}
have['STALE_DEFAULT'] = int(float(re.search(r"ap\.add_argument\('--stale', type=float, default=([\d.]+)\)", src).group(1)))
have['ROUND_AGE_MAX'] = PC.ROUND_AGE_MAX
check('E constants equal records/s18_deadlines_1.txt', have == want and len(want) == 10, sorted(set(have.items()) ^ set(want.items())) or sorted(have.items()))
d2 = (H / 'records/s19_deadlines_2.txt').read_text(encoding='utf-8')
want2 = {k_: int(v) for k_, v in re.findall(r'^CONST ([A-Z_]+) (\d+)$', d2, re.M)}
have2 = dict(have, D_RESTART=A.D_RESTART, D_THIRD=A.D_THIRD)
check('E v3.1 constants equal records/s19_deadlines_2.txt', have2 == want2 and len(want2) == 12 and A.D_RESTART == A.D_LAUNCH
      and A.D_THIRD == A.D_LAUNCH + 600, sorted(set(have2.items()) ^ set(want2.items())) or sorted(have2.items()))

# ---- F: probe v5.2 (sealed A1, A2)
p52 = (H / 'remote/watch_probe_v5_2.py').read_text(encoding='utf-8')
p53 = probe.decode('utf-8')
L52, L53 = p52.splitlines(), p53.splitlines()
kept = [x for x in L52 if "d['" in x or 'pids(' in x or 'roots(' in x]
missing = [x for x in kept if x not in L53]
check('F W1 v5.2 count, pattern and field lines kept (v5.1 inside them)', len(kept) >= 34
      and missing == ["    d['log_last_epoch'] = line_epoch(lines[-1]) if lines else None"], (len(kept), missing))
ll = [x for x in L52 if "'nvidia-smi', '-L'" in x]
check('F W1 the nvidia-smi -L call is unchanged', len(ll) == 1 and ll[0] in L53, ll)
check('F W1 pgrep patterns unchanged', re.findall(r"pids\('([^']+)'\)", p52) == re.findall(r"pids\('([^']+)'\)", p53), re.findall(r"pids\('([^']+)'\)", p53))
fields = []
for src_ in (p52, p53):
    first = re.search(r"^    d = \{(.*)\}$", src_, re.M).group(1)
    fields.append(set(re.findall(r"d\['([a-z0-9_]+)'\]", src_)) | set(re.findall(r"'([a-z0-9_]+)': ", first)))
check('F W1 exactly four new fields over v5.2', fields[0] <= fields[1] and fields[1] - fields[0] == {'ecc_gpu1', 'restart_pending', 'third_started', 'alerted'},
      sorted(fields[1] - fields[0]))
writes = re.findall(r"open\([^)]*['\"][wax+]b?['\"]|os\.(?:makedirs|mkdir|remove|unlink|rename|replace|rmdir|symlink|link|chmod|truncate)\(|shutil", p53)
check('F A1 no write call in the probe', not writes, writes)
check('F the probe ends with one main() call', p53.endswith('\n\nmain()\n') and p53.count('\nmain()') == 1, p53[-12:])
ns = {'__name__': 'probe_under_test'}
exec(compile(p53[:-len('main()\n')], 'watch_probe_v5_3.py', 'exec'), ns)


class Answer:
    def __init__(self, out=b'', rc=0, exc=None):
        self.out, self.rc, self.exc, self.cmd = out, rc, exc, None

    def __call__(self, cmd, **kw):
        self.cmd = cmd
        if self.exc is not None:
            raise self.exc
        return types.SimpleNamespace(returncode=self.rc, stdout=self.out, stderr=b'stand-in')


fake = types.SimpleNamespace(PIPE=subprocess.PIPE, DEVNULL=subprocess.DEVNULL, TimeoutExpired=subprocess.TimeoutExpired, run=None, Popen=None)
ns['subprocess'] = fake
rec_line = [x for x in ECC_REC if x.startswith('0, ')]


class Smi:
    """A stand-in for subprocess.Popen of the ECC query: records the command, its keywords, the timeout and a kill; answers as told."""

    def __init__(self, out=b'', rc=0, exc=None, hang=False):
        self.out, self.returncode, self.exc, self.hang = out, rc, exc, hang
        self.cmd, self.kw, self.timeout, self.killed, self.calls = None, None, None, False, 0

    def __call__(self, cmd, **kw):
        self.calls += 1
        self.cmd, self.kw = cmd, kw
        if self.exc is not None:
            raise self.exc
        return self

    def communicate(self, timeout=None):
        self.timeout = timeout
        if self.hang:
            raise subprocess.TimeoutExpired('nvidia-smi', timeout)
        return self.out, b'stand-in'

    def kill(self):
        self.killed = True


def ecc_of(used=0.0, **kw):
    fake.Popen = Smi(**kw)
    return ns['ecc_both'](used)


rec1 = [x for x in ECC_REC if x.startswith('1, ')]
D0 = {'uncorrected': 0, 'corrected': 0, 'mode': 'Enabled'}
results = {
    'record lines': ecc_of(out=('%s\n%s\n' % (rec_line[0], rec1[0])).encode() if rec_line and rec1 else b''),
    'counts': ecc_of(out=b'0, 3, 7, Enabled\n1, 2, 0, Enabled\n'),
    'N/A on GPU 1': ecc_of(out=b'0, 0, 0, Enabled\n1, [N/A], [N/A], Disabled\n'),
    'rc 6': ecc_of(out=b'', rc=6),
    'one line': ecc_of(out=b'0, 0, 0, Enabled\n'),
    'three lines': ecc_of(out=b'0, 0, 0, Enabled\n1, 0, 0, Enabled\n2, 0, 0, Enabled\n'),
    'swapped': ecc_of(out=b'1, 0, 0, Enabled\n0, 0, 0, Enabled\n'),
    'timeout': ecc_of(hang=True),
    'missing program': ecc_of(exc=FileNotFoundError(2, 'No such file or directory')),
}
ok = (results['record lines'] == (D0, D0) and results['counts'] == ({'uncorrected': 3, 'corrected': 7, 'mode': 'Enabled'},
                                                                      {'uncorrected': 2, 'corrected': 0, 'mode': 'Enabled'})
      and results['N/A on GPU 1'][0] == D0 and isinstance(results['N/A on GPU 1'][1], str)
      and all(isinstance(results[x][0], str) and results[x][0] == results[x][1] for x in ('rc 6', 'one line', 'three lines', 'timeout', 'missing program'))
      and all(isinstance(v, str) for v in results['swapped']))
check('F W1 ecc_both: both cards parsed, every failure kept as a string', ok, results)
fake.Popen = Smi(out=b'0, 0, 0, Enabled\n1, 0, 0, Enabled\n')
ns['ecc_both'](0.0)
check('F W1 ecc_both asks both GPUs at once for the four fields (no -i), stdin from DEVNULL',
      fake.Popen.cmd == ['nvidia-smi', '--query-gpu=' + ns['ECC_FIELDS'], '--format=csv,noheader,nounits']
      and ns['ECC_FIELDS'] == 'index,ecc.errors.uncorrected.volatile.total,ecc.errors.corrected.volatile.total,ecc.mode.current'
      and fake.Popen.kw.get('stdin') == subprocess.DEVNULL, (fake.Popen.cmd, fake.Popen.kw))
tree = OUT / 'probe_tree' / 'train'
run_dir = tree / R1 / 'runs' / 'b20fac587d2949abad1b57ed69b6018c'
run_dir.mkdir(parents=True)
with open(run_dir / 'timing_rank0.jsonl', 'x', encoding='utf-8', newline='\n') as f:
    f.write('{"epoch": 1}\n' * 3)
(tree / R2 / 'runs' / '63f25f29881943ad8ad7f84fec409349').mkdir(parents=True)
got = {r: ns['timing'](str(tree), r) for r in (R1, R2, R3, 'x/../y')}
want_t = {R1: {'dirs': 1, 'mtime': os.stat(run_dir / 'timing_rank0.jsonl').st_mtime, 'bytes': 39}, R2: {'dirs': 1, 'mtime': None, 'bytes': None},
          R3: {'dirs': 0, 'mtime': None, 'bytes': None}, 'x/../y': 'unexpected run id'}
check('F A1 timing: run_dir one level deep, mtime and bytes', got == want_t, got)
measure = (H / 'records/s18_measure_142_1.txt').read_text(encoding='utf-8')
logged = [x.split(':', 1)[1] for x in measure.splitlines() if re.match(r'^\d+:\d{4}-\d\d-\d\dT', x)]
stamps = [ns['line_epoch'](x) for x in logged]
date_parse = int(re.search(r'^DATE_PARSE (\d+) (\d+)$', measure, re.M).group(1))
check('F A1 line_epoch on the 158 real daemon log lines', len(logged) == 158 and None not in stamps and stamps == sorted(stamps) and date_parse in stamps
      and ns['line_epoch']('') is None and ns['line_epoch']('garbage text') is None, (len(logged), stamps[:1], stamps[-1:], date_parse))
check('F the GPU list of the v3 cases is the 142 record (3 lines)', len(GPUS) == 3, GPUS)

# ---- probe v5.3 (CL565 W1): the timeout budget, a real hanging child, last_epoch, flags, where the ECC query sits in main()
timeouts = []
for used in (0.0, 35.0, 49.0):
    fake.Popen = Smi(out=b'0, 0, 0, Enabled\n1, 0, 0, Enabled\n')
    ns['ecc_both'](used)
    timeouts.append(fake.Popen.timeout)
fake.Popen = Smi(out=b'0, 0, 0, Enabled\n1, 0, 0, Enabled\n')
skipped = ns['ecc_both'](49.5)
check('F W1 ECC timeout = min(20, 50 - used); under 1 s left it is skipped, no process', timeouts == [20, 15.0, 1.0] and fake.Popen.calls == 0
      and skipped[0] == skipped[1] and skipped[0].startswith('skipped: '), (timeouts, fake.Popen.calls, skipped))
slow = OUT / 'slow_smi_standin.py'
with open(slow, 'x', encoding='utf-8', newline='\n') as f:
    f.write('import time\ntime.sleep(30)\n')
children = []


def real_popen(cmd, **kw):
    children.append(subprocess.Popen([sys.executable, '-B', str(slow)], **kw))
    return children[-1]


fake.Popen = real_popen
t0 = time.monotonic()
hung = ns['ecc_both'](48.0)
took = time.monotonic() - t0
code = children[0].wait(timeout=20) if children else None
check('F W1 ECC: a query with no answer is killed at its timeout and not waited for', len(children) == 1 and hung[0] == hung[1]
      and 'killed, not waited for' in hung[0] and 1.9 <= took < 8 and code is not None, (hung, round(took, 2), code))
la = '2026-11-23T10:35:34+0800 conditions A(lzf sums)=False B(gate1)=True'
lb = '2026-11-23T10:45:34+0800 ALERT PRECONDITION first RuntimeError: formal-s20261006-v1 refused, rc 1'
LE = ns['last_epoch']
check('F W1 log_last_epoch: the last line that has a stamp', LE([la, lb, 'checker output, no stamp', '']) == ns['line_epoch'](lb)
      and LE([la]) == ns['line_epoch'](la) and LE(['no stamp', '']) is None and LE([]) is None and ns['line_epoch'](lb) is not None
      and "    d['log_last_epoch'] = last_epoch(lines)" in L53 and "    d['last'] = lines[-1][:240] if lines else ''" in L53,
      [LE([la, lb, 'x', '']), LE([la]), LE(['x', '']), LE([])])
state_ = {'runs': {R1: {'state': 'interrupted_unused', 'restart_pending': True},
                   R2: {'state': 'interrupted_unused', 'restart_pending': False, 'alert': True}, R3: {'state': 'running'}}, 'third_started': True}
check('F W1 restart_pending, third_started, alerted from the state file', ns['flags'](state_) == ([R1], True, [R2])
      and ns['flags']({}) == ([], False, []) and "    d['restart_pending'], d['third_started'], d['alerted'] = flags(state)" in L53,
      (ns['flags'](state_), ns['flags']({})))
body = p53[p53.index('\ndef main():\n'):]
spots = [body.find(x) for x in ("    started = time.monotonic()\n", "    d['identity'] = ",
                                "    d['ecc_gpu0'], d['ecc_gpu1'] = ecc_both(time.monotonic() - started)\n", "    print('PROBE ' + ")]
check('F W1 ECC once for both GPUs, after every v5.1 reading, before the PROBE line', -1 not in spots and spots == sorted(spots)
      and body.count('ecc_both(') == 1 and "'-i'" not in p53 and 'to be confirmed on 142' not in p53 and 'ecc0' not in p53, spots)

# ---- every v3 item kept with its expectation, except the lines listed (reason file, section W4); only loaded file names renamed
V3_SHA = 'a9c7d9fe1fcc0ae4e54f7ffbff43c646beb4f2b485031a6a9925b38e42c9212d'
CHANGED_V3 = ([275, 276, 277, 278, 348, 349, 368, 377, 381, 383] + list(range(385, 393)) + list(range(464, 479)) + [480, 482, 496, 501, 502, 503]
              + list(range(506, 521)) + list(range(539, 550)))
v3b = (H / 'checks/s18_drill_watch_v3.py').read_bytes()
v3 = v3b.decode('utf-8').splitlines()
v4 = pathlib.Path(__file__).read_text(encoding='utf-8').splitlines()
renamed = [x.replace('s18_watch_alarm_v3.py', 's19_watch_alarm_v3_1.py').replace('watch_v5_3.py', 'watch_v5_4.py') for x in v3]
pos, missing, n_renamed = 0, [], 0
for i in range(14, len(v3) + 1):
    if i in CHANGED_V3:
        continue
    x = renamed[i - 1]
    n_renamed += x != v3[i - 1]
    if x in v4[pos:]:
        pos = v4.index(x, pos) + 1
    else:
        missing.append(i)
check('V3 items kept verbatim, in order, except the listed lines', hashlib.sha256(v3b).hexdigest() == V3_SHA and not missing and n_renamed == 4
      and len(v3) == 551 and len(CHANGED_V3) == 65, (len(v3), len(CHANGED_V3), n_renamed, missing[:5]))
print('WATCH_DRILL items=%d differences=%d %s' % (done[0], len(bad), bad))
raise SystemExit(1 if bad else 0)
