from pathlib import Path
p=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/dress/chain241_r3.sh'); t=p.read_text('utf-8')
a='''"$1/labels41.py" | tee /dev/stderr 2> "$H/part_$2.txt" | sha256sum | cut -c1-64; }'''; assert t.count(a)==1
t=t.replace(a,'''"$1/labels41.py" > "part_$2.txt"; sha256sum < "part_$2.txt" | cut -c1-64; }'''); p.write_text(t,'utf-8',newline='\n')
