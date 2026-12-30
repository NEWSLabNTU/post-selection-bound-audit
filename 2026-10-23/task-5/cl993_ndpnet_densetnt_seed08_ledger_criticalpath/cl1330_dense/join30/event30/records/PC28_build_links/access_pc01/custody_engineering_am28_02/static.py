from pathlib import Path
import os,sys,re,json,stat,hashlib
base=Path.cwd().resolve()
desk=Path(__file__).resolve().parent
rec=desk/'records'
work=desk.parent.parent
adm=base/'cl_mainline_coord_resume_20261226/takeover'
evidence=base/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/evidence_link_pc_1228/access_note_28_01/records/attest.post'
name='DENSE241_PC_REGISTER_PARENT_AM28'
mandate=adm/(name+'.md')
claims=adm/('CLAIMS_'+name+'.txt')
owner=adm/'records/owner_oldfour28.json'
mandate_hash='e7b0c06764150996a7beb50645a71be3b55017aa53f45111a1fb5e9ef6ab5368'
claims_hash='8a5b9e7779c7f464a9865b3d27bbd0cad9b7c8afadfc5e999edf03222cf55806'
owner_hash='9b64fad55d3b78f57c985f11c4c62bcf8244a422444e26fe84ea91c1ace876cb'
admin_hash='100300c7eaa6167fad7af02e15a66c65f893569e2e1c9e7da33a2b7a8cf54c8c'
def sha(b):return hashlib.sha256(b).hexdigest()
def ck(prop,obs,exp):
    print(prop,'observed=',obs,'expected=',exp,flush=True)
    if obs!=exp:
        print('ADMIN HOLD',prop,flush=True)
        raise SystemExit(2)
def pinned(prop,p,h):
    st=p.lstat()
    ck(prop+' identity',p.resolve(strict=True)==p and stat.S_ISREG(st.st_mode) and not (getattr(st,'st_file_attributes',0)&1024),True)
    b=p.read_bytes()
    ck(prop+' bytes',sha(b),h)
    return b
def header():
    r=pinned('release receipt',claims,claims_hash).decode('utf-8-sig').splitlines()
    ck('result',r[-1],'RESULT: PASS')
    ck('receipt to release',r[1],'draft sha256 after fill: '+mandate_hash)
    d=pinned('release',mandate,mandate_hash).decode('utf-8-sig')
    o=pinned('owner scope',owner,owner_hash).decode('utf-8-sig')
    a=pinned('delegation',adm/'records/ENGINEERING_DELEGATION_AM28.json','4dc5c17e70a0470d47ef1c649508d2012c2c484194002c22851cf72e276455f4').decode('utf-8-sig')
    return d,r,o,a

import ast,difflib
prior=desk.parent/'custody_engineering_am28_01'
old=pinned('prior',prior/'setup.py','c9139ccf90241afc9be68fed24742f0f523971afb3ebed024a7d530a3e944637').decode('utf8')
new=pinned('new',desk/'setup_r2.py','bcff4e2de179fd118246a2d246da3cd1d420ce75bf8de2e24a180432d984d0d1').decode('utf8')
guard=pinned('same guard',prior/'custody28.py','e125f67df87235188fff5943fcf7b48996c053e0676693d7d60acf985cdfed88').decode('utf8')
join=pinned('handoff',desk/'join.py','06c0cc5bcce981ea425256ae422844b4a6394993698810bad01dc831baf3e634').decode('utf8')
fixture=pinned('fixture',desk/'fixture.py','a1a9c26cc7bb9f2e7841b68098e23250afbb2c08e0552a399202395846b5355b').decode('utf8')
child=pinned('child',desk/'simchild_win.py','8bba140cb62495d8ddfaf0b8c332539699d64dc5525d98d1a834aa3855118dfd').decode('utf8')
with (rec/'parent.diff').open('x',encoding='utf8',newline='\n') as f:
    f.writelines(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='first',tofile='separate'))
def ordered(label,src,*parts):
    position=-1
    for p in parts:
        position=src.find(p,position+1)
        ck(label+' '+p,position>=0,True)
preserved=new.replace("desk.parent/'custody_engineering_am28_01'/'custody28.py'","desk/'custody28.py'").replace("desk/'auditB'","desk/'auditA'").replace("'DENSE_ACK28_PRIVATE_B'","g.DOMAIN").replace('    lock.chain(rec)\n','',1)
ck('no other changes',preserved==old,True)
ordered('setup',new,'lock.chain(desk)','lock.chain(rec)',"lock.chain(work/'records')",'g.setup(lock,tag()', "lock.put(rec/'initial.anchor'",'with g.Locked(work)','lock.chain(rec)','lock.read(rec/')
ordered('setup body',guard,'def setup(','lock.mkdir(folder)',"lock.put(folder/'ssh_log.py'","lock.mkdir(folder/'ssh_log')","lock.put(folder/'binding.json'")
ordered('binding',guard,'def validate_domain','lock.chain(folder)','origin(lock,folder','lock.read(','unused(folder/','lock.confirm()')
ordered('return',guard,'def reconcile','lock.chain(call)','lock.read(call/leaf','lock.read(log/','lock.read(held/','lock.confirm()', "lock.put(folder/'link.json'")
ordered('receipt',join,"lock.chain(work/'records')",'guard.validate_domain(','lock.read(work/','lock.confirm()','once28.after_release','guard.reconcile')
ordered('fixture',fixture,'lock.chain(desk)','lock.mkdir(fake)','with g.Locked(fake)','lock.mkdir(fake/','lock.put(fake/','g.setup(lock,folder',"negative('overbroad grant'","negative('omitted parent'",'join.join(','same number blocked','lock.chain(folder/')
ordered('offline',child,'def trap(','sys.addaudithook(trap)','def substitute(','lock.chain(leaf)','lock.read(leaf/','return launch(child,',"patch.object(subprocess,'run',substitute)",'runpy.run_path(')
for name,source in [('guard',guard),('join',join),('new',new),('fixture',fixture),('child',child)]:
    calls=sorted((n.lineno,ast.unparse(n.func)) for n in ast.walk(ast.parse(source)) if isinstance(n,ast.Call) and ast.unparse(n.func).split('.')[-1] in ('put','mkdir','setup','store','open','write','chain','keep','join','reconcile','validate_domain','after_release'))
    print('source order',name,calls)
ck('new production location',os.path.lexists(desk/'auditB'),False)
ck('empty test target',os.path.lexists(desk/'unrelated'),False)
print('ADMIN guard byte identity and unchanged comparisons verified, all creation sites traced. Prior refusal retained.')
