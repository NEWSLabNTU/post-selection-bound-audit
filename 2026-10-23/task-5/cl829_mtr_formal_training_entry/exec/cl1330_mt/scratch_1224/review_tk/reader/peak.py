import re,os
B='D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/'
for d in ('first_read_s_donor/records/stops47/','first_read_s_donor/records/site241/','first_read_two_kept/records/site/','first_read_two_kept/records/stops47/'):
    for f in sorted(os.listdir(B+d)):
        if not f.endswith('.txt'): continue
        for n,l in enumerate(open(B+d+f,encoding='utf-8',errors='replace'),1):
            m=[int(x) for x in re.findall(r'"peak_mb": ?(\d+)',l)]
            if m and max(m)>3000: print(f,n,l[:45].strip(),m)
t=open(B+'first_read_two_kept/code/fit29/native.py',encoding='utf-8').read().split('\n')
print('\n'.join(t[29:38]))
# claim of the table: which record holds W1
c=open(B+'first_read_two_kept/code/check_records42.py',encoding='utf-8').read().split('\n')
for i,l in enumerate(c,1):
    if "p[1]['W1'][at]" in l or "p, s = got.get('F_product')" in l: print(i,l.strip()[:150])
