from pathlib import Path
R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/records')


def made(old, new, *pairs):
    t = (R / old).read_text('utf-8')
    for a, b, *n in pairs:
        assert t.count(a) == (n or [1])[0], (old, t.count(a), a[:80])
        t = t.replace(a, b)
    (R / new).write_text(t, 'utf-8', newline='\n')


made('edit25.py', 'edit25.py', ("        if fit(p):\n            x, folders, seen = fit(p)\n            break\n", "        y = fit(p)\n        if y:\n            x, folders, seen = y\n            break\n"))
made('merge24.py', 'merge25.py',
 ("Puts edit24 into code/. What was there (edit23), and the outputs of its last tests, is kept in records/before24. After merge23.py.\nUsage: merge24.py",
  "Puts edit25 into code/. What was there (edit24), and the outputs of its last tests, is kept in records/before25. After merge24.py.\nUsage: merge25.py"),
 ("'records/before24'", "'records/before25'"),
 ("'records/final41.sh', 'records/state23.py', 'records/hooks23.py', 'records/unit23.py'", "'records/make_draft41.txt', 'records/final24.sh', 'records/state24.py', 'records/unit24.py'"))
made('final24.sh', 'final25.sh',
 ("After final41.sh (before24). Usage: final24.sh <stream a|b|c|d|e|f|g|i|j|h>", "After final24.sh (before25). Usage: final25.sh <stream a|b|c|d|e|f|g|i|j|k|l|h>"),
 ('one unit24 "$Q/records/unit24.py" "$Q/code" "$S/final24/unit24"', 'one unit25 "$Q/records/unit25.py" "$Q/code" "$S/final25/unit25"'),
 ("$S/final24/", "$S/final25/", 11), ("state24", "state25", 8),
 ("g) for k in memory", 'k) for k in noF statekey digit; do one "state25_$k" "$Q/records/state25.py" "$Q" "$X" "$V" $k; done;;\n'
                       'l) for k in logline stages mount; do one "state25_$k" "$Q/records/state25.py" "$Q" "$X" "$V" $k; done;;\ng) for k in memory'))
