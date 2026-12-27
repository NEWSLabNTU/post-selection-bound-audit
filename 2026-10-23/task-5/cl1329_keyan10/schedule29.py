"""HP07-a01, the Research 10 side of the 241 assignment. No guest invocation here."""
import hashlib,json,os,time,stat
from pathlib import Path
from copy import deepcopy
G=1<<30
RUN='HP07-a01'
AUTH='01a279ce-2ada-7b43-a86a-dfd5b1985e6f'
OWNER='aaa216b6e4dc8b6c129a557554d48b14fc43b9cf1c7a064c81ac0c8992d6a11d'
OFF='cb79ea61a8992450516029dbb4a0a6e56de596f2575812879d4b742a41e53d49'
def need(x):
    if not x:raise RuntimeError('HP07 assignment HOLD')
def wire(d):return json.dumps(d,sort_keys=True,allow_nan=False,separators=(',',':')).encode('ascii')
def sha(b):return hashlib.sha256(b).hexdigest()
def file_once(root,key,b):
    fd=os.open(root/key,os.O_CREAT|os.O_EXCL|os.O_RDWR|os.O_NOFOLLOW,0o400)
    try:
        need(os.write(fd,b)==len(b))
        os.fsync(fd)
        need(os.pread(fd,len(b)+1,0)==b and os.fstat(fd).st_nlink==1)
    finally:os.close(fd)
    d=os.open(root,os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW)
    try:os.fsync(d)
    finally:os.close(d)
    return sha(b)

def assemble(offer,authority,start,pid,observed,quota_prior):
    need(authority['run']==offer['run']==RUN and offer['authority']==AUTH)
    need(authority['boot']==offer['boot'] and authority['holder']==offer['holder'])
    need(authority['valid_from']<=start<authority['issue_by'])
    end=start+73*3600*10**9
    need(end<=authority['valid_until'])
    need(offer['full_run_planning_ns']==72*3600*10**9)
    costs=deepcopy(offer['costs'])
    costs['planned']['other_and_reserve']+=5*G
    for s in ('6','7','8'):costs['cpu'][s]['private_pages']+=G
    costs['gpu']['reserve']+=8*G
    for k in costs['extra']:costs['extra'][k]+=8*G
    keys=costs['extra'].keys()
    base=dict(offer['site_identity'])
    binaries=base.pop('binaries')
    gpu=base.pop('gpu_uuid')
    need(base.pop('gpu_index')==0)
    need(base['boot']==offer['boot'] and base['host']=='newslab-server-241' and base['uid']==1000090)
    base.update(authenticated=True,runtime_basis=authority['runtime'],domain_basis=authority['domain'],
        quota_basis=quota_prior,source_conflicts=authority['source_conflicts'])
    controls=authority['controls']
    need(all(v is True for v in controls.values()) and base['source_conflicts']==0)
    limits=dict(ram=dict(available=108*G,ancestor_residual=108*G),
        gpu=dict(free=27*G),disk={},process={s:dict(available=36*G,address_space=36*G,data_limit=36*G) for s in ('6','7','8')})
    site=dict(base,valid_from_ns=start,valid_until_ns=end,binaries=binaries,gpu_uuid=gpu,
        gpu_index=0,compute_pids=[],controls=controls,limits=limits,evidence=authority['evidence'])
    status=dict(observed_ns=observed['ts'],basis=sha(wire(observed)),
        valid_until_ns=min(start+600*10**9,authority['issue_by']),active_including_replacements=observed['k6'])
    plan=dict(base,assigned=RUN,order_resolved=True,exit_restricted=True,uninterrupted=True,
        start_ns=start,end_ns=end,full_run_ns=offer['full_run_planning_ns'],
        fd_room={k:512 for k in costs['fd_peak']},net={k:112*G for k in keys},
        concurrent={k:4*G for k in keys},k6_overlap_bytes=0,k6_status=status)
    alloc=dict(run=RUN,authority=AUTH,parent=pid,boot=base['boot'],owner=OWNER,pc_off=OFF,gpu=0,
        reserve_bytes=108*G,until_ns=end,exclude_k6_until='Registry.close')
    return site,plan,costs,alloc

