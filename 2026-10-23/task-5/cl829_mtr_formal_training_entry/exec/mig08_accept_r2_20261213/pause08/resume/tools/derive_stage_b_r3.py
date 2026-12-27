"""One-time: write build_stage_b_r3.py and test_build_stage_b_r2.py from the delivered files by exact, single replacements (each must match once).
usage: python -B derive_stage_b_r3.py"""
from pathlib import Path

T = Path(__file__).resolve().parent


def derive(src, dst, pairs):
    s = (T / src).read_text(encoding='utf-8')
    for a, b in pairs:
        if s.count(a) != 1:
            raise SystemExit('%s: %d matches for %r' % (src, s.count(a), a[:70]))
        s = s.replace(a, b)
    with open(T / dst, 'x', encoding='utf-8', newline='\n') as h:
        h.write(s)


derive('build_stage_b_r2.py', 'build_stage_b_r3.py', [
    ('"""supersedes build_stage_b.py (never run): facts R3.\n', '"""supersedes build_stage_b_r2.py (never used for a real start): the watcher starts in the tmux session mtr08_resume with its input left on the terminal,\nand the script reads back its process id and its first log line (CL1110 section 4, point 1).  Nothing else differs.\n'),
    ('usage: python -B build_stage_b_r2.py', 'usage: python -B build_stage_b_r3.py'),
    ('test ! -e $K/RELEASE_RESUME_AFTER_STOP_S08.json\n', '''test ! -e $K/RELEASE_RESUME_AFTER_STOP_S08.json
W=$R/mtr0708_resume
S=mtr08_resume
test ! -e $W/state_08_r2
if tmux has-session -t "=$S" 2>/dev/null; then echo SESSION_NAME_TAKEN; exit 5; fi
'''),
    ('''setsid nohup /usr/bin/python3 -I -S -B $P/tools/resume_after_stop_142.py --facts $P/facts/FACTS_S08_R3.json --facts-sha256 %s \\\\
  > $R/mtr0708_resume/watch_08_r2_stdout.txt 2>&1 < /dev/null &
sleep 90
tail -n 6 $R/mtr0708_resume/state_08_r2/watch.log | cut -c1-600
cat $R/mtr0708_resume/watch_08_r2_stdout.txt
''', '''tmux new-session -d -s $S "exec /usr/bin/python3 -I -S -B $P/tools/resume_after_stop_142.py --facts $P/facts/FACTS_S08_R3.json --facts-sha256 %s > $W/watch_08_r2_stdout.txt 2>&1"
sleep 10
echo "== read back: process id and first log line"
PID=$(tmux list-panes -t $S -F '#{pane_pid}')
echo "WATCHER_PID $PID"
tr '\\\\0' ' ' < /proc/$PID/cmdline; echo
L=$(head -n 1 $W/state_08_r2/watch.log)
echo "$L" | cut -c1-1500
echo "$L" | grep -q '"event": "RELEASED"'
echo "$L" | grep -q "\\\\"pid\\\\": $PID[,}]"
echo WATCHER_IN_TMUX_OK
sleep 80
tail -n 6 $W/state_08_r2/watch.log | cut -c1-600
cat $W/watch_08_r2_stdout.txt
'''),
])
derive('test_build_stage_b.py', 'test_build_stage_b_r2.py', [
    ('"""R8 of CL1103:', '"""supersedes test_build_stage_b.py: the builder r3, and its start line (tmux, input on the terminal).\nR8 of CL1103:'),
    ('usage: python -B test_build_stage_b.py', 'usage: python -B test_build_stage_b_r2.py'),
    ("'tools/build_stage_b_r2.py'", "'tools/build_stage_b_r3.py'"),
    ("        good = good and body['owner_words']", "        text = (d / 'out.sh').read_text(encoding='utf-8')\n        good = good and text.count('tmux new-session -d -s $S \"exec /usr/bin/python3') == 1 and 'setsid' not in text and '/dev/null &' not in text\n        good = good and body['owner_words']"),
])
