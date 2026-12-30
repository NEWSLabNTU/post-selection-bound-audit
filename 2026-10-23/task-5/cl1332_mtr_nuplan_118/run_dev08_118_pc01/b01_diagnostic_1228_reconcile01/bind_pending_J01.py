"""After BOTH independently accepted raw exits only. No live actions. Require all four external hashes."""
from pathlib import Path
import ast,contextlib,hashlib,json,sys,traceback,re
W=Path(__file__).resolve().parent
H=W.parent/'b01_diagnostic_1228_r2'
R=Path('cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records')
def eq(k,v,expected):
    print(k,'observed',v,'expected',expected,flush=True)
    if v!=expected:raise ValueError(k)
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p,pin):
    b=p.read_bytes()
    eq(p.name,sha(b),pin)
    return b
def proof(tag,digest,receipt):
    if tag=='F01':
        cmd=W/'PENDING_F01.sh'
        pin='0a16afbb3a6ebd1ebabfb80db19d1e80ffe103e2d997dbbe310fc6eb2d38eeb1'
        log=W/'records/receive_F01.txt'
    else:
        cmd=H/'REQ_D01.sh'
        pin='54f2deb796a0789bec0ffad36bf2fe24a2451f44c1f065b9dc409b87673144ec'
        log=H/'records/receive_D01_r2.txt'
    read(cmd,pin)
    raw=read(R/('dev08_cause28_r2_'+tag+'.txt'),digest).decode().splitlines()
    already=read(log,receipt).decode().splitlines()
    eq(tag+' accepted',already[-1].startswith('ADMIN_ONLY '+tag+' checked '),True)
    eq(tag+' bound log',any('observed '+digest+' expected '+digest in line for line in already),True)
    eq(tag+' bound command',any('observed '+pin+' expected '+pin in line for line in already),True)
    eq(tag+' execution',[raw[1],raw[2],raw[-2]],['SCRIPT '+str(cmd),'SCRIPT_SHA256 '+pin,'SSH_EXIT 0'])
    ev=[s.split(' ',1) for s in raw[5:-3] if s.strip()]
    eq(tag+' terminal record',[k for k,_ in ev],['RESOURCES','PLAN','RESOURCES','BEGIN','PROCESS_EXIT','REVIEW','END_08_DIAG'])
    proc,decision,end=[json.loads(v) for k,v in ev[-3:]]
    eq(tag+' true exits',[(d['stage'],d['rc']) for d in (proc,decision,end)],[(tag,0)]*3)
    eq(tag+' parent state',[decision['state'],decision['workers']],['checked',3])
    eq(tag+' receipt pin format',bool(re.fullmatch('[0-9a-f]{64}',decision['proof'])),True)
    return decision['proof']
def main(draw,dreceipt,fraw,freceipt):
    d=proof('D01',draw,dreceipt)
    f=proof('F01',fraw,freceipt)
    g=read(R/'dev08_cause28_r2_G01_reconcile01.txt','e4672514ab974a074f7843893c08ddc8422c3602b9ddd73fddfb0120046381a2').decode().splitlines()
    x=json.loads(g[5].split(' ',1)[1])
    eq('independent G01',[x['stage'],x['status'],x['process_rc'],x['outer_rc'],g[-2]],['G01','existing_verified',0,1,'SSH_EXIT 0'])
    template=read(W/'LINKED_J01.sh.in','f8b5169c72b477997d7d817cd37be7ebeb123b5a0e40d3554d9696f95a2d7a7e')
    b=template
    for token,value in [('D01_PROOF',d),('F01_PROOF',f),('G01_PROOF',x['link']),('G01_PARTS',x['parts_pin'])]:
        raw=('@'+token+'@').encode()
        eq(token+' occurrence',b.count(raw),1)
        b=b.replace(raw,value.encode())
    eq('no unbound fields',re.findall(rb'@[A-Z][A-Z0-9_]+@',b),[])
    eq('identical inner source',b.splitlines()[-3]==template.splitlines()[-3],True)
    unit=ast.parse('\n'.join(b.decode().splitlines()[4:-1]))
    args=unit.body[-1].value.args[0].args
    eq('CPU only',[ast.literal_eval(a) for a in args[:4]],['J01',0,[0,2147483648,40000000000,500000000000],[0]*4])
    eq('triple',ast.literal_eval(args[5])=={'D01':d,'G01':x['link'],'F01':f},True)
    out=W/'PENDING_J01.sh'
    with out.open('xb') as stream:stream.write(b)
    eq('PC candidate',sha(out.read_bytes()),sha(b))
    print('PC only, not issued. Existing G01 outer rc 1 retained. N1-N4 decision not made.')
if __name__=='__main__':
    with (W/'records/pending_J01.txt').open('x',encoding='utf-8') as f,contextlib.redirect_stdout(f),contextlib.redirect_stderr(f):
        try:main(*sys.argv[1:])
        except Exception:traceback.print_exc();sys.exit(1)
