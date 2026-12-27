from pathlib import Path
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/site241')
t=(R/'pack.py').read_text('utf-8')
for a,b,n in (("Usage: pack.py <folder name on 241> <output script>","Supersedes pack.py (kept): the folder may lie on /mnt/evo, off the disk that S5 reads. Usage: pack_r2.py <whole folder path on 241> <output script>",1),
 ("D=/home/thsxw/%s\n","D=%s\n",1),("-B1G /home |",'-B1G "$(dirname "$D")" |',1),('echo "free on /home: $free GB"\n[ "$free" -ge 300 ]','echo "free there: $free GB"\n[ "$free" -ge 100 ]',1),
 ("('known241.py', 'make_free41.py', 'FACTS_1.json')","('known241_r2.py', 'make_free41.py', 'FACTS_1.json')",1)):
    assert t.count(a)==n,(a,t.count(a)); t=t.replace(a,b)
(R/'pack_r2.py').write_text(t,'utf-8',newline='\n')
s=(R/'x02_start_b05.sh').read_text('utf-8')
a=s.index('( one labels'); b=s.index('wait\n',a)
s=s[:a]+'''( run plain no_C C_again C_moved ) &
( run by_itself refuse person let_once ) &
( run F_moved F_again let_again ) &
'''+s[b:]
for x,y in (('D=/home/thsxw/cl1341_first_read_b05','D=/mnt/evo/thsxw/cl1341_first_read_b06'),('cl1341b05','cl1341b06'),('-s b05','-s b06'),('60 windows: the final version. The entry with the label source of the real read on made-up scenes, the fault cases, the cases of a process that dies','60 windows: every parent case once more with the final checks of rehearsal/run41.py; the program itself is the one of b05')):
    assert x in s,x; s=s.replace(x,y)
s=s.replace("export DRESS_PROTO=/home/thsxw/cl131/cl196_womd_stage0/compiled_proto/causal_labels_pb2.py\n",'')
(R/'x02_start_b06.sh').write_text(s,'utf-8',newline='\n'); print(s)
