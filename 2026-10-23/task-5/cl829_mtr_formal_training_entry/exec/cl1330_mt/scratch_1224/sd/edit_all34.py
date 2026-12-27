from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'all34.sh'
t = p.read_text('utf-8')
for a, b in (('printf \'%s\\n\' "o1 o1"', 'printf \'%s\\n\' "b1 b1" "o1 o1"'),
             ('tail -1)/root\n', 'tail -1)/root\nmkdir -p $N/sd/pair_$FRESH/plain/root; cp -r $run/admin $N/sd/pair_$FRESH/plain/root/\n'),
             ('"h h $run" | xargs -P 3', '"h h $run" "q q $run" | xargs -P 4')):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
