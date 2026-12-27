from pathlib import Path
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
s=(R/'site241/x02_start_b05.sh').read_text('utf-8')
for x,y in (('D=/home/thsxw/cl1341_first_read_b05','D=/mnt/evo/thsxw/cl1341_first_read_b07'),('cl1341b05','cl1341b07'),('-s b05','-s b07'),('60 windows: the final version. The entry','60 windows: the final version, with every asking for a label file counted. The entry')):
    assert x in s,x; s=s.replace(x,y)
(R/'site241/x02_start_b07.sh').write_text(s,'utf-8',newline='\n')
t=(R/'dress/chain241_r2.sh').read_text('utf-8')
def ch(a,b):
    global t
    assert t.count(a)==1,a[:60]; t=t.replace(a,b)
ch("# Supersedes chain241.sh (kept): the program notes how often a label file was asked for again; only seed41.py is another file than in the program whose look at the real\n",
   "# Supersedes chain241_r2.sh (kept): the program counts every asking for a label file and notes it at once; only seed41.py and labels41.py are other files than in the program whose look at the real\n")
ch("so that look is not repeated: the two code folders are compared instead.\n","so that look is not repeated: the two code folders are compared instead, and the text of known() and ready(), which did that look, letter by letter.\n")
ch("# Usage: chain241_r2.sh","# Usage: chain241_r3.sh")
ch('''[ "$d" = "Files $OLD/seed41.py and $CODE/seed41.py differ" ] || { say "more than seed41.py is other than in the program that looked at the bindings: $d"; exit 5; }
''','''[ "$d" = "Files $OLD/labels41.py and $CODE/labels41.py differ
Files $OLD/seed41.py and $CODE/seed41.py differ" ] || { say "more than two files are other than in the program that looked at the bindings: $d"; exit 5; }
part() { sed -n '/^    def known(self)/,/^    def scan(self, rows)/p' "$1/labels41.py" | tee /dev/stderr 2> "$H/part_$2.txt" | sha256sum | cut -c1-64; }
a=$(part "$OLD" old); b=$(part "$CODE" new)
[ "$a" = "$b" ] && [ "$(grep -c 'def known\\|def ready\\|def scan' part_new.txt)" = 3 ] || { say "known() or ready() is other than in the program that looked at the bindings"; exit 5; }
''')
ch('say "bindings: the same label source has seen them, $(head -1 "$K/known.txt")"','say "bindings: seen by the same known() and ready() $a, $(head -1 "$K/known.txt")"')
(R/'dress/chain241_r3.sh').write_text(t,'utf-8',newline='\n')
m=(R/'dress/make_w11.py').read_text('utf-8')
for a,b in (('Writes w11_place3_241.sh:','Writes w16_place4_241.sh:'),("'dress/w11_place3_241.sh'","'dress/w16_place4_241.sh'"),('cl1341_first_read_b06','cl1341_first_read_b07'),('N=/home/thsxw/mtr_womd_first_read_3; H=/home/thsxw/mtr_womd_label_free_3','N=/home/thsxw/mtr_womd_first_read_4; H=/home/thsxw/mtr_womd_label_free_4'),
 ('test -e $K/WAIT_CHAIN; ',''),('dac0e6edcc6cd4e4cf8e0afd7204970c3ba0e8fdb64fee1139a7ab7c3f93f708','6915eaf0dbde1425261c97088cd8d5d223a0cddd4215029c8c5492889184ce76'),('mtr_womd_label_free_3_spare','mtr_womd_label_free_4_spare'),("R / 'dress/chain241_r2.sh'","R / 'dress/chain241_r3.sh'")):
    assert m.count(a)==1,(a,m.count(a)); m=m.replace(a,b)
assert m.count('cl1341free3')==2; m=m.replace('cl1341free3','cl1341free4')
(R/'dress/make_w16.py').write_text(m,'utf-8',newline='\n')
