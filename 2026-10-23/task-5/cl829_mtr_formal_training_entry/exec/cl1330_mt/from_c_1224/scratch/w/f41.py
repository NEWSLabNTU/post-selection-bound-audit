from pathlib import Path
p = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/records/final41.sh')
t = p.read_text('utf-8')
for a, b in (("Usage: final41.sh <stream a|b|c>", "Usage: final41.sh <stream a|b|c|d|e|f>"),
 ("b) run plain no_C spent numbers expires judged archive;;\nc) run by_itself person review lasting refuse; one", "b) run plain no_C spent numbers;;\nd) run expires judged archive;;\nc) run by_itself person review;;\ne) run lasting refuse; one"),
 ("esac", """f) one programs "$Q/rehearsal/programs41.py" "$Q"
   for k in c_pass all_there product sealed; do one "state23_$k" "$Q/records/state23.py" "$Q" "$X" "$V" $k; done;;
g) for k in memory spare changed; do one "state23_$k" "$Q/records/state23.py" "$Q" "$X" "$V" $k; done
   one none23 "$Q/records/none23.py" "$S/final/none"; one run41_no_label_rows "$S/final/none/rehearsal/run41.py" "$V" plain;;
esac""")):
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
p.write_text(t.replace('a|b|c|d|e|f>', 'a|b|c|d|e|f|g>'), 'utf-8', newline='\n')
