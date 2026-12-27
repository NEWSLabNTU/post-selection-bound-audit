import hashlib,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import project_k2 as k
def sha(b):return hashlib.sha256(b).hexdigest()
def obj(v):return json.dumps(v).encode()
t=Path(__file__).resolve().parents[3]/'cl436_womd_reader_implementation/s12/records'
p=t/'cl436_formal_presign'
b=(p/'FORMAL_TERMINAL_241.json').read_bytes()
assert sha(b)==k.TERMINAL
a=json.loads(b)
assert a['run_state']['sha256']==k.STATUS and a['run_state']['path']==str(k.ROOT.as_posix())+'/run/STATUS.json'
assert all(a['phases'][s]['state']['products_sha256']==h and a['phases'][s]['state']['state']=='complete' for s,h in k.PINS.items())
assert sha((p/'issued_20261206/RELEASE.json').read_bytes())==k.RELEASE
cm=(p/'issued_20261206/CODE_MANIFEST.json').read_bytes()
assert sha(cm)=='c5b0a5cacfd94e18d1373f7d57d777783b05312c3140e1c4f0c87b9f39d25987'
for name in ('frozen/statistics_core.py','womdr/items18.py','womdr/seed_main.py','womdr/scoring.py','womdr/writers.py','womdr/joint_main.py'):
    assert sha((t/'cl885_candidate_and_A/candidate/dev35'/name).read_bytes()) in json.loads(cm)['files'].values()
data={};pins={};states={}
x,y,z=k.PINS
for s in k.PINS:
    st={key:dict(n=32,mean=3.,ci95=[2.,4.],median='excluded') for key in k.KEYS}
    if s==y:st=None
    if s==z:
        st.pop(k.KEYS[0])
        st[k.KEYS[1]]=dict(n=4,units=4,suppressed_small_cell=True,mean=999.)
        st[k.KEYS[2]]['ci95']=None
    base='seed/'+s+'/'
    name=base+'SEED_AGGREGATES.json'
    data[name]=obj(dict(seed=int(s),release=dict(release_sha256=k.RELEASE),gate={'pass':s!=y},items_1_8=st))
    man=(sha(data[name])+'  '+name+'\n').encode()
    data[base+'SHA256SUMS.txt']=man
    pins[s]=sha(man)
    states[s]=dict(state='complete',products_sha256=pins[s])
sp=sha(data.setdefault('run/STATUS.json',obj(dict(seeds=states))))
def read(name,pin):
    k.need(sha(data[name])==pin)
    return data[name]
r=k.project(read,sp,pins)['seeds']
assert len(set(k.KEYS))==14 and all(v==dict(n=32,mean=3.,ci95=[2.,4.],status='available') for v in r[x]['items_1_8'].values())
assert 'items_1_8' not in r[y] and '999' not in json.dumps(r[z])
assert [r[z]['items_1_8'][q]['status'] for q in k.KEYS[:3]]==['missing','suppressed','unavailable']
for name in data:
    data[name]+=b' '
    try:k.project(read,sp,pins)
    except ValueError:pass
    else:raise AssertionError()
    data[name]=data[name][:-1]
print('PC admin identity, 6 code files, 14 fields, gate, missing, suppressed, unavailable, 7 digest negatives PASS')
