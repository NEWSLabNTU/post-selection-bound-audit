"""118 original issuer only. Verify the archive and the actual, separately granted
scope BEFORE entering this program. This file does not issue or authenticate grants.
Commands are single-use. There is no loop, monitor, retry or network client.
"""
import os, sys, re, time, json, hashlib, zipfile, subprocess, shutil, socket, getpass, fcntl
from pathlib import Path

def demand(ok, msg='mismatch'):
    if not ok:
        raise RuntimeError(msg)

def sha(b):
    return hashlib.sha256(b).hexdigest()

def unique(pairs):
    out={}
    for key,value in pairs:
        demand(key not in out,'duplicate key')
        out[key]=value
    return out

def parse(raw):
    return json.loads(raw,object_pairs_hook=unique)

def serial(x):
    return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()

def take(obj,names):
    return {k:obj[k] for k in names.split()}

def read(p,expected=None):
    p=Path(p)
    demand(p.is_file() and not p.is_symlink(),'file identity')
    raw=p.read_bytes()
    if expected is not None:
        demand(sha(raw)==expected,'file hash')
    return raw

def sync(p):
    fd=os.open(p,os.O_RDONLY|os.O_DIRECTORY)
    try: os.fsync(fd)
    finally: os.close(fd)

def exclusive(path,b):
    with path.open('xb') as f:
        f.write(b)
        f.flush()
        os.fsync(f.fileno())
    sync(path.parent)
    demand(read(path)==b,'readback')

def missing(p):
    return not os.path.lexists(p)

def fields_before_run(j):
    for k in ('ctl','spool','out'):
        demand(missing(j[k]),'job destination exists')
    # The original supervisor can automatically reuse prior attempts. Exclude them here.
    ctl=Path(j['ctl'])
    demand(not any(ctl.parent.glob(ctl.name+'.run*')),'old slot')

def program(cmd,env):
    return subprocess.run(cmd,env=env,cwd=P,stdin=subprocess.DEVNULL,check=True,
                          stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=90).stdout.decode().strip()

def hardware():
    row=program(['nvidia-smi','-i',EN['CUDA_VISIBLE_DEVICES'],
        '--query-gpu=index,uuid,name,driver_version,memory.free','--format=csv,noheader,nounits'],EN)
    w=[x.strip() for x in row.split(',')]
    demand(len(w)==5 and w[:4]==['1',EN['CUDA_VISIBLE_DEVICES'],'NVIDIA GeForce RTX 4090','615.71.09']
           and w[4].isdecimal(),'GPU or driver')
    return int(w[4])

def check_stack():
    # The same interpreter as in the original worker, no model, no device allocations.
    cmd=[C['python'],'-B','-c',
         'import sys,torch,numpy,json,hashlib,pathlib; '
         'H=lambda p:hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest(); '
         'print(json.dumps([sys.version.split()[0],torch.__version__,torch.version.cuda,torch.backends.cudnn.version(),numpy.__version__,H(numpy.__file__),H(pathlib.Path(torch.__file__).parent/"optim"/"adamw.py")]))']
    got=parse(program(cmd,dict(EN,CUDA_VISIBLE_DEVICES='')))
    demand(got[:4]==['3.10.12','2.11.0+cu128','12.8',91900],'stack')
    imp=cfg['fields']['bound_import_sha256']['value']
    demand(got[5:]==[imp['numpy/__init__.py'],imp['torch/optim/adamw.py']],'runtime sources')
    return got[:5]

def mark(p,content):
    exclusive(p,serial(content)+b'\n')

def check_code():
    for p,h in C['preinstalled'].items():
        read(p,h)
    bindings=cfg['fields']['site_pth_bindings']['value']
    for p,h in bindings['files'].items():
        read(Path(bindings['purelib'])/p,h)

def install():
    demand(missing(L),'used issue root')
    for p in C['deploy']:
        demand(missing(E/p),'deployment exists')
    for j in jobs.values():
        fields_before_run(j)
    check_code()
    hardware()
    stack=check_stack()
    L.mkdir(mode=0o700)
    sync(L.parent)
    mark(L/'ticket',ticket)
    (L/'cmp').mkdir()
    (P/'jobs/checks_gpu1_s07').mkdir()
    for p,h in C['deploy'].items():
        b=Z.read('payload/'+p)
        demand(sha(b)==h)
        exclusive(E/p,b)
    mark(L/'installed',dict(ticket=ticket,stack=stack,time=time.time_ns()))
    print(serial(dict(ticket=ticket,phase='installed',stack=stack)).decode())