def callbacks(root,k,site,plan,costs,allocation,common,offer,commitment,refresh):
    # Frozen scheduler state is independent of the projected bytes returned by the receiver.
    s,p,c,a,cm=deepcopy((site,plan,costs,allocation,common))
    need(all(sha(cm[x])==offer['common_sha256'][x] for x in cm))
    need(a['parent']==os.getpid() and a['authority']==AUTH and a['owner']==OWNER and a['pc_off']==OFF)
    need(a['reserve_bytes']==108*G and a['exclude_k6_until']=='Registry.close')
    need(k.FAILED_E9==offer['k6_originals'][0])
    stages=[]
    def authenticate(kind,x,y,z):
        if kind=='HP07-a01/MTR06-resource-clear':
            need(stages==[] and x==s['gpu_uuid'])
            need({key:sha(v) for key,v in y.items()}==z and all(y[key]==v for key,v in cm.items()))
            need(len(y)==8)
            rel=json.loads(y['release'])
            need(rel['common_clear']==offer['common_sha256'] and rel['scope']==RUN+'/resources-only')
            need(rel['terminal']=={t:z[t] for t in ('F_exit','C_exit','F_readback','C_readback')})
            need(rel['begin']==p['start_ns'] and rel['end']==p['end_ns'] and rel['boot']==s['boot'])
            need(rel['gpu']==x and rel['ruling']==offer['ruling'] and rel['mtr06_science']=='pending')
            s['evidence']['mtr_accept_release']=p['release_basis']=z['release']
        elif kind=='HP07_DISK':
            need(stages==['HP07-a01/MTR06-resource-clear','release'])
            need(x==sha(commitment) and y==commitment and z==a)
        elif kind=='K6_EXIT':
            need(stages[-1:] == ['order'] and x==offer['k6_originals'][1])
            need(y==p['k6_status'] and z=='Registry.close' and time.time_ns()<y['valid_until_ns'])
        else:raise ValueError(kind)
        stages.append(kind)
        return True
    def retain(raw):
        if stages[-1]=='HP07-a01/MTR06-resource-clear':
            need(sha(raw)==p['release_basis'])
            key='release'
        else:
            need(stages[-1]=='HP07_DISK')
            d=json.loads(raw)
            m=d['measurement']
            need(d['commitments_sha256']==sha(commitment) and m['boot']==s['boot'])
            for key in ('start_ns','end_ns','unreflected','site_net_caps'):
                need(d[key]==json.loads(commitment)[key])
            free=m['bavail']*m['fragment']-m['fragment']-sum(d['unreflected'].values())
            need(m['fsize_cap'] is None and min(free,*d['site_net_caps'].values())>=2*G)
            disk=dict(available=free,effective_quota=min(free,*d['site_net_caps'].values()))
            need(disk==d['disk'])
            s['limits']['disk']=disk
            p['quota_basis']=s['quota_basis']=sha(raw)
            key='quota'
        stages.append(key)
        return file_once(root,key,raw)
    def adjudicate(candidate):
        need(stages==['HP07-a01/MTR06-resource-clear','release','HP07_DISK','quota'])
        refresh()
        now=time.time_ns()
        need(p['start_ns']<=now<min(p['k6_status']['valid_until_ns'],p['end_ns']-p['full_run_ns']))
        need(p['k6_status']['active_including_replacements']==0 and os.getpid()==a['parent'])
        k.check_budget(dict(s,planned=c['planned'],cpu=c['cpu']),dict(p,extra=c['extra']),a['reserve_bytes'])
        left,right=k.registrar().project(s,p,c)
        right=wire(dict(json.loads(right),k6_status=p['k6_status']))
        expected=wire(dict(a,site=sha(left),schedule=sha(right),e9_exit=offer['k6_originals'][0]))
        need(candidate==expected)
        file_once(root,'site',left)
        file_once(root,'schedule',right)
        value=file_once(root,'order',expected)
        stages.append('order')
        return value
    return authenticate,retain,adjudicate
