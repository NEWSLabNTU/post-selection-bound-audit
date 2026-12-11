"""CL555 ruling 2: drill of watcher v5.3, alarm v3, process check v3 and probe v5.2 on this PC, on synthetic rounds and with a replaced ssh.
Nothing is sent to 142.  Expectations are fixed here before the first run.  Every item of checks/s15_drill_watch_v2.py is kept with its
expectation unchanged; only the files it loads changed (the item "V2 items kept verbatim" checks that against the v2 file).
 A  replay: v2's cases, then for every v3 event a positive case and negative cases (sealed B1-B11, and probe_fields_missing).
 B  the process: v2's items, then --after beyond the newest seq (exit 12), a duplicate seq through the process, a v5.2 round missing a field.
 C  watcher v5.3's loop: v2's items, then: it sends exactly probe v5.2's bytes; its CLI and ssh command are v5.2's.
 D  process check v3: the newest round by its epoch, never by the file's mtime; main() with a stand-in for s07 (which reads raw/) and a
    stand-in pid list; the real tasklist parser once (listing only).
 E  the deadline constants of alarm v3 and process check v3 against records/s18_deadlines_1.txt.
 F  probe v5.2: v5.1's counts, patterns and fields verbatim; exactly seven new fields; no write call; its new helpers run here with the
    final main() call removed (ecc0 on stand-in nvidia-smi answers, timing on a scratch tree, line_epoch on the real daemon log lines).
Not covered: the real ssh to 142 and the probe's main() (pgrep, /proc, os.statvfs, nvidia-smi exist only there); real watcher and alarm
processes over days; pid reuse under tasklist."""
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


A = module('alarm', 'checks/s18_watch_alarm_v3.py')
V = module('watcher', 'remote/watch_v5_3.py')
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


case_at('v3 B7 the same seq twice', [1, 2, 2], [d(), d(), d()], [1, 2, 2], '', '', 'duplicate_seq')
case_at('v3 B7 a lower seq comes after the largest', [1, 3, 2, 4], [d(), d(), d(), d()], [1, 3, 3, 4], '', '', 'duplicate_seq', '')
case_at('v3 B7 increasing seqs with a gap', [1, 2, 5], [d(), d(), d()], [1, 2, 5], '', '', '')
case_at('v3 B7 on a failed reading too', [1, 2, 2], [d(), ERR, ERR], [1, 2, 2], '', '', 'duplicate_seq,unreadable_twice')

