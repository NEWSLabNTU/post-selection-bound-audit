from pathlib import Path
p=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/rehearsal/watch_try42.py'); t=p.read_text('utf-8')
a="cores = lambda q: re.search(r'Cpus_allowed_list:\\s*(\\S+)', Path('/proc/%s/status' % q).read_text())[1]"
b="cores = lambda q: tuple(k for z in re.search(r'Cpus_allowed_list:\\s*(\\S+)', Path('/proc/%s/status' % q).read_text())[1].split(',') for k in range(int(z.split('-')[0]), int(z.split('-')[-1]) + 1))"
c="('9,10,12-14,19,20,23', ['9,10,12-14,19,20,23'])"; d="(EIGHT, [EIGHT])"
for x in (a,c): assert t.count(x)==1,x
t=t.replace(a,b).replace(c,d)
m="bind, = re.findall("; i=t.index('\n',t.index(m))+1
t=t[:i]+"EIGHT = (9, 10, 12, 13, 14, 19, 20, 23)                      # the owner's words of 12-24 10:49, core by core\nassert tuple(int(k) for k in bind.split()[2].split(',')) == EIGHT\n"+t[i:]
p.write_text(t,'utf-8',newline='\n'); print('ok')
