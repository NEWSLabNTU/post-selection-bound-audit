"""Local-only exact subprocess handles, per-file independent outcomes, no retry."""
import hashlib,json,subprocess,sys,time
from pathlib import Path
OUT=Path(__file__).resolve().parent;ROOT=OUT.parent
PYTHON=r'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def put(name,obj):
    p=OUT/name
    raw=obj if isinstance(obj,bytes) else (json.dumps(obj,ensure_ascii=True,indent=2)+'\n').encode('ascii')
    with p.open('xb') as f:f.write(raw)
def main():
    roots=[('autobot_native_baseline_h5_candidate_v0_3','3895d933d2f97722d378973aad327c932f30070ffdde8fa60735ab0583afed53'),
           ('readonly_h5_four_indices_20261027','4b9a9e636c80bf19eb88667519e488a0abaf1eb3ae3ce0968e2468ad3f842db2')]
    verified=[]
    for name,digest in roots:
        p=ROOT/name/'FILES.json'
        if sha(p)!=digest:raise RuntimeError('manifest changed')
        files=json.loads(p.read_text(encoding='utf-8'))['files']
        for rel,h in files.items():
            if sha(ROOT/name/rel)!=h:raise RuntimeError('file changed '+rel)
        verified.append({'root':name,'manifest_sha256':digest,'files_verified':len(files)})
    read=ROOT/'readonly_h5_four_indices_20261027'
    tail={n:sha(read/n) for n in ('OPCODE_AUDIT.json','PARSE_RESULT.json','READBACK.json','OUTCOME.json')}
    put('ORIGINAL_VERIFICATION.json',{'local_ns':time.time_ns(),'manifests':verified,'previous_unexecuted_hash_read_completed':tail,
          'four_files':json.loads((read/'READBACK.json').read_text(encoding='utf-8'))['records']})
    source=OUT/'restricted_indices.py';compile(source.read_bytes(),str(source),'exec');digest=sha(source)
    receipts=[]
    for key in ('fixtures','0','1','2','3'):
        if sha(source)!=digest:raise RuntimeError('parser changed during run')
        argv=[PYTHON,'-B','-I','-S',str(source),'--index',key];start=time.time_ns();mono=time.monotonic()
        child=subprocess.Popen(argv,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        timeout=False
        try:out,err=child.communicate(timeout=180)
        except subprocess.TimeoutExpired:
            timeout=True;child.kill();out,err=child.communicate(timeout=5)
        put(key+'.stdout.txt',out);put(key+'.stderr.txt',err)
        row={'index':key,'argv':argv,'started_ns':start,'finished_ns':time.time_ns(),'elapsed_seconds':time.monotonic()-mono,
             'exit_code':child.returncode,'timeout':timeout,'parser_sha256':digest,'stdout_sha256':hashlib.sha256(out).hexdigest(),
             'stderr_sha256':hashlib.sha256(err).hexdigest(),'stdout_bytes':len(out),'stderr_bytes':len(err)}
        put(key+'.receipt.json',row);receipts.append(row);print(json.dumps(row));sys.stdout.flush()
        if key=='fixtures' and (child.returncode!=0 or timeout):break
    put('EXECUTION.json',{'receipts':receipts,'parser_before':digest,'parser_after':sha(source),'server_operations':0})
if __name__=='__main__':main()