src = (H / 'checks/s18_watch_alarm_v3.py').read_text(encoding='utf-8')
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
    p = subprocess.run([sys.executable, '-B', str(H / 'checks/s18_watch_alarm_v3.py'), '--log', str(log), '--pid-file', str(pid), '--poll', '0.2'] + list(args),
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
check('B v3 B7 a duplicate seq wakes through the process', got == (10, (2, 'duplicate_seq')), got)
got = alarm(dup, '--after', '2', '--until-idle')
check('B v3 B7 re-armed after it: nothing more', got == (0, None), got)
short = e(600)
del short['finished']
got = alarm(write_log('missing_field.log', [e(0), short]), '--until-idle')
check('B v3 a v5.2 round missing a field is a bad round', got == (12, (0, 'bad_round')), got)

py = [sys.executable, '-c']
WATCH = [('good', py + ["import sys; sys.stdin.read(); print('PROBE {\"ok\":[1]}')"], 'data', 0),
         ('failing command', py + ["import sys; sys.stdin.read(); sys.stderr.write('no route'); sys.exit(255)"], 'error', 1),
         ('two probe lines', py + ["import sys; sys.stdin.read(); print('PROBE {}'); print('PROBE {}')"], 'error', 1),
         ('bad json', py + ["import sys; sys.stdin.read(); print('PROBE {')"], 'error', 1),
         ('timeout', py + ['import time; time.sleep(20)'], 'error', 1),
         ('missing program', [str(OUT / 'no_such_program.exe')], 'error', 1)]
wlog = OUT / 'watch.log'
V.TIMEOUT = 2
for i, (name, cmd, key, rc) in enumerate(WATCH, 1):
    V.COMMAND = cmd
    t0 = time.monotonic()
    got = V.main(['--log', str(wlog), '--pid-file', str(OUT / ('watch_%d.pid' % i)), '--once'])
    last = json.loads(wlog.read_text(encoding='utf-8').strip().splitlines()[-1][6:])
    check('C ' + name, got == rc and key in last and last['seq'] == i and 'epoch' in last, (got, last.get('seq'), last.get('error', 'data')))
    if name == 'timeout':
        check('C the timeout is a timeout', last.get('error', '').startswith('timeout after') and time.monotonic() - t0 < 5,
              (last.get('error'), round(time.monotonic() - t0, 2)))
check('C LF line endings', b'\r' not in wlog.read_bytes(), 'bytes')

# ---- v3: what watcher v5.3 sends, its CLI and its ssh command line
probe = (H / 'remote/watch_probe_v5_2.py').read_bytes().replace(b'\r\n', b'\n')
V.TIMEOUT = 10
V.COMMAND = py + ["import hashlib, sys; print('PROBE {\"sha\": \"%s\"}' % hashlib.sha256(sys.stdin.buffer.read()).hexdigest())"]
wlog2 = OUT / 'watch_v53.log'
got = V.main(['--log', str(wlog2), '--pid-file', str(OUT / 'watch_sha.pid'), '--once'])
last = json.loads(wlog2.read_text(encoding='utf-8').strip().splitlines()[-1][6:])
check('C v5.3 sends exactly the bytes of probe v5.2', got == 0 and last.get('data', {}).get('sha') == hashlib.sha256(probe).hexdigest(),
      (got, last.get('data'), hashlib.sha256(probe).hexdigest()))
w52, w53 = [(H / r).read_text(encoding='utf-8') for r in ('remote/watch_v5_2.py', 'remote/watch_v5_3.py')]
cli = [re.findall(r"ap\.add_argument\([^\n]*\)", x) for x in (w52, w53)]
check('C v5.3 CLI equals v5.2 (--log --pid-file --interval --once)', cli[0] == cli[1] and len(cli[0]) == 4, cli[1])
cmd = [re.search(r"^COMMAND = \[.*?'/usr/bin/python3 -I -S -'\]$", x, re.M | re.S).group(0) for x in (w52, w53)]
check('C v5.3 ssh command line equals v5.2', cmd[0] == cmd[1], cmd[1][-60:])
head = w52.index('\nimport ')
changed = [x for x in w52[head:].splitlines() if x not in w53.splitlines()] + [x for x in w53[w53.index('\nimport '):].splitlines() if x not in w52.splitlines()]
check('C v5.3 code differs from v5.2 only in the probe file name', len(changed) == 2 and all('watch_probe_v5_' in x for x in changed), changed)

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

# ---- E: deadline constants against the derivation
deadlines = (H / 'records/s18_deadlines_1.txt').read_text(encoding='utf-8')
want = {k_: int(v) for k_, v in re.findall(r'^CONST ([A-Z_]+) (\d+)$', deadlines, re.M)}
have = {k_: getattr(A, k_) for k_ in ('D_SUMS', 'D_FREEZE', 'D_LAUNCH', 'D_FIRST_STEP', 'D_STALL', 'D_STATE', 'AGAIN_EVERY', 'MISMATCH_READINGS')}
have['STALE_DEFAULT'] = int(float(re.search(r"ap\.add_argument\('--stale', type=float, default=([\d.]+)\)", src).group(1)))
have['ROUND_AGE_MAX'] = PC.ROUND_AGE_MAX
check('E constants equal records/s18_deadlines_1.txt', have == want and len(want) == 10, sorted(set(have.items()) ^ set(want.items())) or sorted(have.items()))

# ---- F: probe v5.2 (sealed A1, A2)
p51 = (H / 'remote/watch_probe_v5_1.py').read_text(encoding='utf-8')
p52 = probe.decode('utf-8')
L51, L52 = p51.splitlines(), p52.splitlines()
kept = [x for x in L51 if "d['" in x or 'pids(' in x or 'roots(' in x]
missing = [x for x in kept if x not in L52]
check('F A2 v5.1 count, pattern and field lines kept', bool(kept) and not missing, (len(kept), missing))
ll = [x for x in L51 if "'nvidia-smi', '-L'" in x]
check('F A2 the nvidia-smi -L call keeps its arguments', len(ll) == 1 and ('    listed = ' + ll[0].strip()) in L52, ll)
check('F A2 pgrep patterns unchanged', re.findall(r"pids\('([^']+)'\)", p51) == re.findall(r"pids\('([^']+)'\)", p52), re.findall(r"pids\('([^']+)'\)", p52))
f51 = set(re.findall(r"d\['([a-z0-9_]+)'\]", p51))
first = re.search(r"^    d = \{(.*)\}$", p52, re.M).group(1)
f52 = set(re.findall(r"d\['([a-z0-9_]+)'\]", p52)) | set(re.findall(r"'([a-z0-9_]+)': ", first))
check('F A1 exactly seven new fields', f51 <= f52 and f52 - f51 == {'server_epoch', 'gpu_list', 'ecc_gpu0', 'state_mtime', 'timing', 'log_last_epoch', 'finished'},
      sorted(f52 - f51))
writes = re.findall(r"open\([^)]*['\"][wax+]b?['\"]|os\.(?:makedirs|mkdir|remove|unlink|rename|replace|rmdir|symlink|link|chmod|truncate)\(|shutil", p52)
check('F A1 no write call in the probe', not writes, writes)
check('F the probe ends with one main() call', p52.endswith('\n\nmain()\n') and p52.count('\nmain()') == 1, p52[-12:])
ns = {'__name__': 'probe_under_test'}
exec(compile(p52[:-len('main()\n')], 'watch_probe_v5_2.py', 'exec'), ns)


class Answer:
    def __init__(self, out=b'', rc=0, exc=None):
        self.out, self.rc, self.exc, self.cmd = out, rc, exc, None

    def __call__(self, cmd, **kw):
        self.cmd = cmd
        if self.exc is not None:
            raise self.exc
        return types.SimpleNamespace(returncode=self.rc, stdout=self.out, stderr=b'stand-in')


fake = types.SimpleNamespace(PIPE=subprocess.PIPE, run=None)
ns['subprocess'] = fake
rec_line = [x for x in ECC_REC if x.startswith('0, ')]


def ecc_of(**kw):
    fake.run = Answer(**kw)
    return ns['ecc0']()


results = {
    'record line': ecc_of(out=(rec_line[0] + '\n').encode() if rec_line else b''),
    'counts': ecc_of(out=b'0, 3, 7, Enabled\n'),
    'N/A': ecc_of(out=b'0, [N/A], [N/A], Disabled\n'),
    'rc 6': ecc_of(out=b'', rc=6),
    'index 1': ecc_of(out=b'1, 0, 0, Enabled\n'),
    'two lines': ecc_of(out=b'0, 0, 0, Enabled\n1, 0, 0, Enabled\n'),
    'timeout': ecc_of(exc=subprocess.TimeoutExpired('nvidia-smi', 20)),
    'missing program': ecc_of(exc=FileNotFoundError(2, 'No such file or directory')),
}
ok = (results['record line'] == {'uncorrected': 0, 'corrected': 0, 'mode': 'Enabled'} and results['counts'] == {'uncorrected': 3, 'corrected': 7, 'mode': 'Enabled'}
      and all(isinstance(results[x], str) for x in ('N/A', 'rc 6', 'index 1', 'two lines', 'timeout', 'missing program')))
check('F A1 ecc0: answers parsed, every failure kept as a string', ok, results)
check('F A1 ecc0 asks GPU 0 for the four fields', fake.run.cmd == ['nvidia-smi', '-i', '0', '--query-gpu=' + ns['ECC_FIELDS'], '--format=csv,noheader,nounits']
      and ns['ECC_FIELDS'] == 'index,ecc.errors.uncorrected.volatile.total,ecc.errors.corrected.volatile.total,ecc.mode.current', fake.run.cmd)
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

# ---- every v2 item kept with its expectation; only the loaded file names changed
v2 = (H / 'checks/s15_drill_watch_v2.py').read_text(encoding='utf-8').splitlines()[7:]
v3 = pathlib.Path(__file__).read_text(encoding='utf-8').splitlines()
renamed = [x.replace('s13_watch_alarm_v2_1.py', 's18_watch_alarm_v3.py').replace('watch_v5_2.py', 'watch_v5_3.py') for x in v2]
pos, missing = 0, []
for x in renamed:
    if x in v3[pos:]:
        pos = v3.index(x, pos) + 1
    else:
        missing.append(x)
check('V2 items kept verbatim, in order', not missing and sum(a != b for a, b in zip(v2, renamed)) == 4, (len(v2), sum(a != b for a, b in zip(v2, renamed)), missing[:3]))
print('WATCH_DRILL items=%d differences=%d %s' % (done[0], len(bad), bad))
raise SystemExit(1 if bad else 0)
