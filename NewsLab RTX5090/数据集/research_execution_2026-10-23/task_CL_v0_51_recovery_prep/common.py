"""CL v0.51 shared local helpers: SSH (as v0.50), remote preamble, production read-only summary."""
import json,subprocess,time
from pathlib import Path
HERE=Path(__file__).resolve().parent
SSH=['ssh','-i',r'C:\Users\12254\.ssh\id_ed25519','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes',
 '-o',r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts','-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=15','thsxw@10.4.42.243']
PY='/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
CONVERT_PY='/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python'

# Every remote script starts with this: nvidia-smi + production ledger read-only summary.
PREAMBLE=r'''
import hashlib,json,os,shutil,sqlite3,subprocess,sys,time
from pathlib import Path
P=Path('/mnt/disk1/thsxw/unitraj_av2_v1')
PROD_CFG=P/'configs/task_C_cross_stage_ledger_v1_0/production.json'
PROD_CFG_SHA='1fea061fd6537ea27f01a47fafac49291ede93b0faae82860f2a567474e7d7a3'
def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(1<<20),b''):h.update(b)
    return h.hexdigest()
def ticks(pid):
    p=Path('/proc',str(pid),'stat')
    try:raw=p.read_text()
    except FileNotFoundError:return None
    return int(raw.rsplit(')',1)[1].split()[19])
def prod_summary():
    assert sha(PROD_CFG)==PROD_CFG_SHA
    cfg=json.loads(PROD_CFG.read_text());db=Path(cfg['ledger_path'])
    c=sqlite3.connect(db.as_uri()+'?mode=ro',uri=True);c.row_factory=sqlite3.Row;c.execute('BEGIN')
    try:data={t:[dict(r) for r in c.execute('SELECT * FROM '+t+' ORDER BY rowid')] for t in ('reservations','artifacts','events','budgets','metadata')}
    finally:c.close()
    openers={}
    for p in (db,Path(str(db)+'-wal'),Path(str(db)+'-shm'),Path(cfg['endpoint']['path'])):
        r=subprocess.run(['fuser',str(p)],stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=30)
        openers[str(p)]={'exit_code':r.returncode,'pids':r.stdout.split()}
    return {'business_sha256':hashlib.sha256(json.dumps(data,sort_keys=True,separators=(',',':')).encode()).hexdigest(),
        'counts':{t:len(v) for t,v in data.items()},
        'unsettled':[{k:r[k] for k in ('token','task_id','state','reserved_bytes','actual_written_bytes','output_root')} for r in data['reservations'] if r['state'] in ('ACTIVE','HELD')],
        'openers':openers,'scheduler_893054_ticks':ticks(893054),'server_ns':time.time_ns(),'free_bytes':shutil.disk_usage(P).free}
GPU=subprocess.run(['nvidia-smi'],stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=30,check=True).stdout
PROD_BEFORE=prod_summary()
'''
POSTAMBLE=r'''
PROD_AFTER=prod_summary()
'''

def run_remote_stream(body,out_dir,timeout=10800,python=PY,chunk_lines=4000):
    """Long read-only remote job; stdout JSONL is chunked locally as it arrives."""
    out_dir=Path(out_dir);out_dir.mkdir(parents=True,exist_ok=False)
    script=PREAMBLE+body+POSTAMBLE+"\nprint('__RESULT__'+json.dumps({'gpu':GPU,'prod_before':PROD_BEFORE,'prod_after':PROD_AFTER,'result':RESULT},default=str),flush=True)\n"
    (out_dir/'REMOTE_SCRIPT.py').write_text(script,encoding='utf-8')
    t0=time.time_ns();err=(out_dir/'SSH.stderr').open('wb')
    proc=subprocess.Popen(SSH+[python+' -B -'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=err)
    proc.stdin.write(script.encode());proc.stdin.close()
    n=0;chunk=None;final=None;deadline=time.monotonic()+timeout
    for raw in proc.stdout:
        line=raw.decode()
        if line.startswith('__RESULT__'):final=json.loads(line[len('__RESULT__'):]);continue
        if chunk is None or n%chunk_lines==0:
            if chunk:chunk.close()
            chunk=(out_dir/('stream-%03d.jsonl'%(n//chunk_lines))).open('w',encoding='utf-8')
        chunk.write(line);n+=1
        if time.monotonic()>deadline:break
    if chunk:chunk.close()
    rc=proc.wait();err.close()
    meta={'returncode':rc,'lines':n,'local_start_ns':t0,'local_end_ns':time.time_ns()}
    if rc or final is None:
        (out_dir/'RUN_META.json').write_text(json.dumps(meta,indent=2))
        raise RuntimeError('remote stream failed rc=%s'%rc)
    pb,pa=final['prod_before'],final['prod_after']
    meta['production_unchanged']=pb['business_sha256']==pa['business_sha256'] and pb['counts']==pa['counts']
    (out_dir/'RESULT.json').write_text(json.dumps({**final,'meta':meta},indent=2,ensure_ascii=False),encoding='utf-8')
    if not meta['production_unchanged']:raise RuntimeError('PRODUCTION RECORDS CHANGED during script')
    return final

def run_remote(body,out_dir,timeout=600,python=PY,stdin_extra=b''):
    """One new SSH command; remote script = PREAMBLE + body + POSTAMBLE; body must print one JSON line at end via emit()."""
    out_dir=Path(out_dir);out_dir.mkdir(parents=True,exist_ok=False)
    script=PREAMBLE+body+POSTAMBLE+"\nprint('__RESULT__'+json.dumps({'gpu':GPU,'prod_before':PROD_BEFORE,'prod_after':PROD_AFTER,'result':RESULT},default=str),flush=True)\n"
    (out_dir/'REMOTE_SCRIPT.py').write_text(script,encoding='utf-8')
    t0=time.time_ns()
    cp=subprocess.run(SSH+[python+' -B -'],input=script.encode()+stdin_extra,capture_output=True,timeout=timeout)
    (out_dir/'SSH.stdout').write_bytes(cp.stdout);(out_dir/'SSH.stderr').write_bytes(cp.stderr)
    meta={'returncode':cp.returncode,'local_start_ns':t0,'local_end_ns':time.time_ns()}
    lines=[l for l in cp.stdout.decode(errors='replace').splitlines() if l.startswith('__RESULT__')]
    if cp.returncode or len(lines)!=1:
        (out_dir/'RUN_META.json').write_text(json.dumps(meta,indent=2));
        raise RuntimeError('remote failed rc=%s: %s'%(cp.returncode,cp.stderr.decode(errors='replace')[-3000:]))
    d=json.loads(lines[0][len('__RESULT__'):])
    pb,pa=d['prod_before'],d['prod_after']
    meta['production_unchanged']=pb['business_sha256']==pa['business_sha256'] and pb['counts']==pa['counts']
    (out_dir/'RESULT.json').write_text(json.dumps({**d,'meta':meta},indent=2,ensure_ascii=False),encoding='utf-8')
    if not meta['production_unchanged']:raise RuntimeError('PRODUCTION RECORDS CHANGED during script')
    return d
