"""PC receipt only. No SSH, archive path, unsealing, launch or resubmission."""
import json, base64, re, statistics, math, hashlib, csv, sys
from pathlib import Path
def need(ok):
    if not ok: raise ValueError("HOLD original submission")
def sha(b): return hashlib.sha256(b).hexdigest()
def obj(p): return json.loads(p.read_bytes())
def integer(x): return type(x)==int and x>=0
def run(local,roots):
    verify_resume(local)
    t=obj(local/'terminal.json')
    d=Path(t['ssh'])
    need(d.parent.resolve()==(local.parents[1]/'cl471_wayformer_training/remote/ssh142_log').resolve())
    need(re.fullmatch(r'\d+_10\.2\.15\.142',d.name))
    meta=(d/'meta.json').read_bytes()
    need(meta==(local/('receipt_'+d.name.split('_')[0]+'.json')).read_bytes())
    m=json.loads(meta)
    b=(d/'stdout.txt').read_bytes()
    need(m['rc']==0 and sha(b)==m['stdout_sha256'] and m['request_sha256']==sha((local/'collect.sh').read_bytes()))
    st=obj(local/'WF-T-CL1307-a01.STARTED.json')
    lines=b.decode().splitlines()
    need(st['submit_count']==1 and lines[1].split()[0]==st['intent_sha256'])
    need(lines[2]=='989273 dead=1 rc=0' and lines[4]=='SUBMIT_PID 989278')
    need(t['exit']==lines[5] and t['exit'].startswith('RAW_EXIT 0 ') and t['end']==lines[-3] and t['end'].startswith('OUTER_END '))
    a=(local/'administrative.json').read_bytes()
    pub=(local/'public.json').read_bytes()
    need(t['administrative']==sha(a)==lines[-2].split()[0] and a==(lines[-1]+'\n').encode())
    need(t['public']==sha(pub) and lines[6]==f'PUBLIC_SHA256 {sha(pub)} {len(pub)}')
    need(pub==b''.join(base64.b64decode(s[7:],validate=True) for s in lines if s.startswith('PUBLIC ')))
    r=json.loads(a)
    need(r['run']=='WF-T-CL1307-a01' and r['pid']==st['pid']==989278 and r['readback'] is False)
    need(r['manifest']=='002c3dea833534c5d8fba6f27f139d164ae19cd35a387f2eb816cbc5801d5dfe')
    need(r['owner_record']=='ce1fa2612da7d71aec23c53dd66a60a74e130cb6da9ff1d099d862122fc5da1c')
    v=json.loads(pub)
    need(set(v)=={'counts','v0','sha256'} and r['artifact_sha256']==v['sha256'])
    files=v['sha256']
    names=['RECORDS.npz','GATE_VALUES.json']
    need(set(files)==set(names+['SEALED_SHA256SUMS.txt']) and all(re.fullmatch('[a-f0-9]{64}',h)for h in files.values()))
    need(sha(''.join(files[n]+'  '+n+'\n' for n in names).encode())==files['SEALED_SHA256SUMS.txt'])
    rows=list(csv.DictReader(roots.read_text('utf-8-sig').splitlines(),delimiter='\t'))
    need(len(rows)==len(v['counts'])==100)
    fields='records scenarios ego zero fail_future30 fail_hist1920 fail_both cv_none included'.split()
    for i,(x,y) in enumerate(zip(v['counts'],rows)):
        need(set(x)==set(fields+['root_index']) and all(integer(q)for q in x.values()))
        need(i==x['root_index']==int(y['root_index']) and x['records']==int(y['h_count']) and x['scenarios']==int(y['converted']))
        need(x['scenarios']==x['ego']+x['zero'] and x['fail_both']<=min(x['fail_future30'],x['fail_hist1920']))
        need(x['included']+x['cv_none']+x['fail_future30']+x['fail_hist1920']-x['fail_both']==x['ego'])
    g={k:sum(x[k] for x in v['counts'])for k in fields}
    s=v['v0']
    need(g['records']==486484 and g['scenarios']==48379 and g['included']==s['n']>=200)
    need(integer(s['below_half']) and s['below_half']<=s['n'] and len(s['p3_counts'])==3 and all(map(integer,s['p3_counts'])) and sum(s['p3_counts'])==s['n'])
    for q in [s['quantiles'],s['deciles_ge_half']]:
        if q is None:need(s['below_half']==s['n'] and q is not s['quantiles'])
        else:need(len(q)==9 and all(math.isfinite(z) for z in q) and sorted(q)==q)
    if s['below_half']<s['n']:need(s['deciles_ge_half'][0]>=.5)
    return dict(exit=t['exit'],outer=t['end'],counts=g,v0=s,artifacts=files,public=t['public'],administrative=t['administrative'],reopened=False)
from datetime import datetime
T=Path(__file__).resolve().parents[1]
L=T/'cl1307_wf_womd_origin/a01'
LOG=T/'cl471_wayformer_training/remote/ssh142_log'
W='WF-T-CL1307-a01'
evidence={}
def check(p,h=None):
    b=p.read_bytes()
    if h:need(sha(b)==h)
    evidence[p.relative_to(T).as_posix()]=sha(b)
    return b
