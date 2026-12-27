"""Only local job descriptions and synthetic calls. No worker, host command or release."""
import copy, csv, json, sys
from pathlib import Path
from types import SimpleNamespace
from functools import lru_cache
import numpy as np

MT = Path(__file__).resolve().parent.parent
TOOLS = MT.parent / 'eval_4090_production_20261212/tools'
J = MT / 's07/prod_r1/jobs/checks_gpu1_s07'
R = MT / 'resource07'
sys.path[:0] = list(map(str, [R, MT/'s07/prod_r1/tools', TOOLS]))
import ledger_4090_s07_pc as admission
import judge07 as judge
import compare_ledgers as compare

gpu = 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8'
device = 'NVIDIA GeForce RTX 4090'
observed = []


def simulated(q, **kw):
    assert q == ['nvidia-smi','-i',gpu,'--query-gpu=index,uuid,name,memory.free',
                 '--format=csv,noheader,nounits']
    observed.append(q)
    return sample


admission.subprocess = SimpleNamespace(run=simulated)
with (R/'increment07.tsv').open(encoding='utf-8') as f:
    evidence = list(csv.DictReader(f,delimiter='\t'))[:7]
order = [line.split() for line in (J/'ORDER.txt').read_text().splitlines() if line.strip()]
pairs = [line.split() for line in (J/'PAIRS.txt').read_text().splitlines() if line.strip()]
assert len(order) == len(evidence) == 7 and {n for n,_ in order} == judge.NEED
assert [k for k,*_ in pairs] == ['K6b','K5','K6a','K7']
jobs, lines = {}, []
for (n,pin),e in zip(order,evidence):
    assert (n,pin) == (e['candidate_07'],e['job_sha256'])
    path = J/(n+'.json')
    assert json.loads(path.read_bytes())['purpose'] == 'check'
    job = jobs[n] = admission.load_job(path,pin)
    assert job['name'] == n and job['seed'] == 20261007 and job['checkpoint_sha256'] == judge.CK
    assert job['gpu_name'] == device and job['gpu_uuid'] == gpu and job['strict'] is False
    assert e['approved_increment_MiB'] == 'UNSET'
    peak = int(e['historical_06_sum_worker_peak_reserved_MiB'])
    # Synthetic boundary only. The offset is arbitrary and is never exported as a budget.
    need = peak + 1
    before = len(observed)
    assert not admission.card_free(job,None)[0]
    assert len(observed) == before
    for index,free,rc,allow in [(1,need,0,True),(1,need-1,0,False),(0,need,0,False),(1,need,1,False)]:
        sample = SimpleNamespace(returncode=rc,stdout=f'{index}, {gpu}, {device}, {free}\n')
        assert admission.card_free(job,need)[0] is allow
    assert len(observed) == before + 4
    count = 2915 if job['kind']=='originals' else 32
    r = dict(job=n,complete=True,missing=0,written=count,
             actions=8745 if count==2915 else 18832 if job['kind']=='ledger' else 0)
    if job['kind']=='future':
        r['future_pass'] = 32
    lines.extend(['RESULT '+json.dumps(r),'HEAD '+json.dumps(dict(job=n,device_name=device,
                  checkpoint_sha256=job['checkpoint_sha256'],strict=job['strict']))])
    print('PASS simulated admission',n,'workers',job['workers'],'historical06_reserved_sum_MiB',peak,
          'signed_increment=UNSET HOLD',pin)

# Only the two I/O providers are replaced. 32 synthetic counts sum to 18832.
def rows(name):
    j = jobs[name]
    counts = [3]*2915 if j['kind']=='originals' else [621]*17+[590]*14+[15]
    header = dict(model=dict(checkpoint_sha256=j['checkpoint_sha256']),ledger_jsonl_sha256='b'*64,
                  strict_determinism=j['strict'],order=j.get('order'),batch_size=j['batch'],
                  flags=dict(device_name=device))
    return header,[dict(window_id=f'w{i}',size=n) for i,n in enumerate(counts)]


@lru_cache(None)
def tensors(n):
    t = np.zeros((n,64,30,2),np.float32)
    p = np.zeros((n,64),np.float32)
    p[:,0] = 1
    occ = 0 if n==3 else min(n-1,31)
    nc = (n-1-occ)//occ if occ else 0
    keys = [(0,-1,-1)]*3 if n==3 else ([(0,-1,-1)]+[(1,s,-1) for s in range(1,occ+1)]+
             [(2,s,c) for s in range(1,occ+1) for c in range(nc)])
    assert len(keys)==n
    a,b,c = np.array(keys).T
    return dict(traj=t,probs=p,kept_ids=np.tile(np.arange(6),(n,1)),kept_traj=t[:,:6],
                top1=np.zeros(n,int),a_type=a,o_slot=b,i_index=c),dict(
                tensor_sha256=['c'*64]*n,slot_ids=list(range(occ+1)),cand_ids=list(range(nc)))


compare.rows_of = rows
compare.shard = lambda name,row: tensors(row['size'])
for label,mode,left,right in pairs:
    if mode == 'pair':
        c = compare.pair(left,right,label)
        assert c['all_equal'] and c['actions']==18832 and c['windows']==32
    else:
        assert mode=='originals' and right=='-' and label=='K7'
        c = compare.originals(left,label)
        assert len(c['comparisons'])==3 and all(x['bitwise_equal_actions']==2915 for x in c['comparisons'].values())
    lines.append('CMP '+json.dumps(c))
    print('PASS synthetic comparison',label,left,right,c['windows'],c.get('actions','3x2915'))
res,cmp = judge.parse('\n'.join(lines))
out,_ = judge.judge(res,cmp)
assert len(out)==5 and all(out.values())
for k in cmp:
    bad = copy.deepcopy(cmp)
    row = next(iter(bad[k]['comparisons'].values())) if k=='K7' else bad[k]
    row['max_xy_gap_m'] = 0.001001
    failed = [name for name,ok in judge.judge(res,bad)[0].items() if not ok]
    assert len(failed)==1 and failed[0].startswith(k[:2])
for n in res:
    bad = copy.deepcopy(res)
    bad[n]['checkpoint']='f'*64
    assert not all(judge.judge(bad,cmp)[0].values())
    if jobs[n]['kind']=='future':
        bad = copy.deepcopy(res)
        bad[n]['future_pass']=31
        assert not all(judge.judge(bad,cmp)[0].values())
print('PASS simulated K1 K5 K6 K7 K8, four over-limit, seven checkpoint and two future exceptions detected')
print('No actual 07 grant, resource reading, ledger, forward, input or launch. HOLD.')
