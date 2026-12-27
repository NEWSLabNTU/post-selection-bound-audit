from pathlib import Path
R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/records')


def made(old, new, *pairs):
    t = (R / old).read_text('utf-8')
    for a, b, *n in pairs:
        assert t.count(a) == (n or [1])[0], (old, t.count(a), a[:80])
        t = t.replace(a, b)
    (R / new).write_text(t, 'utf-8', newline='\n')


made('before24/final41.sh', 'final24.sh',
 ("Usage: final41.sh <stream a|b|c|d|e|f|g|h>", "After final41.sh (before24). Usage: final24.sh <stream a|b|c|d|e|f|g|i|j|h>"),
 ('one unit23 "$Q/records/unit23.py" "$Q/code" "$S/final23/unit23"', 'one unit24 "$Q/records/unit24.py" "$Q/code" "$S/final24/unit24"'),
 ("$S/final23/", "$S/final24/", 12),
 ('"$Q/records/state23.py"', '"$Q/records/state24.py"', 2), ('"state23_$k"', '"state24_$k"', 2),
 ("g) for k in memory spare changed;", "i) for k in damaged journal gone; do one \"state24_$k\" \"$Q/records/state24.py\" \"$Q\" \"$X\" \"$V\" $k; done;;\n"
                                      "j) for k in noroot back noC; do one \"state24_$k\" \"$Q/records/state24.py\" \"$Q\" \"$X\" \"$V\" $k; done;;\ng) for k in memory spare changed;"),
)