def verify_resume(local):
    need(L==local)
    need({p.name for p in L.glob('collection*.HOLD')}=={'collection.HOLD','collection_after_3143.HOLD'})
    for i,tag,pid,digest in [(3142,3143,24320,'19a4037ac42a5436185850a67843ad4d480a8f92216b45a7a736e68e02ea8e14'),(3203,3203,1200,'fd0ea6ccdd0aa06ce658f142083a4ac80a99683595197195fa3d517b6bd194a1')]:
        r=json.loads(check(L/f'PC_RESUME_{tag}.json',digest))
        need(r['action']=='PC_RECEIVER_ONLY' and r['run']==W and r['production_submissions_added']==r['matching_processes_before']==0 and r['prior_process_present'] is False)
        need(r['previous_ssh_timeout']==i and r['prior_live_observation']==i+1 and r['pc_collector_pid']==int(check(L/r['new_pid_file']))==pid)
        need(obj(LOG/f'{i+1}_10.2.15.142/meta.json')['end']<r['pc_started']<obj(LOG/f'{i+2}_10.2.15.142/meta.json')['end'])
        for name,h in r['sha256_relative_to_T5'].items():check(T/name,h)
        need((L/f'collect_after_{tag}.py').read_bytes()==(L/'collect.py').read_bytes().replace(b'collector.pid',f'collector_after_{tag}.pid'.encode()).replace(b'collection.HOLD',f'collection_after_{tag}.HOLD'.encode()))
    st=obj(L/(W+'.STARTED.json'))
    ac=obj(L/(W+'.ACTIVE.json'))
    ad=json.loads(check(L/'administrative.json'))
    need(st['run']==ac['run']==W and st['outer_pid']==989273 and st['collector_pid']==32908 and st['visible']==ad['visible'])
    need(ac['argv']==(T/'cl1307_keyan10/REQUEST_WFT_CL1307.md').read_text('utf8').splitlines()[15].strip().split(' [C')[0].replace('<owner_record_sha256>',ad['owner_record']))
    def trace(i,script):
        d=LOG/f'{i}_10.2.15.142'
        b=check(d/'meta.json')
        m=json.loads(b)
        need(m['n']==i and m['host']=='10.2.15.142' and m['request_sha256']==script)
        out=check(d/'stdout.txt',m['stdout_sha256'])
        err=(d/'stderr.txt').read_bytes()
        need(sha(err)==m['stderr_sha256'])
        if i in (3142,3203):
            need(m['rc']==255 and not out and (b'timed out' in err or b'not responding' in err))
            return
        need(m['rc']==0 and not err)
        if i!=3046:need(b==(L/f'receipt_{i}.json').read_bytes())
        return out.decode().splitlines()
    launch=trace(3046,'fff7ed82350baeea4ee778eb6a45dcf776bdbc361f0d61ee25f2bb4838c99ae8')
    need(sha((LOG/'3046_10.2.15.142/stdout.txt').read_bytes())=='1a6351463de04482d91017a61b121a4c7ee821a7a682ba553b7d837fabfdc618')
    need(all(ad[k]==v for k,v in json.loads(launch[-3]).items()))
    for i in range(3051,3229):
        x=trace(i,sha((L/'collect.sh').read_bytes()))
        if x is None:continue
        need(x[1]==launch[-2]==st['intent_sha256']+'  '+W+'.intent')
        if i<3228:
            need(x[2]=='989273 dead=0 rc=')
            if i in (3141,3143,3144,3202,3204,3205,3227):need(x[3].startswith(st['gpu_uuid']+', 989278, '))
    need(x[3:5]==launch[-5:-3] and all(y.startswith('PUBLIC ') for y in x[7:-3]))
    need(x[-2]==sha((L/'administrative.json').read_bytes())+'  '+W+'.administrative.json')
    need(Path(obj(L/'terminal.json')['ssh'])==LOG/'3228_10.2.15.142')
    need(datetime.fromisoformat(st['start'])==datetime.fromisoformat(ad['started'])<datetime.fromisoformat(ad['finished'])<=datetime.fromisoformat(x[5].split()[-1])<=datetime.fromisoformat(x[-3].split()[-1]))
    for name in ['terminal.json','receipt_3228.json','public.json']:check(L/name)
    need(sha((LOG/'3228_10.2.15.142/stdout.txt').read_bytes())=='1bbee52fa2183f4ccc9cdc606ebb98974ade4d147b65fcfa19fe38fcd85a7467')

if __name__=='__main__':
    src=check(T/'cl1308_keyan10/wf/accept_public.py','578d2939a6190963e7089b51edec5a8a10012d2edade4eb2603002fb83af94fa')
    roots=T/'cl1306_keyan10/wayformer/ROOTS.tsv'
    check(roots,'f954732f842c03020f597de55f0e030416f050ce681bb1d969aec5d1c5b06be9')
    need(Path(__file__).read_bytes().split(b'from datetime import datetime')[0]==src.split(b"if __name__")[0].replace(b"need(not (local/'collection.HOLD').exists())",b"verify_resume(local)"))
    result=run(L,roots)
    check(Path(__file__))
    result.update(run=W,status='ACCEPTED_PUBLIC_ONLY',submit_count=1,outer_pid=989273,pid=989278,start=obj(L/(W+'.STARTED.json'))['start'],ssh_terminal=3228,PC_only_resumes=[[3142,3143,3144],[3203,3204,3205]],old_HOLDs_preserved=True,elapsed_outer_seconds=28139.752042,io_forward_write_breakdown='unmeasured',sha256_relative_to_T5=evidence)
    body=json.dumps(result,indent=2,allow_nan=False).encode()
    with Path(__file__).with_name('WF_T_RECEIPT_CL1311.json').open('xb') as f:f.write(body)
    print(result['status'],result['counts'],sha(body))
