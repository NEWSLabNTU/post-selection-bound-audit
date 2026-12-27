"""Version 2 of rehearse_cl1055.py, driver only.  Reason (rehearsal 01): the re-arm script itself sleeps 5 s after starting its step, and the stand-in segment 1 ran 5 s,
so in ra, rd and rn the segment was over before the driver raised the other user's memory.  Segment 1 now runs 14 s (rn: 24 s).  At the end every scene's card is
freed, so that a waiter left by a scene that raised runs its stand-ins and ends.  No check and no program under test is changed."""
from pathlib import Path
f = Path(__file__).resolve().parents[1] / 'code/cl1055_rehearsal/rehearse_cl1055.py'
t = f.read_bytes().decode()
for old, new in [("    s = Guest('ra')\n", "    s = Guest('ra', s06_reference_xy30=14)\n"), ("    s = Guest('rd')\n", "    s = Guest('rd', s06_reference_xy30=14)\n"),
                 ("Guest('rn', fail=dict(s06_reference_xy30='oom'))", "Guest('rn', fail=dict(s06_reference_xy30='oom'), s06_reference_xy30=24)"),
                 ("    s = Guest('rh')\n", "    s = Guest('rh', s06_full_actions=14)\n"),
                 ("    except BaseException as error:\n        check('scenario_raised_'", "    except BaseException as error:\n        swap(ROOT / f.__name__ / 'others.txt', b'')\n        check('scenario_raised_'")]:
    assert t.count(old) == 1, old
    t = t.replace(old, new)
f.write_bytes(t.encode())
