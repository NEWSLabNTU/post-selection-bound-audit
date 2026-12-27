"""Version 4 of rehearse_cl1055.py: one more scene, rz, the step is sent only after the failure (the likely case while the release is being given).
There are then no readings of the step from the time the segment ran; the reading "before" is the waiter's own one at its launch.  Nothing else is changed."""
from pathlib import Path
f = Path(__file__).resolve().parents[1] / 'code/cl1055_rehearsal/rehearse_cl1055.py'
t = f.read_bytes().decode()
for old, new in [("def guard(f):\n", '''def rz():
    """The step is sent only after the segment has failed and the hand-over has stopped."""
    s = Guest('rz', s06_reference_xy30=14)
    s.arm()
    s.on_card()
    s.others(12000)
    s.ends(s.x)
    time.sleep(3)
    work = s.rearm()
    s.until('started_again')
    s.others(4000)
    end, chain, v = s.ends(work), s.ends(s.w), s.view()
    fail = next(e for e in v['step'] if e['kind'] == 'failed')
    check('rz_sent_after_the_failure', end['status'] == chain['status'] == 'completed' and end['attempts'] == 2 and fail['before'] is None and fail['at_launch']['compute_pids'] == [1, 2]
          and [p['whose'] for p in fail['after']['processes']] == ['other'] * 2, str(end)[:120])
    for n, bad in (('R2', R.r2(v)), ('R3', R.r3(v, NEED, HOLD)), ('R4', R.r4(v)), ('R5', R.r5(v, ['s06_reference_xy30'] + LATER))):
        check('rz_' + n, bad == [], str(bad)[:300])


def guard(f):
'''), ("rt, rl, rh, rq]", "rt, rl, rh, rq, rz]")]:
    assert t.count(old) == 1, old
    t = t.replace(old, new)
f.write_bytes(t.encode())
