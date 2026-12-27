from pathlib import Path
R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/records')


def made(old, new, *pairs):
    t = (R / old).read_text('utf-8')
    for a, b, *n in pairs:
        assert t.count(a) == (n or [1])[0], (old, t.count(a), a[:80])
        t = t.replace(a, b)
    (R / new).write_text(t, 'utf-8', newline='\n')


made('final24.sh', 'final25.sh',
 ("After final41.sh (before24). Usage: final24.sh <stream a|b|c|d|e|f|g|i|j|h>", "After final24.sh (before25). Usage: final25.sh <stream a|b|c|d|e|f|g|i|j|k|l|h>"),
 ('one unit24 "$Q/records/unit24.py" "$Q/code" "$S/final24/unit24"', 'one unit25 "$Q/records/unit25.py" "$Q/code" "$S/final25/unit25"'),
 ("$S/final24/", "$S/final25/", 12), ("state24", "state25", 8),
 ("g) for k in memory", 'k) for k in noF statekey digit; do one "state25_$k" "$Q/records/state25.py" "$Q" "$X" "$V" $k; done;;\n'
                       'l) for k in logline stages mount; do one "state25_$k" "$Q/records/state25.py" "$Q" "$X" "$V" $k; done;;\ng) for k in memory'))
