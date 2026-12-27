from pathlib import Path
p=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/records/final26.sh'); t=p.read_text('utf-8')
a='mkdir -p "$O" "$T"  '
assert t.count(a)==1
t=t.replace(a,'C="$S/final26_c$FRESH"; mkdir -p "$O" "$T" "$C"  ')
for x in ('$T/g13','$T/g8','$T/release','$T/real_free','$T/free_pass','$T/free_stop','$T/direct_$$','$T/decision_$$'):
    n=t.count(x); assert n>=1,(x,n); t=t.replace(x,x.replace('$T','$C'))
t=t.replace('mkdir -p "$T/store" "$C/release"','mkdir -p "$T/store" "$C/release"')
a='e2) run refuse;'
assert t.count(a)==1
t=t.replace(a,'e2) run refuse let_once;').replace('c1) run by_itself person;;','c1) run by_itself person F_moved;;')
a='m) for k in $2;'
t=t.replace(a,'p) one small27 "$R/records/small27.py" "$R/code" "$T/small"; one test_watch41 "$R/watch/test_watch41.py" "$V" "$T/watch";;\n'+a)
p.write_text(t,'utf-8',newline='\n')