def read_state():
    demand(parse(read(L/'ticket'))==ticket and parse(read(L/'installed'))['ticket']==ticket,'issue')
    demand(missing(L/'STOP') and missing(L/'final.start'),'stopped or final')
    for p,h in C['deploy'].items():
        read(E/p,h)
    check_code()
    good={}
    for k in slots:
        s=L/(k+'.start');d=L/(k+'.done')
        if missing(s):
            demand(missing(d),'orphan')
            if k in jobs:
                fields_before_run(jobs[k])
            else:
                demand(missing(L/'cmp'/(k+'.json')),'old comparison')
            continue
        done=parse(read(d))
        demand(done['ticket']==ticket and done['slot']==k and done['start']==sha(read(s))
               and done['exit']==0,'incomplete slot')
        good[k]=done
    return good

def projection(k):
    # No row, action, path listing, comparison value or individual window is exported.
    if k in jobs:
        j=jobs[k];name=j['name'];out=Path(j['out'])
        rb=read(out/'RESULT.json')
        demand(rb==read(Path(j['ctl'])/'RESULT.json'))
        hb=read(out/'HEADER.json');r=parse(rb);h=parse(hb)
        demand(r['header_sha256']==sha(hb) and r['complete'] is True and r['labels_read'] is False)
        demand(r['kept_from_before']==0 and r['worker_rc']==[0]*j['workers'] and len(r['workers'])==j['workers'])
        demand(not any(a['error'] for a in r['workers']) and missing(Path(j['ctl'])/'STOP'))
        demand(h['model']['entry_code_sha256']==cfg['fields']['entry_code_sha256']['value'])
        code={Path(p).name:d for p,d in C['preinstalled'].items() if '/throughput/' in p or p.endswith('/work/editor.py')}
        code[supervisor]=supsha
        demand(all(h['code'].get(p)==d for p,d in code.items()))
        demand(h['flags']['matmul_precision']=='highest' and h['model']['seed']==20261007
               and h['model']['a1_eval_config_sha256']==a1 and h['model']['weights_spec_sha256']==ws
               and h['model']['checkpoint_sha256']==j['checkpoint_sha256'] and h['model']['run_id']==weights['run_id'])
        demand(r['job']==name and r['job_sha256']==h['job_sha256']==C['jobs'][k]['sha']
               and r['ledger_jsonl_sha256']==h['ledger_jsonl_sha256'] and r['program_sha256']==supsha)
        count=j['windows_total'] if j['selection']=='all' else len(j['selection'])
        demand(r['written']==r['windows']==count and r['missing']==0)
        if j['kind']=='future': demand(r['future_pass']==count,'K8')
        if j['kind']=='ledger': demand(r['actions']==18832,'ledger size')
        if j['kind']=='originals': demand(r['actions']==3*count,'K7 size')
        rr=take(r,'job job_sha256 program_sha256 complete header_sha256 ledger_jsonl_sha256 kept_from_before labels_read')
        hdr=take(h,'job_sha256 scientific_ledger ledger_jsonl_sha256 cache_header_sha256 kind packing batch_size order strict_determinism')
        hdr['flags']=take(h['flags'],'mode device_name matmul_precision deterministic_algorithms cudnn_benchmark')
        hdr['model']=take(h['model'],'seed checkpoint_sha256 checkpoint_epoch run_id weights_spec_sha256 formal_config_sha256 a1_eval_config_sha256 intention_points_sha256 required_process_env torch')
        hdr['code']={supervisor:h['code'][supervisor]}
        return [('RESULT',name,sha(rb),rr),('HEAD',name,sha(hb),hdr)],(r,h)
    b=read(L/'cmp'/(k+'.json'));x=parse(b)
    demand(x['pair']==k and x['comparable'] is True)
    if k=='K7':
        v=take(x,'pair comparable ledger strict')
        v['comparison_tags']=sorted(x['comparisons'])
    else:
        v=take(x,'pair comparable a b')
    return [('CMP',k,sha(b),v)],x

def records(k):
    rec,full=projection(k)
    evidence=[dict(issue=number,kind=kind,name=n,file_sha256=h,projection_sha256=sha(serial(v)),
                   exit=0,program_sha256=supsha if k in jobs else cmpsha) for kind,n,h,v in rec]
    return evidence,rec,full

