from pathlib import Path
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
# 1. the walk: only the night; no process is ended from outside
p=R/'rehearsal/watch_try42.py'; t=p.read_text('utf-8')
def cut(t,a,b):
    assert t.count(a)==1 and t.count(b)>=1,(t.count(a),a); i=t.index(a); return t[:i]+t[t.index(b,i):]
def put(t,a,b):
    assert t.count(a)==1,(t.count(a),a); return t.replace(a,b)
t=cut(t,"else:\n    check('check, prelabel'","print('checks=%d")
t=cut(t,"killed  parent and seed",'"""\nimport json') if t.count("killed  parent and seed")==1 else t
t=put(t," night|killed|orphan\n"," night\n")
t=put(t,"closing asks, accept on the last STATE; joint\n\"\"\"","closing asks, accept on the last STATE; joint\nNo process is ended from outside: 08 ends itself. The cases of a parent or a seed that is gone are in test_watch41.py, records/state25.py and state26.py.\"\"\"")
t=put(t,", killed={'seed_20261006': ['C_breaks:1']}, orphan={'seed_20261006': ['C_breaks:1']})",")")
t=cut(t,"def pids(name):","print('==', WHAT")
t=put(t,"import signal\n","")
p.write_text(t,'utf-8',newline='\n')
# 2. the package: with the text of the instruction
t=(R/'site241/pack_r3.py').read_text('utf-8')
t=put(t,"Supersedes pack_r2.py (kept): with watch/, which labels_try42.py reads the notes with. Usage: pack_r3.py","Supersedes pack_r3.py (kept): with the watch instruction, whose lines watch_try42.py gives. Usage: pack_r4.py")
t=put(t,"b = io.BytesIO()\n","files += [Q / 'WATCH_MTR_WOMD_FIRST_READ_20261224.md']\nb = io.BytesIO()\n")
(R/'site241/pack_r4.py').write_text(t,'utf-8',newline='\n')
# 3. the start, sent in the same script
s=(R/'site241/x02_start_b08.sh').read_text('utf-8')
i=s.index('cd "$D"\nmkdir probe'); s=s[i:].replace('cl1341b08','cl1341b09').replace('-s b08','-s b09')
s=put(s,"60 windows: the six cases that did not start in b07, because watch/look41.py was missing from its package; the program is the one of b07","60 windows: the watch instruction walked with its own line and its own two tools; the program is the one of b07 and b08")
a=s.index('export DRESS_PROTO'); b=s.index('uptime; date "+%F %T"; echo finished',a)
s=s[:a]+"one watch rehearsal/watch_try42.py $B WATCH_MTR_WOMD_FIRST_READ_20261224.md night\n"+s[b:]
s=put(s,"dies() { f=$1; shift; for k in \"$@\"; do one ${f}_$k records/$f.py . $B/generated.json $B $k; done; }\n","").replace('run() { for k in "$@"; do one $k rehearsal/run41.py $B $k; done; }\n','')
(R/'site241/x02_start_b09.sh').write_text(s,'utf-8',newline='\n')
