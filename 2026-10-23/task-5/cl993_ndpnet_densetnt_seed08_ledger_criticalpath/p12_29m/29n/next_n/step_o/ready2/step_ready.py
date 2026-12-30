"""PC administrative bindings and command-index roles, no rerun of a prior scan."""
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent
T=D.parents[5]
def eq(k,v,w):
    print(k,'observed',v,'expected',w,flush=True)
    if type(v)!=type(w) or v!=w:raise ValueError(k)
pins=json.loads((D/'originals.json').read_bytes())
def read(k):return (T/pins[k][0]).read_bytes()
for d,c in [('DOC','RC'),('C6574','C6575'),('C6340','C6341')]:
    rows=read(c).decode('utf-8-sig').splitlines()
    eq(c+' last',rows[-1],'RESULT: PASS')
    eq(c+' filled',rows[1]=='draft sha256 after fill: '+pins[d][1],True)
for k,(p,h) in pins.items():
    eq(k,hashlib.sha256(read(k)).hexdigest()==h,True)
prev=read('STOP').decode()
eq('prior sole conflict','REFUSE C67 commands.json has newer siblings:' in prev and
    'SUMMARY bound=95 refusals=1' in prev and 'exit observed=1 expected=0' in prev,True)
admin=json.loads(read('C6639'))['m'][0]['text']
sw=json.loads(read('F84').splitlines()[0])
eq('install disposition',(sw['key']['sequence'],sw['wrapper_exit'],sw['actual_exit'],sw['state'],sw['control']),
   (1,0,0,'SOFTWARE_READ_BACK',False))
eq('received administrative correlation',all(s in admin for s in [sw['key']['attempt'],sw['key']['domain'],
     sw['state'],sw['start'][11:19],sw['end'][11:19],'已交还']),True)
base=json.loads(read('F67'))
eq('template names',sorted(base),['runner','start','writer'])
eq('template bodies',all(type(v) is str and v for v in base.values()),True)
timeline=[]
for k,lo,hi in [(68,1,22),(69,23,46),(70,47,56),(71,57,78),(72,79,92),(89,93,108)]:
    part=json.loads(read('F'+str(k)))
    eq('C%d segment not map'%k,type(part) is list and all(type(r) is list and len(r)==2 and
        type(r[0]) is int and type(r[1]) is str for r in part),True)
    eq('C%d ordered'%k,[r[0] for r in part],list(range(lo,hi+1)))
    eq('C%d requires common definitions'%k,all(any('{'+p+'}' in s for n,s in part) for p in ('writer','runner')),True)
    timeline.extend(n for n,s in part)
eq('sequence length, unique, complete',(len(timeline),len(set(timeline)),timeline==list(range(1,109))),(108,108,True))
for k,needle in [('F63',"shell=read('records/commands.json')"),('F63',"range(1,5)"),
   ('F65',"ops=read('records/commands5.json')"),('F92',"ops=read('records/commands6.json')")]:
    eq('source '+k+' '+needle,needle in read(k).decode(),True)
print('STEP ZERO AND SEPARATE ROLES PASS')
