"""CL1247 r2 PC builder / readback. Run build then read via the 241 logger, then table."""
import sys,hashlib,json,csv,re,collections
from pathlib import Path
V=Path(__file__).resolve().parent
D=V.parents[1]
deps=D/'release_cl1204/final/dependencies.tsv'
def sha(b):return hashlib.sha256(b).hexdigest()
assert sha(deps.read_bytes())=='10b60c73a2e6f51270babe0abb493e594c38654d28228a80bf959de322402d2c'
rows=list(csv.DictReader(deps.open(encoding='utf8'),delimiter='\t'))
targets=[r['241 target'] for r in rows]
assert len(set(targets))==len(rows)==95 and all(r['host']=='241' for r in rows)
if sys.argv[1]=='build':
    body="""set -eu
date -Is
nvidia-smi --id=1 --query-gpu=index,uuid,memory.free,memory.used,utilization.gpu --format=csv,noheader
tmux list-sessions -F '#S' || true
python3 -I -B -S - <<'PY'
import os,hashlib,json,stat
from pathlib import Path
paths=%r
p=Path('/mnt/evo/thsxw/womd_eval/wf_p7_cl1020')
home=Path('/home/thsxw/wf_p7_cl1020')
for d in (p,home,home/'sets'):
    if not d.exists():
        print('MISSING_DIR',d)
        continue
    s=os.statvfs(d)
    print('SPACE',d,d.resolve(),d.is_dir(),os.access(d,os.W_OK|os.X_OK),s.f_bavail*s.f_frsize)
for folder,pattern in ((p,'*s08*'),(p/'RELEASE','*S08*'),(p/'sets','s08_*'),(home/'sets','s08_*')):
    print('CONFLICTS',folder,pattern,sorted(x.name for x in folder.glob(pattern)),'expected []')
for i,name in enumerate(paths):
    f=Path(name)
    obs='ABSENT'
    meta={}
    if os.path.lexists(name):
        if i!=32 and f.resolve()!=f:
            obs='UNEXPECTED_LINK'
        elif f.is_dir():
            obs='DIRECTORY'
        elif i>=69:
            obs='CONFLICT'
        elif f.is_file():
            h=hashlib.sha256()
            with f.open('rb') as stream:
                for b in iter(lambda:stream.read(4194304),b''): h.update(b)
            obs=h.hexdigest()
            if i in (28,30):
                doc=json.loads(f.read_bytes())
                meta={k:doc[k] for k in ('status','time','run_id','exit_code','rc','state') if k in doc and isinstance(doc[k],(int,str))}
            if i==32: meta=dict(resolved=str(f.resolve()),executable=os.access(f,os.X_OK))
        else: obs='NONREGULAR'
    print('ROW',json.dumps([i,name,obs,meta]),flush=True)
PY
date -Is
"""%targets
    with (V/'read_241.sh').open('xb') as f:f.write(body.encode())
    print('read_241.sh',sha(body.encode()))
elif sys.argv[1]=='table':
    text=(V/'live.txt').read_text(encoding='utf-8-sig')
    assert re.search(r'\[ssh_log\] #\d+ host=10\.4\.42\.241 rc=0',text)
    seen=[json.loads(x[4:]) for x in text.splitlines() if x.startswith('ROW ')]
    assert [x[:2] for x in seen]==list(map(list,enumerate(targets)))
    def historical(n):
        f=D/'records'/n
        return f.read_text(encoding='utf8')
    assert "{'status': 'completed', 'time': '2026-12-14T06:31:43+08:00'}" in historical('READ_FINAL_S07_241.txt')
    assert r"""(work / 'EXIT.json').write_text(json.dumps(dict(status='completed', time=now())) + '\n')""" in (D/'code/p7g/waiter.py').read_text()
    rows[28].update({'PC source':'records/READ_FINAL_S07_241.txt L5 + code/p7g/waiter.py (reconstructed)','SHA256':sha((json.dumps(dict(status='completed',time='2026-12-14T06:31:43+08:00'))+'\n').encode())})
    for i,n in [(29,'READ_AFTER_CL1095_241.txt'),(31,'INPUT_GATES_console.txt')]:
        v,=set(re.findall(r'^([a-f0-9]{64})  '+re.escape(targets[i])+r'\s*$',historical(n),re.M))
        rows[i].update({'PC source':'records/'+n,'SHA256':v})
    count=collections.Counter()
    with (V/'live.tsv').open('x',newline='',encoding='utf8') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(rows[0])+['result','metadata'],delimiter='\t')
        writer.writeheader()
        for r,(i,path,obs,meta) in zip(rows,seen):
            result='CONFLICT'
            if i>=69: result='STAGED_PC' if obs=='ABSENT' else 'CONFLICT'
            elif i==33: result={'ABSENT':'NEEDS_CREATION','DIRECTORY':'DIRECTORY'}.get(obs,'CONFLICT')
            elif i in (30,32):
                if re.fullmatch('[a-f0-9]{64}',obs):result='UNPINNED'
            elif r['SHA256']==obs:result='MATCH'
            print(i+1,path,'expected',r['SHA256'],'observed',obs,result)
            r.update(observed=obs,result=result,metadata=json.dumps(meta))
            writer.writerow(r)
            count[result]+=1
    print('TOTAL',sum(count.values()),dict(count))
    assert not count['CONFLICT']
