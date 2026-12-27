"""Version 4 of rehearse_cl1058.py, driver only.  Reasons, from records/READ_C58_04_241.txt; no check and no program under test is changed.
1 rehearsals 01 and 04 ran at the same time and used the same tmux names; the names now carry the rehearsal's number (zb).
2 the older waiter of segment 1 writes no segment_start; fc waited for it until its time limit and sent the let-go step after the start step had completed.  It now waits for 'launch'.
3 za took the time of asking before the pause had been asked for; it is now the moment the pause takes the release file, as in rehearse_cl1038.py."""
from pathlib import Path
f = Path(__file__).resolve().parents[1] / 'code/cl1058_rehearsal/rehearse_cl1058.py'
t = f.read_bytes().decode()
for old, new in [
    ("exec(compile(text.split(cut)[0], ", "name = \"'c38%s_' % tag\"\nassert text.split(cut)[0].count(name) == 1\nexec(compile(text.split(cut)[0].replace(name, \"'c58_' + ROOT.parent.name[-2:] + '_%s_' % tag\"), "),
    ("wait(lambda: any(e['kind'] == 'segment_start' for e in S.events(s.r / 'waiter_s07')))", "assert wait(lambda: any(e['kind'] == 'launch' for e in S.events(s.r / 'waiter_s07')))"),
    ("    asked = time.time()\n    s.steps('08')\n", "    s.steps('08')\n"),
    ("    runs = s.runs()\n    names = [r['name'] for r in runs]\n    noise", "    runs = s.runs()\n    asked = datetime.datetime.fromisoformat(next(e for e in S.events(s.step_dir('08', 1)) if e['kind'] == 'moved_aside')['time']).timestamp()\n    names = [r['name'] for r in runs]\n    noise"),
]:
    assert t.count(old) == 1, old
    t = t.replace(old, new)
f.write_bytes(t.encode())
