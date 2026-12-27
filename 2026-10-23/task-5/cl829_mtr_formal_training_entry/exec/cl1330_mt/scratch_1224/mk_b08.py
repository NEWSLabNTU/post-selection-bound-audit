from pathlib import Path
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
t=(R/'site241/pack_r2.py').read_text('utf-8')
def sub(t,*pairs):
    for a,b in pairs:
        assert t.count(a)==1,(t.count(a),a[:70]); t=t.replace(a,b)
    return t
t=sub(t,("Supersedes pack.py (kept): the folder may lie on /mnt/evo, off the disk that S5 reads. Usage: pack_r2.py","Supersedes pack_r2.py (kept): with watch/, which labels_try42.py reads the notes with. Usage: pack_r3.py"),
 ("b = io.BytesIO()\n","files += [Q / 'watch' / x for x in ('look41.py', 'answer41.py')]\nb = io.BytesIO()\n"))
(R/'site241/pack_r3.py').write_text(t,'utf-8',newline='\n')
s=(R/'site241/x02_start_b07.sh').read_text('utf-8')
a=s.index('( run plain no_C C_again;'); b=s.index('wait\n',a); s=s[:a]+s[b:]
s=s.replace('cl1341_first_read_b07','cl1341_first_read_b08').replace('cl1341b07','cl1341b08').replace('-s b07','-s b08')
s=sub(s,('60 windows: the final version, with every asking for a label file counted. The entry with the label source of the real read on made-up scenes, the fault cases, the cases of a process that dies','60 windows: the six cases that did not start in b07, because watch/look41.py was missing from its package; the program is the one of b07'))
(R/'site241/x02_start_b08.sh').write_text(s,'utf-8',newline='\n')
c=(R/'dress/chain241_r3.sh').read_text('utf-8')
c=sub(c,("<folder of the 60-window run of the same program>","<folder of the 60-window run of the same program> <folder of the cases that did not start there>"),
 ("H=$1; PIN=$2; CODE=$3; B=$4; OLD=$5; K=$6\n","H=$1; PIN=$2; CODE=$3; B=$4; C=$5; OLD=$6; K=$7\n"),
 ('until [ -e "$B/probe/FINISHED" ]; do sleep 5; done\n','until [ -e "$B/probe/FINISHED" ] && [ -e "$C/probe/FINISHED" ]; do sleep 5; done\n'),
 ('''[ "$(grep -c ' rc 0 ' "$B/probe/console.txt")" = "$(grep -c ' rc ' "$B/probe/console.txt")" ] || { say "a case of the 60-window run failed"; exit 7; }
''','''diff -rq "$B/code" "$CODE" && diff -rq "$C/code" "$CODE" || { say "the 60-window runs were made with another program"; exit 7; }
[ "$(grep -c ' rc 0 ' "$C/probe/console.txt")" = "$(grep -c ' rc ' "$C/probe/console.txt")" ] || { say "a case of the 60-window run failed"; exit 7; }
for n in $(grep ' rc ' "$B/probe/console.txt" | grep -v ' rc 0 ' | cut -d' ' -f1); do
  grep -q "^$n rc 0 " "$C/probe/console.txt" || { say "a case of the 60-window run failed: $n"; exit 7; }
done
say "60 windows: $(cat "$B/probe/console.txt" "$C/probe/console.txt" | grep ' rc 0 ' | cut -d' ' -f1 | sort -u | wc -l) cases with rc 0, none without"
'''))
(R/'dress/chain241_r3.sh').write_text(c,'utf-8',newline='\n')
m=(R/'dress/make_w16.py').read_text('utf-8')
m=sub(m,("B=/mnt/evo/thsxw/cl1341_first_read_b07; ","B=/mnt/evo/thsxw/cl1341_first_read_b07; C=/mnt/evo/thsxw/cl1341_first_read_b08; "),("$H $R $N/code $B $O/code $K","$H $R $N/code $B $C $O/code $K"))
(R/'dress/make_w16.py').write_text(m,'utf-8',newline='\n')
