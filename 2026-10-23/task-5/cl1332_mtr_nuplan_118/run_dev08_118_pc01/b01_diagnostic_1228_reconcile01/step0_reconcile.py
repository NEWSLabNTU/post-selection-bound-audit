"""Pinned PC administrative documents only. Do not follow the embedded source inventories."""
from pathlib import Path
import hashlib,re,json,ast
W=Path(__file__).resolve().parent
T=Path.cwd()
order=T/'cl_mainline_coord_resume_20261226/takeover/PREP_RECONCILE_G01_PARENTS_20261228.md'
claims=T/'cl_mainline_coord_resume_20261226/takeover/CLAIMS_PREP_RECONCILE_G01_PARENTS_20261228.txt'
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_reconcile.txt').open('x',encoding='utf-8') as out:
    def check(k,v,expected):
        print(k,'observed',v,'expected',expected,file=out,flush=True)
        if v!=expected:raise SystemExit('stop '+k)
    def read(p,expected):
        b=p.read_bytes()
        check(str(p.relative_to(T)),sha(b),expected)
        return b
    def receipt(data,pin,k):
        rows=data.decode('utf-8-sig').splitlines()
        check(k+' last',rows[-1],'RESULT: PASS')
        check(k+' body',[l for l in rows if l.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+pin])
    receipt(read(claims,'dcffd052f43423ba9c8954e1420be5d6fc7c519000ff4cfbb11d7efb63ba7ae3'),'b75366c5aa94849769066e36c69032beada3164dee74f2afd23c40c5d8ff3c1d','dispatch')
    b=read(order,'b75366c5aa94849769066e36c69032beada3164dee74f2afd23c40c5d8ff3c1d')
    body=b.decode('utf-8-sig').replace('\r\n','\n')
    rows=re.findall(r'^(C\d+) \| (?:sha|exec) \| T5\\([^\r\n|]+?) \| ([0-9a-f]{64})$',body,re.M)
    check('ids',sorted(k for k,_,_ in rows),["C13","C1800","C27","C3083","C3086","C3221","C3222","C3224","C3229","C3230","C3251"])
    check('count',len(rows),11)
    src={k:(T/p,d) for k,p,d in rows}
    buf={k:read(p,d) for k,(p,d) in src.items()}
    receipt(buf['C3230'],src['C3229'][1],'new root')
    log=buf['C3251'].decode().splitlines()
    check('wrapper',log[1:5],['SCRIPT '+str(src['C3222'][0]),'SCRIPT_SHA256 '+src['C3222'][1],'--- remote output ---','1'])
    check('tags',[v.split()[0] for v in log[5:12]],['RESOURCES','PLAN','RESOURCES','BEGIN','PROCESS_EXIT','ENGINEERING_STOP','END_08_DIAG'])
    x=[json.loads(v.split(' ',1)[1]) for v in log[5:12]]
    check('stage',[e['stage'] for e in x if 'stage' in e],['G01']*5)
    check('exits',[x[4]['rc'],x[5]['kind'],x[5]['at'],x[6]['rc'],log[-2]],[0,'KeyError',194,1,'SSH_EXIT 1'])
    for k,name in [('C3221','precision28.py'),('C3222','neighbours28.py')]:
        lines=buf[k].decode().splitlines()
        check(k+' outer line',"m['orders_sha256']==ORDERS" in lines[197],True)
        code,d=ast.literal_eval(lines[-3].split('=',1)[1])[name]
        check('inner '+name,sha(code.encode()),d)
        run=next(n for n in ast.parse(code).body if isinstance(n,ast.FunctionDef) and n.name=='run')
        keys={n.arg for n in ast.walk(run) if isinstance(n,ast.keyword)}
        check(name+' writes orders_sha256','orders_sha256' in keys,k=='C3221')
    print('11 source files and receipt pairs. No station, no reading of results or new requests.',file=out)
