from pathlib import Path
R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/records')


def made(old, new, *pairs):
    t = (R / old).read_text('utf-8')
    for a, b, *n in pairs:
        assert t.count(a) == (n or [1])[0], (old, t.count(a), a[:80])
        t = t.replace(a, b)
    (R / new).write_text(t, 'utf-8', newline='\n')


made('merge23.py', 'merge24.py',
 ('"""Puts edit23 into code/ and rehearsal/. What was there, and the outputs of its last tests, is kept in records/before23 (the full-size trial\na03 on 241 ran with that version). Usage: merge23.py',
  '"""Puts edit24 into code/. What was there (edit23), and the outputs of its last tests, is kept in records/before24. After merge23.py.\nUsage: merge24.py'),
 ("'records/before23'", "'records/before24'"),
 ("'records/check_draft41.txt'):", "'records/check_draft41.txt', 'records/final41.sh', 'records/state23.py', 'records/hooks23.py', 'records/unit23.py'):"),
)
made('unit23.py', 'unit24.py',
 ("Usage: unit23.py", "Since edit24 the hand-over is opened once as the joint step will: put aside here, the files are\nnot records; state24.py runs it. Usage: unit24.py"),
 ("right_put, right_sync, right_time = ", "seed41.opens = lambda x: None\nright_put, right_sync, right_time = "),
)
made('final41.sh', 'final24.sh',
 ("Usage: final41.sh <stream a|b|c|d|e|f|g|h>", "After final41.sh (before24). Usage: final24.sh <stream a|b|c|d|e|f|g|i|j|h>"),
 ('one unit23 "$Q/records/unit23.py" "$Q/code" "$S/final23/unit23"', 'one unit24 "$Q/records/unit24.py" "$Q/code" "$S/final24/unit24"'),
 ("$S/final23/", "$S/final24/", 9),
 ('"$Q/records/state23.py"', '"$Q/records/state24.py"', 2), ('"state23_$k"', '"state24_$k"', 2),
 ("g) for k in memory spare changed;", "i) for k in damaged journal gone; do one \"state24_$k\" \"$Q/records/state24.py\" \"$Q\" \"$X\" \"$V\" $k; done;;\n"
                                      "j) for k in noroot back noC; do one \"state24_$k\" \"$Q/records/state24.py\" \"$Q\" \"$X\" \"$V\" $k; done;;\ng) for k in memory spare changed;"),
)
