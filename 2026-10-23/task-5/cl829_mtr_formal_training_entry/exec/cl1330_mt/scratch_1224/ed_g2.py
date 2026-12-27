from pathlib import Path
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
p=R/'rehearsal/watch_try42.py'; t=p.read_text('utf-8')
a="[q.name for q in Path('/proc').glob('[0-9]*') if (q / 'stat').exists() and (q / 'stat').read_text().rsplit(')', 1)[1].split()[1] == str(who)]"; assert t.count(a)==1
p.write_text(t.replace(a,"Path('/proc/%s/task/%s/children' % (who, who)).read_text().split()"),'utf-8',newline='\n')
s=(R/'site241/x02_start_b10.sh').read_text('utf-8')
for a,b in (('cl1341b10','cl1341b11'),('-s b10','-s b11'),('taskset -pc 8-23 $$ > /dev/null      # S5 is bound to 0, 1 and 3','taskset -pc 9,10,12,13 $$ > /dev/null      # four of my eight cores (owner 12-24 10:49); the first line of the instruction must widen it to the eight'),
            ('both changed once more after b09; the program is the one of b07 and b08','as they are delivered, with the line about the cores and the new folder name; the program is the one of b07 and b08')):
    assert a in s,a; s=s.replace(a,b)
(R/'site241/x02_start_b11.sh').write_text(s,'utf-8',newline='\n')
l=(R/'../scratch_1224/z10_look_b10.sh').read_text('utf-8').replace('first_read_b10','first_read_b11'); l=l[:l.index('echo "== pass"')].replace("date '+%F %T'; uptime","taskset -pc 9,10,12,13,14,19,20,23 $$ > /dev/null; date '+%F %T'; uptime")
(R/'../scratch_1224/z11_look_b11.sh').write_text(l,'utf-8',newline='\n')
