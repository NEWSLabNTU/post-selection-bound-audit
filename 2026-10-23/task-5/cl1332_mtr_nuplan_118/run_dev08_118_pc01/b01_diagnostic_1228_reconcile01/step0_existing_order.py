"""Pinned PC administrative documents only. Do not follow the embedded source inventories."""
from pathlib import Path
import hashlib,re,json,ast
W=Path(__file__).resolve().parent
T=Path.cwd()
order=T/'cl_mainline_coord_resume_20261226/takeover/READ_118_G01_EXISTING_ONLY_20261228.md'
claims=T/'cl_mainline_coord_resume_20261226/takeover/CLAIMS_READ_118_G01_EXISTING_ONLY_20261228.txt'
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_existing_order.txt').open('x',encoding='utf-8') as out:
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
    receipt(read(claims,'0ab236c2f26ad108a1c70614d0e75249332e4312c794fa95c835ab4efcacc752'),'e827c80d8b88e1183b8e58ea132db3442e3a95ae0f35dbaaa732c01f787d9e67','dispatch')
    b=read(order,'e827c80d8b88e1183b8e58ea132db3442e3a95ae0f35dbaaa732c01f787d9e67')
    body=b.decode('utf-8-sig').replace('\r\n','\n')
    rows=re.findall(r'^(C\d+) \| (?:sha|exec) \| T5\\([^\r\n|]+?) \| ([0-9a-f]{64})$',body,re.M)
    check('ids',sorted(k for k,_,_ in rows),["C13","C1800","C2042","C2043","C2048","C2457","C2463","C27","C3083","C3086","C3222","C3229","C3230","C3251","C3257","C3258","C3277","C3278","C3293","C3294","C3295","C3297","C3298","C3299"])
    check('count',len(rows),24)
    src={k:(T/p,d) for k,p,d in rows}
    buf={k:read(p,d) for k,(p,d) in src.items()}
    receipt(buf['C3230'],src['C3229'][1],'new root')
    log=buf['C3251'].decode().splitlines()
    check('wrapper',log[1:5],['SCRIPT '+str(src['C3222'][0]),'SCRIPT_SHA256 '+src['C3222'][1],'--- remote output ---','1'])
    check('tags',[v.split()[0] for v in log[5:12]],['RESOURCES','PLAN','RESOURCES','BEGIN','PROCESS_EXIT','ENGINEERING_STOP','END_08_DIAG'])
    x=[json.loads(v.split(' ',1)[1]) for v in log[5:12]]
    check('stage',[e['stage'] for e in x if 'stage' in e],['G01']*5)
    check('exits',[x[4]['rc'],x[5]['kind'],x[5]['at'],x[6]['rc'],log[-2]],[0,'KeyError',194,1,'SSH_EXIT 1'])
    for k,name in [('C3222','neighbours28.py')]:
        lines=buf[k].decode().splitlines()
        check(k+' outer line',"m['orders_sha256']==ORDERS" in lines[197],True)
        code,d=ast.literal_eval(lines[-3].split('=',1)[1])[name]
        check('inner '+name,sha(code.encode()),d)
        run=next(n for n in ast.parse(code).body if isinstance(n,ast.FunctionDef) and n.name=='run')
        keys={n.arg for n in ast.walk(run) if isinstance(n,ast.keyword)}
        check(name+' writes orders_sha256','orders_sha256' in keys,k=='C3221')
    receipt(buf['C3258'],src['C3257'][1],'preparation')
    check('exec',re.findall(r'^(C\d+) \| exec \|',body,re.M),['C2042','C2043','C3293'])
    check('G existing read script',buf['C3293'].splitlines()[0],b'nvidia-smi -i 1 --query-gpu=index --format=csv,noheader,nounits || exit $?')
    check('after build receipt',('unchanged observed '+src['C3293'][1]+' expected '+src['C3293'][1]) in buf['C3295'].decode().splitlines(),True)
    record=T/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_r2_G01_reconcile01.txt'
    check('unused receipt '+str(record),__import__('os').path.lexists(record),False)
    print('24 admin bindings, unused original log name. Previous G stopped. No external call.',file=out)
