"""Local audit of named public admin receipts. No terminal tables, live requests or data access."""
from pathlib import Path
import csv, hashlib, json, re
ROOT = Path(__file__).resolve().parents[1]
WF = ROOT/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/split'
E = ROOT/'cl999_heldout_protected_build_prep/exec_build'
EN = ROOT/'cl965_heldout7b_apply_entry/exec2'
N = ROOT/'cl1330_keyan10/ndp/s5_staged/code'
L = ROOT/'cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod'
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def log(n,host):
    base = 'cl471_wayformer_training/remote/ssh142_log' if host==142 else 'cl131_post_seed2_tools/phase_b/ssh_log'
    network = '10.2.15.' if host==142 else '10.4.42.'
    p = ROOT/base/(str(n)+'_'+network+str(host))
    m = json.loads((p/'meta.json').read_bytes())
    assert m['n']==n and m['host']==network+str(host) and m['rc']==0
    assert m['stdout_sha256']==digest(p/'stdout.txt')
    assert m['stderr_sha256']==digest(p/'stderr.txt')
    return (p/'stdout.txt').read_text(encoding='utf8').splitlines()
def one(rows,tag):
    a, = [s[len(tag):] for s in rows if s.startswith(tag)]
    return a

rows = list(csv.DictReader((WF/'bindings.tsv').read_text(encoding='utf8').splitlines(),delimiter='\t'))
assert len(rows)==48
for r in rows:
    p = (ROOT/r['t5_relative']).resolve()
    assert ROOT in p.parents and p.is_file() and digest(p)==r['sha256']
print('WF nuPlan preparation references matched',len(rows),'not an authorization or launch')
grid = json.loads((EN/'anchor_grid_v1.json').read_bytes())
for k,name in [('source','enumerate_dev_anchors.py'),('config','task_B_config.json')]:
    assert grid['task_b_'+k+'_sha256']==digest(E/'originals'/name)
assert [grid[k] for k in ('anchor_frame_index','eligibility_frames','score_frames')]==[20,51,30]
p=log(6281,243)
a=json.loads(p[23])
assert a['identity_sha256']==one(p,'coverage_identity_sha256 ')=='5446e1797a46957934186659670aeba45cef8e6c184bb8a1b9d6d3c8c8fc7346'
assert [a[k] for k in ('recordings','shards','keys')]==[243,2430,4817]
c=json.loads(p[31])
assert c['ordered_equal'] and c['expected_rows']==c['observed_rows']==a['keys']
assert all(c[k]==0 for k in ('missing','unexpected','expected_duplicates','observed_duplicates'))
q,=[json.loads(s) for s in log(6366,241) if s.startswith('{"bit_differences"')]
assert q['bit_differences']==q['partial_excluded']==q['source_eligibility_failed']==0
assert q['mask_checked']==q['qualified']==a['keys'] and q['mask_bits_checked']==30*a['keys']
print('Historical independent enumeration',a['keys'],a['identity_sha256'],'prior eligibility',q['qualified'],q['mask_bits_checked'])
for line in log(10436,241):
    if line.startswith('disk '):
        row=json.loads(line[5:])
        print('241',row['path'],'available bytes',row['available_bytes'])
rows=log(3258,142)
for i,seed in enumerate(('06','07','08')):
    part='\n'.join(rows).split('attempt=cl829-mtr-nuplan-s202610'+seed+'-')[1].split('\nattempt=')[0].splitlines()
    pairs=[(int(ep),int(step)) for ep,step in re.findall(r'^epoch=(\d+) step=(\d+) .* pair=1$','\n'.join(part),re.M)]
    n=len(pairs)
    assert pairs==[(j,2758*j) for j in range(1,n+1)]
    if seed!='08':
        end=json.loads(one(part,'end '))
        assert n==40==end['completed_epochs'] and end['terminal_state']=='finished'
        assert json.loads(one(part,'terminal '))['rc']==0
    else:
        assert n==16 and 'training_bound_live=1' in part and 'terminal absent' in part
    print('MTR nuPlan',seed,'paired epochs',n,'finished' if n==40 else 'training')
dt=json.loads(one(log(10434,241),'T1_ADMIN_STATUS '))
assert dt['attempt']=='DenseTNT-CL1330-T1-a01' and dt['state']=='active' and dt['pid']==2704514 and dt['tick']==44988465
print('DenseTNT administrative markers only',dt['done'])
basis=N/'retained107/GROUPS_CL1318.tsv'
assert digest(basis)=='55a7608372c08aaafd3dfcb8ab2c4556d967dab8472f8a1381c1bdca521b1952'
g=[]
for x,s,j,a,k,b,q,e in csv.reader(basis.read_text(encoding='utf8').splitlines()[1:],delimiter='\t'):
    g.append([int(j),a,int(k),int(b)])
assert len(g)==107
g.sort(key=lambda x:(x[0] or 20,x[3],x[1],x[2]))
d0,t0=map(json.loads,log(10432,241))
d,t=map(json.loads,log(10435,241))
assert not d['exits'] and d['context']==d0['context']==t0['context']==t['context']
complete=0
for w in '123':
    prev,cur=[f['processes'][w] for f in (t0,t)]
    assert all(prev[x]==cur[x] for x in ('pid','ppid','tick'))
    cpu=(cur['cpu_ticks']-prev['cpu_ticks'])/t['hz']
    assert cpu>0
    group=d['latest'][w]['group']
    earlier=[r for r in g if r[0]==int(w)].index(group)
    complete+=earlier
    print('NDPNet j'+w,group,'predecessors',earlier,'delta CPU seconds',cpu)
print('In-process lower bound only',complete,'of',len(g))
f=L/'phaseC08_0951.out'
assert digest(f)=='440d301318a30e49117fbb1d6d6ef96833aa35dc015704e2e518b17fe3f9fde4'
w,a=map(int,one(f.read_text(encoding='utf8').splitlines(),'COUNT certificate ').split())
print('MTR WOMD 08 C',w,'of 5858',a,'of 3150786',round(a/3150786*100,2),'%')
