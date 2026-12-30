"""Describe the exact recorded coverage. Does not re-execute or reclassify any property."""
from pathlib import Path
from collections import Counter
import re,hashlib
dest=Path(__file__).resolve().parent/'records/b3'
logs={}
for f in ['acceptance','draws','hands','worlds']:
    p=dest/(f+'.txt')
    lines=p.read_text('utf8').splitlines()
    print(f,'sha',hashlib.sha256(p.read_bytes()).hexdigest(),'last',lines[-1])
    logs[f]=lines
for line in logs['acceptance']:
    if line.startswith(('39 ordered donor ids','39 donor prior','39 201 support','40 order hash','47 negative omit','47 signed small','50 signed display case 2 observed value')):
        print(line)
def maxval(src,prefix):
    nums=[]
    for line in logs[src]:
        if line.startswith(prefix):
            hit=re.search(r' observed ([-+0-9.eE]+) expected ',line)
            if hit:nums.append(float(hit[1]))
    print(src,prefix,'recorded',len(nums),'max',max(nums,default=None))
for token in ['40 same-cloud scores','42 certificate mm','43 simulated gain','43 displacement mm','43 threshold and utility']:
    maxval('acceptance',token)
for token in ['46 B3 windows','46 B3 draws','49 B3 windows','49 B3 draws']:
    maxval('draws',token)
for token in ['47 direct loss','46 paired','49 paired','46 replaceable draws','49 replaceable draws','46 all draws','49 all draws']:
    maxval('worlds',token)
for line in logs['hands']:
    if line.startswith(('50 ','49 ')):print(line)
totals=Counter()
current=Counter()
for line in logs['worlds']:
    for term in ['48 point actions','48 common error identity','48 common menu and center','48 negative one common entry','48 pool own flag','48 selection flag','47 bound mm','46 negative one draw','49 negative one draw']:
        if line.startswith(term):
            totals[term]+=1;current[term]+=1
    if line.startswith('45 ') and re.match(r'45 \w+ 2026',line):
        print(line,'Q0 folds',current['48 point actions'],'Q1 folds',current['48 common error identity'],'Q1 checked windows',current['48 common menu and center'])
        current=Counter()
    elif line.startswith('45 ') or 'worlds certificates' in line:print(line)
print('raw coverage counters',dict(totals))