def one(k,good,unreflected):
    demand(k not in good,'used slot')
    task=slots[k]
    for parent in task.get('parents',[]):
        demand(parent in good and good[parent]['evidence']==records(parent)[0],'parent')
    stack=check_stack()
    env=EN.copy()
    if k in jobs:
        j=jobs[k]
        fields_before_run(j)
        demand(shutil.disk_usage(Path(j['out']).parent).free>=j['out_free_min']
               and shutil.disk_usage(Path(j['spool']).parent).free>=j['local_free_min'],'disk')
        free=hardware()
        if free-unreflected<task['mb']:
            print(serial(dict(ticket=ticket,slot=k,state='NOT_ISSUED',free=free,unreflected=unreflected)).decode())
            return
    else:
        env['CUDA_VISIBLE_DEVICES']=''
        free=None
        demand(unreflected==0)
    start=L/(k+'.start')
    mark(start,dict(ticket=ticket,slot=k,at=time.time_ns(),argv=task['argv'],stack=stack,free=free,unreflected=unreflected))
    with (L/(k+'.out')).open('xb') as so,(L/(k+'.err')).open('xb') as se:
        rc=subprocess.run(task['argv'],cwd=P,env=env,stdin=subprocess.DEVNULL,stdout=so,stderr=se).returncode
    mark(L/(k+'.exit'),dict(ticket=ticket,slot=k,exit=rc,time=time.time_ns()))
    demand(rc==0,'nonzero job')
    evidence,_,full=records(k)
    done=dict(ticket=ticket,slot=k,start=sha(read(start)),exit=rc,evidence=evidence)
    mark(L/(k+'.done'),done)
    print(serial(done).decode(),flush=True)
    if k not in jobs:
        diffs=full['comparisons'].values() if k=='K7' else (full,)
        demand(all(v['max_xy_gap_m']<=0.001 for v in diffs),'comparison hold')

def finish(good):
    demand(set(good)==set(slots),'missing role')
    mark(L/'final.start',dict(ticket=ticket,at=time.time_ns()))
    results={};comp={};all_rows=[];seen=set()
    for k in slots:
        ev,rows,full=records(k)
        demand(good[k]['evidence']==ev,'receipt changed')
        for kind,n,h,v in rows:
            demand((kind,n) not in seen)
            seen.add((kind,n))
            all_rows.append([number,kind,n,h,v])
        if k in jobs:
            r,h=full
            results[r['job']]=dict(r,checkpoint=h['model']['checkpoint_sha256'],
                device=h['flags']['device_name'],strict=h['strict_determinism'])
        else:
            comp[k]=full
    demand(len(seen)==18)
    # Retain numerical dispositions and diagnostic-review flags only under the original root.
    import judge07
    decisions,_=judge07.judge(results,comp)
    review=any(d['above_0.1mm'] for k,x in comp.items() for d in (x['comparisons'].values() if k=='K7' else (x,)))
    mark(L/'private_check',dict(decisions=decisions,excursion_review=review))
    packet=dict(ticket=ticket,records=all_rows)
    mark(L/'final.done',dict(ticket=ticket,sha256=sha(serial(packet)),at=time.time_ns()))
    print(serial(packet).decode(),flush=True)
    demand(all(decisions.values()),'acceptance hold')

def main():
    demand(os.name=='posix' and socket.gethostname()=='newslab-118-server' and getpass.getuser()=='thsxw')
    demand(sys.executable==C['python'] and sys.flags.isolated and sys.flags.dont_write_bytecode)
    demand(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,127}',number) and re.fullmatch('[0-9a-f]{64}',grant) and grant!='0'*64)
    demand(sha(read(package))==case_sha and stage in ('install','final',*slots))
    demand((stage in jobs and len(sys.argv)==6 and re.fullmatch('[0-9]+',sys.argv[5])) or
           (stage not in jobs and len(sys.argv)==5),'unreflected MiB')
    os.umask(0o077)
    if stage=='install':
        install()
        return
    demand(L.is_dir() and not L.is_symlink() and parse(read(L/'ticket'))==ticket,'ticket')
    with (L/'serial.lock').open('a+b') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        try:
            good=read_state()
            if stage=='final':finish(good)
            else:one(stage,good,int(sys.argv[5]) if stage in jobs else 0)
        except BaseException:
            if missing(L/'STOP'):mark(L/'STOP',dict(ticket=ticket,slot=stage,at=time.time_ns()))
            raise

if __name__=='__main__':
    package=Path(sys.argv[0])
    case_sha,number,grant,stage=sys.argv[1:5]
    with zipfile.ZipFile(package) as Z:
        C=parse(Z.read('CASE.json'))
        ticket=dict(case=case_sha,number=number,grant=grant,roles=C['roles'])
        P=Path(C['cwd']);E=Path(C['home']);L=Path(C['log'])
        EN=dict(os.environ,**C['env'])
        slots={**C['jobs'],**C['comparisons']}
        jobs={k:parse(Z.read('payload/prod_r1/'+v['argv'][v['argv'].index('--job')+1])) for k,v in C['jobs'].items()}
        cfg=parse(Z.read('payload/prod_r1/payload/EVAL_07_118_GPU1.json'))
        weights=parse(Z.read('payload/payload/WEIGHTS_07_E40.json'))
        ws=C['deploy']['payload/WEIGHTS_07_E40.json']
        a1=C['deploy']['payload/A1_DERIVED_FROM_06_SEED07.json']
        supervisor='ledger_4090_s07_pc.py'
        supsha=C['deploy']['prod_r1/tools/'+supervisor]
        cmpsha=C['preinstalled'][str(P/'tools/compare_ledgers.py')]
        main()
