"""PC, ordinary source evidence only. Never run the assigned entry."""
import ast,sys,json,re,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[8]
Q=D.parent/'step_q5'
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(k,v,a):
    print(k,'observed',v,'expected',a,flush=True)
    if type(a)!=type(v) or v!=a:raise ValueError(k)
def read(path,digest):
    if path.resolve()!=path or not path.is_file():raise ValueError('fixed')
    b=path.read_bytes()
    if digest is not None and sha(b)!=digest:raise ValueError('bound')
    return b
s=json.loads(read(D/'sources_30a.json','10aec91304ace3e1e1da2ec0b0480dd4f6f9efa1b1812778c346c15ef7aa079f'))
def src(k):return read(T/s[k][0],s[k][1])
def pairs(first,second):
    r=src(second).decode('utf-8-sig').splitlines()
    eq('adjacent '+first,r[1]=='draft sha256 after fill: '+s[first][1] and r[-1]=='RESULT: PASS',True)
def parse_table():
    return [row.split('\t') for row in src('SOFTWARE').decode().splitlines()]
def site(t):
    return T/s['C7856'][0] if t.endswith('/launch_dense.py') else T/t
def main():
    read(Path(__file__),sys.argv[1])
    read(D/'PLAN_30A.txt','17f42dfc7165920ea818788feb796ac60e1660453209893c05193b6e13b04088')
    pairs('grant','receipt');pairs('C7691','C7692')
    buf={k:src(k) for k in s}
    eq('ordinary roots and source bindings',len(buf),44)
    z=buf['biz30log'].decode().splitlines()
    eq('original script unchanged at start',s['driver'][1] in buf['biz30pre'].decode(),True)
    eq('original driver stopped',z[-1]=='actual=1 expected=0 post='+s['driver'][1]+' unchanged=True',True)
    eq('verified response class',sum(line.startswith('ACTUAL EXIT wrapper=0 inner=1 axis axis ') for line in z),1)
    eq('previous access gate',sum(line.startswith('ANNEX PASS V6 OWNER_VERIFIED ') for line in z),1)
    eq('terminal category',sum(line.startswith('STOP EXIT_INNER_1 DiagnosticStop ') for line in z),1)
    for k in ['C7856','batch_n.py','project_joint.py','read_joint.py','anchor_n.py','orig_bridge/reader.py','orig_bridge/downstream.py','orig_bridge/controller.py','rAB_inputs22.py','b4site','orig_r9_input.py','orig_primitives.py','A9','A8']:
        mod=ast.parse(buf[k])
        for n in ast.walk(mod):
            if type(n)==ast.Constant and type(n.value)==str and n.value in ('independent-B4','B4-order-folds','order-sha','view-order-anchor','independent_code','rebound','womd-fold-v1|','REFERENCE','readback_sha'):
                print('literal',k,n.lineno,n.value)
    h={b:a for a,b in [l.split('  ') for l in buf['rAB.sha256'].decode().splitlines()]}
    kit=json.loads(buf['KIT24.json'])
    old=buf['orig_bridge/reader.py']
    after=buf['bReader']
    print('literal table links',len(h),kit['AB.sha256']==sha(buf['rAB.sha256']),all(kit['code/'+k]==v for k,v in h.items()))
    print('manifest designation',h['bridge/reader.py']==sha(old),sha(buf['rAB.sha256']).encode() in buf['rAB_inputs22.py'])
    print('materializer binding',sha(buf['KIT24.json']).encode() in buf['cl1324_dense/b4/pack.py'],
          sha(buf['b4site']).encode() in buf['cl1324_dense/b4/pack.py'],kit['AB_inputs22.py']==sha(buf['rAB_inputs22.py']),
          kit['site22.py']==sha(buf['rsite22.py']))
    print('generator reader vs downstream reader equal',old==after)
    print('distinct lines',[i for i,(a,b) in enumerate(zip(old.splitlines(True),after.splitlines(True),strict=True),1) if a!=b])
    print('both declarations',old.splitlines()[7].startswith(b'READER='),after.splitlines()[7].startswith(b'READER='))
    print('which reader is referenced in T1 table',sha(after).encode() in buf['anchor_n.py'],sha(old).encode() in buf['anchor_n.py'])
    print('common B4 logic',buf['orig_bridge/downstream.py']==buf['bridge/downstream.py'],
          buf['orig_primitives.py']==buf['primitive'],buf['orig_r9_input.py']==buf['r9'])
    print('contract source',next(l for l in buf['read_joint.py'].decode().splitlines() if 'REFERENCE=' in l).strip())
    print('body field provider',next(l for l in buf['orig_bridge/downstream.py'].decode().splitlines() if 'reference=' in l).strip())
    print('producer program selector',next(l for l in buf['rAB_inputs22.py'].decode().splitlines() if 'independent_code=' in l).strip())
    rows=parse_table()
    eq('deployed file count',len(rows),56)
    program={}
    for path,size,claim in rows:
        blob=read(site(path),claim)
        if len(blob)!=int(size):raise ValueError('declared size')
        program[path]=blob
    eq('named distinct ordinary objects',len(program),56)
    dep=sha(buf['read_joint.py']).encode()
    print('code with pinned read_joint',sorted(Path(k).name for k,v in program.items() if dep in v))
    print('code with pinned T1 version',sorted(Path(k).name for k,v in program.items() if sha(after).encode() in v))
    print('code with reader REFERENCE',sorted(Path(k).name for k,v in program.items() if b'REFERENCE' in v))
    for k,b in program.items():
        if b'read_joint' in b:
            print('read_joint references',Path(k).name,[i for i,l in enumerate(b.splitlines(),1) if b'read_joint' in l])
    print('candidate diagnosis only; no private files or current capacity considered')
if __name__=='__main__':main()
