from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent.parent
T=D.parents[1]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "3904": [
  "cl1329_keyan11/aux_29l_site/bind_abwf_l.py",
  "ae370bc55c267a6de277f73e2d237b0273152fd7230a96ef8b479ca6e1ed4950"
 ],
 "5414": [
  "cl1329_keyan11/aux_29l_site/receive_nd_v2.py",
  "e8cde34c0a8de18dcbd673e94df9c2d25dc57bb8e2b52e60dc5a3f6576bcab66"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import ast,json,types,sys
from types import SimpleNamespace as NS
for i in (3904,5414,3895):raw(i)
# Do not run any real wrapper, receiver entry or peer source.
mod=types.ModuleType('bind_abwf_l')
exec(compile((T/ref['3904'][0]).read_bytes(),'bind_abwf_l.py','exec'),vars(mod))
template=(T/ref['5414'][0]).read_bytes()
sha=mod.sha
def reject(name,why,call):
    try:call()
    except ValueError as e:ck(name,str(e),why)
    else:ck(name,'accepted',why)
def call(**x):return mod.bind(**x)
def fixture(cell,root,token,limit):
    path=root+'aux_29l_envelope/example_'+cell+'.sh'
    req=b'# SYNTHETIC ONLY: '+token.encode()+b' STORED\n'
    draft=(token+'\n'+chr(96)*3+'claims\nC1 | sha | T5/'+path+' | '+sha(req)+'\n'+chr(96)*3+'\n').encode()
    rec=('test\ndraft sha256 after fill: '+sha(draft)+'\nRESULT: PASS\n').encode()
    return dict(cell=cell,order=token,timeout=limit,template=template,path=path,request=req,pin=sha(req),
                handoff=draft,handoff_pin=sha(draft),receipt=rec,receipt_pin=sha(rec))
ab=fixture('AB','cl436_womd_reader_implementation/s12/records/','AUX29L-AB01',3900)
wf=fixture('WF','cl1328_wf_origin/','AUX29L-WF01',4800)
slots=[]
for a,b,stem in ((ab,wf,'aux29l_ab01'),(wf,ab,'aux29l_wf01')):
    cell=a['cell']
    order=a['order']
    def negative(field,value,why):
        d=dict(a)
        d[field]=value
        reject(cell+' only '+field,why,lambda:call(**d))
    candidate=call(**a)
    # Compile the candidate privately, never call one() or import a station wrapper.
    loc={'__name__':'pc_fixture','__file__':str(D/'fixture.py')}
    exec(compile(candidate,'pc_fixture','exec'),loc)
    ck(cell+' original wrapper',(loc['W'],loc['WRAP']),(T/ref['3895'][0],ref['3895'][1]))
    ck(cell+' cell bytes',(loc['F'],loc['PIN']),(T/a['path'],a['pin']))
    tree=ast.parse(candidate)
    constants=[n.value for n in ast.walk(tree) if isinstance(n,ast.Constant) and type(n.value) is str]
    constants=[x[len('records/'):] if x.startswith('records/') and x.endswith('.json') else x for x in constants]
    names=sorted(x for x in constants if x.endswith('_'+stem+'.json'))
    ck(cell+' slots',names,['admin_'+stem+'.json','claimed_'+stem+'.json'])
    slots+=names
    commands=[n for n in ast.walk(tree) if isinstance(n,ast.Call) and getattr(n.func,'attr','')=='run']
    ck(cell+' calls',len(commands),1)
    ck(cell+' timeout',[x.value for x in commands[0].args[0].elts[-2:]],['--timeout',str(a['timeout'])])
    ck(cell+' old slots',any(x in constants for x in ('claimed_nd_site.json','admin_nd_site.json','AUX29L-ND01')),False)
    negative('order',b['order'],'order')
    negative('path',b['path'],'path')
    negative('timeout',0,'timeout')
    negative('template',template+b' ','template')
    negative('receipt',b['receipt'],'receipt bytes')
    negative('handoff',b['handoff'],'handoff')
    negative('pin',b['pin'],'request claim')
    negative('request',b['request'],'request')
    bad=dict(a)
    bad['receipt']=bad['receipt'].replace(b'PASS',b'REFUSE')
    bad['receipt_pin']=sha(bad['receipt'])
    reject(cell+' signed non-pass','receipt',lambda:call(**bad))
    # Only the changed cross-cell correlations. ND01 already exercised the common parser.
    def pkt(token):
        line=(token+' STORED\n').encode()
        return NS(returncode=0,stderr=b'',stdout=line+b'\n[ssh_log] #9 host=10.4.42.241 rc=0\n')
    so=(order+' STORED\n').encode()
    meta=dict(n=9,host='10.4.42.241',start='2026-01-01T00:00:00+08:00',
              end='2026-01-01T00:00:01+08:00',rc=0,request_sha256=a['pin'],
              stdout_sha256=sha(so),stderr_sha256=sha(b''))
    data={'request.txt':a['request'],'stdout.txt':so,'stderr.txt':b'','meta.json':json.dumps(meta).encode()}
    def accept(proc):
        return loc['accept'](proc,a['request'],lambda i,k:data[k] if i==9 else None)
    ck(cell+' fixed admin',accept(pkt(order)),dict(order=order,state='STORED',request=a['pin'],
       n=9,rc=0,host=meta['host'],start=meta['start'],end=meta['end']))
    reject(cell+' peer reply','terminal',lambda:accept(pkt(b['order'])))
    reject(cell+' spent ND reply','terminal',lambda:accept(pkt('AUX29L-ND01')))
ck('distinct outputs',len(set(slots)),4)
for i in (3904,5414,3895):raw(i)
print('RESULT: PASS')
