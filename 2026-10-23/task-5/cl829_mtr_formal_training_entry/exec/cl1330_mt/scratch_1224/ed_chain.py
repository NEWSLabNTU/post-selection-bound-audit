from pathlib import Path
p=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/dress/chain241_r2.sh'); t=p.read_text('utf-8')
a=t.index('for f in labels41.py'); b=t.index('say "bindings: seen by')
t=t[:a]+'''d=$(diff -rq "$OLD" "$CODE" | grep -v SUPERSEDED.txt)
[ "$d" = "Files $OLD/seed41.py and $CODE/seed41.py differ" ] || { say "more than seed41.py is other than in the program that looked at the bindings: $d"; exit 5; }
'''+t[b:]
t=t.replace('''the label source, labels41.py, is byte for byte the one whose look at the
# real bindings and past ended at 00:51 on 2026-12-24 (mtr_womd_label_free_2/known.txt), so that look is not repeated: the digest is compared instead.''','''only seed41.py is another file than in the program whose look at the real
# bindings and past ended at 00:51 on 2026-12-24 (mtr_womd_label_free_2/known.txt), so that look is not repeated: the two code folders are compared instead.''')
t=t.replace('seen by the same label source at 00:51"','the same label source has seen them, $(head -1 "$K/known.txt")"')
p.write_text(t,'utf-8',newline='\n')
