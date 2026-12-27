import hashlib,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import project_fde as k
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
for name in ('frozen/statistics_core.py','womdr/items18.py','womdr/seed_main.py','womdr/scoring.py','womdr/writers.py','womdr/joint_main.py','womdr/arms.py','womdr/endpoints.py','womdr/common.py','scorer/ego_scorer.py'):
    assert sha((t/'cl885_candidate_and_A/candidate/dev35'/name).read_bytes()) in json.loads(cm)['files'].values()
for s,h in k.END.items():
    pre='joint/' if s=='joint' else 'seed/'+s+'/'
    assert a['products'][pre+k.FILE]==dict(bytes=a['products'][pre+k.FILE]['bytes'],path=k.ROOT.as_posix()+'/'+pre+k.FILE,sha256=h)
    if s!='joint':
        assert a['products'][pre+'SEED_AGGREGATES.json']['sha256']==k.GATES[s]
        assert a['products'][pre+'SHA256SUMS.txt']['sha256']==k.PINS[s]
assert sha((p/'issued_20261206/FORMAL_RELEASE_SIGNING_PACKET.json').read_bytes())=='4dd8a3fbb629f3ef68dec1e2713d75ea765052ece82c333e47390e978dfe919b'
assert sha((t/'cl879_merged_amendment/SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md').read_bytes())==k.AMENDMENT
assert a['reader_exit']==0
def attempt(n,missing=False,broken='',tamper=None):
    data={};states={};pins={};ends={};seen=[]
    for s in k.END:
        seed=s!='joint'
        pre='seed/'+s+'/' if seed else 'joint/'
        cell=dict(point=-0.25,unit='mm',support=n)
        if seed:cell['se_mm']=0.5
        if n<=4:cell=dict(support=n,suppressed_small_cell=True)
        packet={q:cell.copy() for q in (k.ALL if seed else k.PAIRS)}
        if missing and seed:packet.pop('H_FDE')
        if not seed and broken:packet['W2_FDE'].update(broken)
        data[pre+k.FILE]=obj(packet)
        ends[s]=sha(data[pre+k.FILE])
        if seed:
            man=(ends[s]+'  '+pre+k.FILE+'\n'+k.GATES[s]+'  '+pre+'SEED_AGGREGATES.json\n').encode()
            pins[s]=sha(man)
            data[pre+'SHA256SUMS.txt']=man
            states[s]=dict(state='complete',products_sha256=pins[s])
    sp=sha(data.setdefault('run/STATUS.json',obj(dict(seeds=states))))
    if tamper is not None:data[list(data)[tamper]]+=b' '
    def read(name,h):
        assert name not in seen
        seen.append(name)
        k.need(sha(data[name])==h)
        return data[name]
    out=k.project(read,sp,pins,ends)['aggregates']
    assert len(seen)==8 and set(seen)==set(data)
    return out
x=attempt(6)
assert all(len(x[s])==5 and x[s]['W4_FDE']['se_mm']==0.5 for s in k.PINS)
assert all(set(r)=={'point','unit','support'} and r['point']==-0.25 for r in x['joint'].values())
assert all(row==dict(support=4,suppressed_small_cell=True) for s in attempt(4).values() for row in s.values())
assert attempt(6,True)['20261006']['H_FDE']=={'missing':True}
for case in [dict(n=6,tamper=i) for i in range(8)]+[dict(n=6,broken=b) for b in (
        dict(se_mm=0.),dict(point=True),dict(unit='m'),dict(support=7),dict(point=float('inf')))]+[dict(n=4,broken=dict(point=0))]:
    try:attempt(**case)
    except ValueError:continue
    raise AssertionError(case)
print('PC identities, 4 endpoints, 3 manifests, STATUS, 10 formal sources OK. Fixtures: seed/joint, suppression, missing OK. 14 negatives rejected.')
