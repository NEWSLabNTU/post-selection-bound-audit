"""PC-only administrative receipt check. Never opens a site file or invokes a job.
The original authorized issuer must supply independently authenticated evidence:
one fresh issue number, original file SHA and canonical administrative projection SHA
per slot, zero exit for the producing job/comparison, and the actual program digest.
Only projected fields below enter this interface. No window IDs or scored rows.
reserve_once must atomically claim FINAL reception for this issue under the original lock.
It is not a replacement for the original pre-issue reservation of jobs and comparisons.
"""
import hashlib
import json
import re
from pathlib import Path

D = Path(__file__).resolve().parent
T = D.parents[3]
PIN = '89ceb92561d201e332fb3883c6d28591aa912344ad7044c82f0b0a452d9f1c97'
ROLE = 'ledger_4090_s07_pc.py'
TAGS = {'alone_vs_first_in_natural_batch','alone_vs_last_in_batch','first_vs_last_in_batch'}
sha = lambda b: hashlib.sha256(b).hexdigest()


def require(ok):
    if not ok:
        raise ValueError('07 administrative evidence mismatch')


def valid(h):
    return isinstance(h,str) and re.fullmatch('[0-9a-f]{64}',h) is not None


def projection_sha(value):
    return sha(json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode())


def roles():
    raw = (D/'ROLES07.sha256').read_bytes()
    require(sha(raw)==PIN)
    rows = [line.split('  ',1) for line in raw.decode().splitlines()]
    pins = [x[0] for x in rows]
    def local(i):
        data = (T/rows[i][1]).read_bytes()
        require(sha(data)==pins[i])
        return data
    w = json.loads(local(1))
    cfg = json.loads(local(3))
    for i in (0,2,13,14,15,16,17):
        local(i)
    jobs = {}
    for i,line in enumerate(local(4).decode().splitlines(),6):
        n,h = line.split()
        job = json.loads(local(i))
        require(h==pins[i] and n==job['name'] and n not in jobs and job['purpose']=='check')
        jobs[n] = (h,job)
    pairs = {}
    for line in local(5).decode().splitlines():
        k,kind,x,y = line.split()
        require(k not in pairs)
        pairs[k] = (kind,x,y)
    require(len(jobs)==7 and len(pairs)==4)
    return jobs,pairs,w,cfg,pins


def exact(d,keys):
    require(type(d) is dict and set(d)==set(keys.split()))


def accept(issue, records, reserve_once):
    """Receive the complete original issue only. Return identity status, never a scientific verdict."""
    jobs,pairs,w,cfg,pins = roles()
    expected = {(kind,n) for n in jobs for kind in ('RESULT','HEAD')} | {('CMP',k) for k in pairs}
    number = issue['number']
    require(type(number) is str and number.strip() and issue['roles_sha256']==PIN)
    require(set(issue['attested'])==expected)
    require(reserve_once(number) is True)
    seen = {}
    for ticket,kind,name,raw_sha,d in records:
        key = (kind,name)
        require(ticket==number and key in expected and key not in seen and valid(raw_sha))
        auth = issue['attested'][key]
        require(auth['issue']==number and auth['file_sha256']==raw_sha and
                auth['projection_sha256']==projection_sha(d) and type(auth['exit']) is int and auth['exit']==0)
        require(auth['program_sha256']==pins[13 if kind=='CMP' else 0])
        seen[key]=(raw_sha,d)
    require(set(seen)==expected)
    ledgers = {}
    for n,(job_sha,j) in jobs.items():
        _,r = seen['RESULT',n]
        hdr,h = seen['HEAD',n]
        exact(r,'job job_sha256 program_sha256 complete header_sha256 ledger_jsonl_sha256 kept_from_before labels_read')
        exact(h,'job_sha256 scientific_ledger ledger_jsonl_sha256 cache_header_sha256 kind packing batch_size order strict_determinism flags model code')
        require(r['job']==n and r['job_sha256']==h['job_sha256']==job_sha and r['program_sha256']==pins[0])
        require(r['complete'] is True and r['labels_read'] is False and r['kept_from_before']==0)
        require(r['header_sha256']==hdr and h['scientific_ledger'] is False and h['code']=={ROLE:pins[0]})
        require(h['cache_header_sha256']==j['windows_jsonl_sha256'] and h['kind']==j['kind']
                and h['packing']==j['packing'] and h['batch_size']==j['batch'] and h['order']==j.get('order')
                and h['strict_determinism'] is j['strict'])
        require(valid(h['ledger_jsonl_sha256']) and h['ledger_jsonl_sha256']==r['ledger_jsonl_sha256'])
        ledgers[n]=h['ledger_jsonl_sha256']
        require(h['flags']==dict(mode='real',device_name=j['gpu_name'],matmul_precision='highest',
                                 deterministic_algorithms=j['strict'],cudnn_benchmark=False))
        model = h['model']
        exact(model,'seed checkpoint_sha256 checkpoint_epoch run_id weights_spec_sha256 formal_config_sha256 a1_eval_config_sha256 intention_points_sha256 required_process_env torch')
        require(model['seed']==j['seed']==20261007 and model['checkpoint_sha256']==w['weights_sha256']==j['checkpoint_sha256'])
        require(model['checkpoint_epoch']==w['epoch']==40 and model['run_id']==w['run_id'])
        require(model['weights_spec_sha256']==pins[1] and model['a1_eval_config_sha256']==pins[2])
        require(model['formal_config_sha256']==pins[3]==j['formal_config_sha256'] and
                model['intention_points_sha256']==cfg['mtr']['anchors']['sha256'])
        require(model['required_process_env']==cfg['fields']['required_process_env']['value']
                and model['required_process_env']['CUDA_VISIBLE_DEVICES']==j['gpu_uuid']
                and model['torch']=='2.11.0+cu128')
    for k,(kind,x,y) in pairs.items():
        _,c=seen['CMP',k]
        require(c['pair']==k and c['comparable'] is True)
        if kind=='pair':
            exact(c,'pair comparable a b')
            for side,n in (('a',x),('b',y)):
                j=jobs[n][1]
                require(c[side]==dict(dir=j['out'],ledger=ledgers[n],strict=j['strict'],order=j['order'],
                                      batch=j['batch'],device=j['gpu_name']))
        else:
            exact(c,'pair comparable ledger strict comparison_tags')
            require(k=='K7' and c['ledger']==ledgers[x] and c['strict'] is jobs[x][1]['strict'] and
                    len(c['comparison_tags'])==3 and set(c['comparison_tags'])==TAGS)
    return dict(issue=number,jobs=len(jobs),comparisons=len(pairs),identity_only=True)
