set -eu
cd /home/thsxw/dense_main118_20261214
python3 -I -B -S - <<'PY'
"""Read-only identities for the 36 named successful main attempts only."""
import datetime,hashlib,json,re,sqlite3,socket
from pathlib import Path
from contextlib import closing
J=Path.cwd()
def need(v,s):
    if not v: raise ValueError(s)
def digest(b):
    return hashlib.sha256(b).hexdigest()
def emit(t,**kw):
    print(t,json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)
def lines(p):
    return p.read_text(encoding='utf-8',errors='replace').splitlines()
def one(t,marker):
    hits=[(i,z) for i,z in enumerate(t,1) if marker in z]
    need(len(hits)==1,'not unique '+marker)
    return hits[0]
def now():
    return datetime.datetime.now().astimezone().isoformat()
S='20261214T123809'
pin={
 "code/main_job.sh": "0854e94803d1f47e2fb4ce50a56b2c6bc7337b6cd2f32242b970068274e9344a",
 "code/n0_ledger_r4.py": "b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461",
 "code/check_main.py": "3ac3820c3f8d94136c2b8984cb02696235d619e4a619b190c863e7784a4e2463"
}
for p,h in pin.items():
    need(digest(Path(p).read_bytes())==h,'script '+p)
wl=lines(Path('code/main_job.sh'))
gpu=re.match('GPU0=(GPU-[0-9a-f-]+); GPU1=(GPU-[0-9a-f-]+)',wl[9]).groups()
job=Path('job.log').read_bytes()
logs=job.decode('utf-8','replace').splitlines()
ix,t=one(logs,' JOB_START session '+S+' pid ')
emit('JOB',ts=now(),host=socket.gethostname(),session=S,job_pid=int(t.split()[-1]),job_line=ix,job_log_sha=digest(job),code=pin,cards=gpu)
marks={'torch':r'(?i)torch[ ._/]|torch=','numpy':r'(?i)numpy|\bnp\.__version__','cuda':r'(?i)cuda|cudnn|cublas|nvidia|device|GPU-','python':r'(?i)python[0-9. ]|sys\.(?:executable|version)','precision':r'(?i)precision|autocast|tf32|determin|benchmark|matmul|float[0-9]+','process':r'(?i)\bpid\b|argv|cmdline|executable','library':r'(?i)\.so\b|site-packages|dist-info|libtorch'}
def mark(t):
    return {k:[j for j,z in enumerate(t,1) if re.search(v,z)][:10] for k,v in marks.items()}
for s in (6,7,8):
    seed=20261000+s
    for q in range(12):
        tag='%d_s%02d'%(seed,q)
        attempt=tag+'_'+S+'_a1'
        done=(J/'done'/tag).read_text().strip().split()
        path=J/'runs'/attempt
        need(len(done)==2 and done[-1]==str(path) and path.resolve()==path,tag+' success path')
        begin,st=one(logs,' SHARD_START '+attempt+' ')
        rc,ret=one(logs,' SHARD_RC '+attempt+' ')
        ck,check=one(logs,' SHARD_CHECK '+attempt+' ')
        need(begin<rc<ck and ' rc=0 ' in ret and ' rc=0 ' in check,tag+' terminal')
        card=re.search(r' card \[(GPU-[0-9a-f-]+)\]',st)[1]
        need(card in gpu,tag+' card')
        checkfile=J/'checks'/(attempt+'.json')
        c=json.loads(checkfile.read_bytes())
        db=path/'main_0.sqlite'
        need(c['run']==str(path) and c['seed']==seed and c['exit']==0 and c['file_bytes']==db.stat().st_size and db.resolve()==db,tag+' record')
        need(not any((path/(db.name+x)).exists() for x in ('-wal','-journal')),tag+' database not closed')
        with closing(sqlite3.connect(db.as_uri()+'?mode=ro&immutable=1',uri=True)) as con:
            con.execute('PRAGMA query_only=ON')
            meta={k:json.loads(v) for k,v in con.execute('SELECT key,value FROM metadata')}
        need(meta['model']=='densetnt' and int(meta['seed'])==seed and meta['product']=='main' and meta['amplitude']==0 and meta['predictor']=='model' and meta['n0_sha256']==pin['code/n0_ledger_r4.py'],tag+' metadata')
        need(meta['checkpoint_sha256']==wl[29+s-6].split('weight=')[1].split()[0] and meta['action_code_sha256']=='36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a',tag+' binding')
        log=path.with_suffix('.log')
        z=lines(log)
        line,res=one(z,'N0_RESULT ')
        r=json.loads(res.split('N0_RESULT ',1)[1])['main_0']
        need(r['sha256']==c['file_sha256'] and r['rows']==c['rows'] and r['sqlite_bytes']==c['file_bytes'],tag+' log result')
        rec=(path/'receipt.json').read_bytes()
        recd=json.loads(rec)
        need(recd['seed']==seed and recd['n0_sha256']==pin['code/n0_ledger_r4.py'] and recd['arms']['main_0']==r and recd['windows']==c['windows'],tag+' producer receipt')
        seen=mark(z)
        tokens={}
        for j in sorted(set(num for group in seen.values() for num in group)):
            # Keep named library paths, explicit versions/devices and flags only.
            toks=re.findall(r"(?i)(?:/home/thsxw/cl820/cl823/venv/[^ :\"']{1,180}|(?:torch|python|numpy|cuda|cudnn|driver|pid|device|tf32|precision|benchmark|deterministic)[ _.:=\-]{0,3}(?:true|false|highest|high|medium|[0-9][0-9.+a-z]{0,34})|GPU-[a-f0-9-]{36})",z[j-1])
            if toks: tokens[j]=sorted(set(toks))[:5]
        meta_keys=sorted(meta)
        keys=('checkpoint','checkpoint_sha256','action_table_sha256','action_code_sha256','n0_sha256','xy_dtype','xy_shape','scores_dtype','batch','mode_order')
        fields={k:meta[k] for k in keys}
        emit('LINK',name=attempt,ts_start=st.split()[0],ts_end=ret.split()[0],ts_check=check.split()[0],done=done[0],start_line=begin,exit_line=rc,check_line=ck,card=card,slot=gpu.index(card),header=fields,meta_keys=meta_keys,meta_sha=digest(json.dumps(meta,sort_keys=True,separators=(',',':')).encode()),stored_db_sha=c['file_sha256'],rows_sha=c['rows_sha256'],nwin=c['windows'],nact=c['rows'],checker=c['script_sha256'],receipt_sha=digest(rec),receipt_keys=sorted(recd),runtime_tokens=tokens,log_sha=digest(log.read_bytes()),result_line=line,log_lines=len(z),hits=seen,aux_names=sorted(x.name for x in path.iterdir() if re.search('runtime|env|device|version|process|[.]log|launch|argv|command|evidence',x.name,re.I)))
emit('COMPLETE',count=36,ts=now())
PY
