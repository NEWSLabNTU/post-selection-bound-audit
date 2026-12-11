"""CL800 tests of judge_poll.judge on synthetic poll outputs (no server): each case builds a poll text, runs a sequence
of polls through one state, and compares the verdict with the annex r6 section 4 / dispatch section 4 expectation.
usage: python -I -B test_judge_poll.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import judge_poll as J  # noqa: E402

sys.stdout.reconfigure(encoding='utf-8')
bad = 0
G, PD = 'F1_d00_G_direct_main_k00', 'F1_d00_P_del_del_k00'
R = '/home/thsxw/cl131/planted_signal_cl739/real_v13/run/groups'
BASE_MARKS = ['label table opened 4.3', 'features loaded 38.7', 'derived in memory 39.8', 'system 20261006 G_direct 290.4',
              'system 20261007 G_direct 430.4', 'system 20261008 G_direct 537.4', 'report written 543.0', 'done 543.7']


def mk(name_s):
    name, s = name_s.rsplit(' ', 1)
    return 'STDERR | [cl739] %-40s %9.1f s  maxrss 5507148 kB' % (name, float(s))


def poll(uptime, g_marks=None, g_alive=True, wd=True, rc=None, driver=True, launcher=True, df=3 * 10 ** 12,
         g_outcome='None', g_end='None', p_started=True, oc='None', end=True):
    L = ['UPTIME %.2f 1.0' % uptime, 'DATE x']
    if driver:
        L.append('PROC 500 400 01:00 /py -B -m cl162.driver_planted --config x')
    if launcher:
        L.append('PROC 400 1 01:00 bash /home/thsxw/cl131/planted_signal_cl739/real_v13/launch_driver.sh')
    if g_alive:
        L.append('PROC 1001 500 01:00 /py -B -m cl162.run_planted --policy G_direct')
    if wd:
        L.append('PROC 1101 1001 00:10 /py -I -B /x/cl162/s07_watchdog.py 1001 /x/supp07_readings.json 3600.0')
    L.append('DRIVER_RC present %s' % rc if rc is not None else 'DRIVER_RC absent')
    L.append('STAGE 0 end_present True')
    L.append('GROUP %s outcome %s tries 1 final_try None' % (G, g_outcome))
    L.append('TRY %s try01 pid 1001 gpu 1 start 2026-11-30T12:00:00+08:00 end %s rc None outcome %s' % (G, g_end, oc))
    if p_started:
        L.append('GROUP %s outcome complete tries 1 final_try try01' % PD)
        L.append('TRY %s try01 pid 1002 gpu 1 start 2026-11-30T12:00:20+08:00 end 2026-11-30T12:30:00+08:00 rc 0 outcome complete' % PD)
    if g_marks is not None:
        L.append('STDERR_FILE %s/%s/try01/stderr.log lines %d' % (R, G, len(g_marks)))
        L += [mk(x) for x in g_marks]
    L.append('DF_avail_bytes %d' % df)
    if end:
        L.append('=== end')
    return '\n'.join(L)


def case(name, polls, expect_last, expect_next=None):
    global bad
    st = {}
    out = []
    for t in polls:
        say, v, nxt = J.judge(t, st)
        out.append((v, nxt))
    ok = out[-1][0] == expect_last and (expect_next is None or out[-1][1] == expect_next)
    bad += not ok
    print('CASE %s observed=%s expected=%s%s %s' % (name, out, expect_last,
                                                  '' if expect_next is None else ' next %d' % expect_next,
                                                  'PASS' if ok else 'FAIL'))


S3 = BASE_MARKS + ['section 3 start 543.7']
case('a_watchdog_present_3705_not_yet', [poll(1000, S3), poll(4705, S3)], 'OK', 60)
case('a_watchdog_present_over_3705', [poll(1000, S3), poll(4705.5, S3)], 'STOP_A')
case('b_watchdog_absent_60_not_yet', [poll(1000, S3, wd=False), poll(1060, S3, wd=False)], 'OK')
case('b_watchdog_absent_over_60_report', [poll(1000, S3, wd=False), poll(1060.5, S3, wd=False)], 'REPORT_B')
case('b_report_only_once', [poll(1000, S3, wd=False), poll(1061, S3, wd=False), poll(1121, S3, wd=False)], 'OK')
case('b_watchdog_absent_over_3600_stop', [poll(1000, S3, wd=False), poll(1061, S3, wd=False), poll(4600.5, S3, wd=False)], 'STOP_B')
case('b_complete_marker_normal_close', [poll(1000, S3, wd=False), poll(1200, S3 + ['section 3 complete 762.6'], wd=False)], 'OK')
case('b_failed_marker_normal_close', [poll(1000, S3, wd=False), poll(5000, S3 + ['section 3 failed (timeout) 4143.7'], wd=False)], 'OK')
case('S_from_first_seen_not_marker', [poll(1000, BASE_MARKS), poll(1300, S3), poll(5004, S3)], 'OK')
case('S_from_first_seen_then_over', [poll(1000, BASE_MARKS), poll(1300, S3), poll(5005.5, S3)], 'STOP_A')
case('rc_nonzero', [poll(1000, S3, rc='1')], 'STOP_RC')
case('rc_zero_done', [poll(1000, S3, rc='0', driver=False, launcher=False, g_alive=False, wd=False,
                           g_outcome='complete', g_end='e', oc='complete')], 'DONE_RC0')
case('no_driver_no_launcher_no_rc', [poll(1000, S3, driver=False, launcher=False)], 'STOP_NODRIVER')
case('driver_gone_launcher_alive_ok', [poll(1000, S3, driver=False, launcher=True)], 'OK')
case('oom_outcome', [poll(1000, S3, g_alive=False, wd=False, g_end='e', oc='oom')], 'STOP_OOM')
case('disk_low', [poll(1000, S3, df=5 * 10 ** 9 - 1)], 'STOP_DISK')
case('cadence_slow_before_second_system_mark', [poll(1000, BASE_MARKS[:4])], 'OK', 300)
case('cadence_fast_from_second_system_mark', [poll(1000, BASE_MARKS[:5])], 'OK', 60)
case('cadence_after_identity_phase', [poll(1000, S3 + ['section 3 complete 762.6'], g_alive=False, wd=False,
                                           g_outcome='complete', g_end='e', oc='complete')], 'OK', 1800)
case('incomplete_poll_output', [poll(1000, S3, end=False)], 'OK', 60)
print('RESULT=%s' % ('PASS' if not bad else 'FAIL'))
sys.exit(1 if bad else 0)
