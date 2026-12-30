"""Inventory only specific public software / administrative references. No live I/O."""
import hashlib,re,base64,io,zipfile,sys
from pathlib import Path
root = Path.cwd()
dst = Path(__file__).resolve().parent/'records'
old = root/'cl1328_wf_origin/pc_receipt_trace_1228'
ordr = root/'cl_mainline_coord_resume_20261226/takeover/BUILD_EXISTING_EVIDENCE_LINKS_PC_20261228.md'
receipt = ordr.with_name('CLAIMS_'+ordr.stem+'.txt')
def sha(b):
    return hashlib.sha256(b).hexdigest()
def emit(*args):
    print(*args,file=rec,flush=True)
def need(key,expect,actual):
    emit(key,'expected',expect,'observed',actual)
    if actual!=expect:
        raise SystemExit('HOLD '+key)
def parse(d):
    return {k:(p[3:],h) for k,p,h in re.findall(r'^(C\d+) \| sha \| (T5\\.+?) \| ([0-9a-f]{64})\s*$',d,re.M)}
def read(ref,claim):
    p,h=ref[claim]
    raw=(root/p).read_bytes()
    need(claim,h,sha(raw))
    return raw.decode('utf-8-sig')
def clean(x):
    x=re.sub(r'[0-9a-f]{8,}', '<id>',x,flags=re.I)
    return re.sub(r'/(home|mnt|media|opt|root|srv)/[^\s,;\'")\]]+','<host-path>',x)
def main():
    ob=ordr.read_bytes()
    rb=receipt.read_bytes()
    need('order','71a439fd4bed85a77d4841698cd7910e713f797a294a9c2c43ddb247041142b4',sha(ob))
    need('receipt','786e1c44490fe71e298521f1540691671c1c9fe8fcc484b1c661911e43ab2032',sha(rb))
    ref=parse(ob.decode('utf-8-sig'))
    rr=rb.decode('utf-8-sig').splitlines()
    need('last','RESULT: PASS',rr[-1])
    need('receipt input','draft sha256 after fill: '+sha(ob),rr[1])
    need('receipt flags','flags: 0',rr[-2])
    need('row count',51,len(ref))
    need('text correlations only',len(ref),sum(rr.count(f'{c} sha {root/p} expected {s} | observed {s} | MATCH')==1 for c,(p,s) in ref.items()))
    src={c:read(ref,c) for c in ('C2836','C2912','C2913','C2914','C2915','C3006','C3007')}
    need('previous receipt','RESULT: PASS',src['C3007'].splitlines()[-1])
    need('previous receipt digest','draft sha256 after fill: '+ref['C3006'][1],src['C3007'].splitlines()[1])
    bound=parse(src['C2836'])
    oldcalls=read(bound,'C9')
    for line in oldcalls.splitlines():
        tokens=sorted(set(re.findall(r'[A-Za-z0-9_./\\$-]+\.(?:py|sh|zip|tsv|txt|md|json)\b',line,re.I)))
        local=[a for a in tokens if not a.startswith(('/', '\\')) and ('/' in a or '\\' in a or a.endswith(('.py','.sh','.zip')))]
        if local:
            emit('C2836.C9',line.split('\t')[0][:12],clean(' '.join(local))[:800])
    pre=src['C2912']
    for item in ['INSTALLER24','STAGE24']:
        b=base64.b64decode(pre.split("<<'"+item+"'")[1].splitlines()[1],validate=True)
        emit(item,'size',len(b),'literal SHA positions',[i for i,l in enumerate(pre.splitlines(),1) if sha(b) in l])
        if item=='INSTALLER24':
            for i,x in enumerate(b.decode('utf-8').splitlines(),1):
                emit('I%03d'%i,clean(x)[:400])
        elif zipfile.is_zipfile(io.BytesIO(b)):
            with zipfile.ZipFile(io.BytesIO(b)) as z:
                emit('inline package, code-only member names', [n for n in z.namelist() if n.endswith(('.py','.sh','.zip','MANIFEST.json'))][:100])
        else:
            emit('stage prefix format',b[:4].hex())
    logs=root/'cl131_post_seed2_tools/phase_b/ssh_log'
    for p in logs.iterdir():
        if re.fullmatch(r'(9763|9767|9771|9772)_10\.4\.42\.241',p.name):
            emit('own permitted log number',p.name.split('_')[0])
    emit('own specified prior replies: only references to named administrative files')
    with Path(sys.argv[1]).open('rb') as fp:
        for i,row in enumerate(fp,1):
            if i>10546:
                break
            if i not in [10138,10461,10546]:
                continue
            msg=row.decode('utf-8')
            names=sorted(set(re.findall(r'[\w./$\\-]+\.(?:txt|sh|py|json|zip)\b',msg)))
            emit('session',i,clean(' '.join(a for a in names if 'ssh_log' in a or a.endswith(('.py','.sh','.zip'))))[:650])
    print('context saved')
if __name__=='__main__':
    with (dst/'origin.txt').open('x',encoding='utf-8',newline='\n') as rec:
        main()
