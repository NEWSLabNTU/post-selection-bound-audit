"""Private attachment for new software only. No transport or issuance. Gate in a second process invocation."""
from pathlib import Path
import sys,json,hashlib,ast,re,subprocess
from datetime import datetime
D=Path(__file__).resolve().parent
ISSUER='dab0d589065065f1ece88eff924c3ec08268528b0d8991f5c05e206070411ca5'
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(k,a,b):
    print(k,'observed=',a,'expected=',b,flush=True)
    if type(a)!=type(b) or a!=b:raise ValueError(k)
eq('authenticated dispatcher',sha((D/'issue_o.py').read_bytes()),ISSUER)
sys.path.insert(0,str(D))
import issue_o as u
p,j,z,x,T=u.p,u.j,u.z,u.x,u.T
def script_set(root):
    items={D/'issue_o.py':ISSUER,D/'contact_o.py':u.ENTRY,root/'ssh_log.py':j.BASE,root/'INSTALL_29O.sh':j.PIN}
    items.update({D.parent/name:h for name,h in z.PINS.items()})
    return items
def source():
    b=(D/'basis_access.json').read_bytes()
    eq('review scope',sha(b),'361dc9e3aee384c5dd8afa052c7a42c710ad2951a79255daf5113aea89880cd7')
    refs=json.loads(b)
    for left,right in (('PD','PR'),('FD','FR'),('AFD','AFR')):
        lines=(T/refs[right][0]).read_text('utf-8-sig').splitlines()
        eq('receipt '+right,(lines[1],lines[-1])==('draft sha256 after fill: '+refs[left][1],'RESULT: PASS'),True)
    for k,(name,h) in refs.items():eq(k,sha((T/name).read_bytes())==h,True)
    return refs
def access(root,user):
    refs=source()
    ts=(T/refs['C6303'][0]).read_bytes()
    fixed=script_set(root)
    eq('exact roles',len(fixed),10)
    for i,(path,h) in enumerate(fixed.items(),1):
        eq('exec '+str(i),path.resolve()==path and sha(path.read_bytes())==h,True)
    lines=['# DenseTNT P12 software access evidence [C01][C03][C05]',
       'Tier 1 - Custodian verification and future request scope only. No site authority [C01][C03].',
       'Action: none',
       'Review release 07 and discipline v4. Only a later separately authenticated duty order and active allocator handoff may invoke the holder entry [C01][C02][C03][C04][C09][C10][C13].',
       'P12_DT_INSTALL_29O01 and P12_DT_29O_AUDIT01, sequence 1, software only, 180 seconds. Exclusive local audit. The application does not issue a grant or call the business entry [C01][C03][C11][C12][C13][C14][C15][C16].',
       'Retain the full request, both streams, metadata, index, wait and registration. A normal wrapper exit is insufficient. A collision, timeout, missing or inconsistent record stops this attempt [C08][C14][C15][C17][C18].',
       'Do not open research material. The only new site contents are the registered software files in the new private tree [C05][C07][C16][C21].',
       'SUPERSEDED-OK ssh_log.py Exact original PC instance in the new domain. Shared reference for byte comparison only [C08][C15].',
       chr(96)*3+'access']
    def record(action,where,what,comment):
        lines.append(action+' | '+where+' | '+str(what)+' # '+comment)
    for i,(file,h) in enumerate(fixed.items(),13):
        tag='[C%d]'%i
        path=u.keypath(file)
        record('RUN','241' if file==root/'INSTALL_29O.sh' else 'pc',path,tag)
        for act in ('READ','CHECK'):record(act,'pc',path,tag)
    for f in ('prepared.json','ssh_log'):
        record('READ','pc',u.keypath(root/f),'[C17][C19]')
    for name in (u.DOC,u.RC,'attested.json','draft.sha'):
        record('READ','pc',u.keypath(u.section(user)/name),'[C13]')
    for name in ('issued1.json','registration1.json','outer1.out','outer1.err','wait1.json','retained1.json','unresolved1.json',
                 'ssh_log/index.jsonl','ssh_log/'+j.serial(1)):
        for op in ('READ','WRITE'):record(op,'pc',u.keypath(root/name),'[C14][C15][C17]')
    for name in sorted(j.FILES):
        for op in ('READ','WRITE'):record(op,'pc',u.keypath(root/'ssh_log'/j.serial(1)/name),'[C15][C17]')
    record('READ','pc',u.keypath(root),'Direct entry and empty journal checks only [C14]')
    record('READ','pc',sys.executable,'Current isolated interpreter, its runtime and platform libraries [C14]')
    for path in ('/home/thsxw/cl131/','/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/'):
        record('READ','pc',path,'Original literal only [C15]')
        record('NOWRITE','pc',path,'ssh_log.py L11-12 guard, L40-56 private journal only [C15]')
    py='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
    for path in ('/home/thsxw/',py):
        record('READ','pc',path,'Literal constants only [C21]')
        record('NOWRITE','pc',path,'tree_o.py L6-10 constants only for local receipt validation [C18][C21]')
        record('READ','241',path,'Directory identity or interpreter only [C16]')
        record('NOWRITE','241',path,'tree_o.py L85 and L99 create exclusively under the new child, never write an existing file or change parent mode [C16][C21]')
    site='/home/thsxw/P12_DT_29O01'
    record('READ','241','/home','Direct parent only [C16]')
    record('READ','241',site,'Own new directories only [C16]')
    record('WRITE','241',site,'New tree only [C16]')
    record('WRITE','241','/dev/null','Help stream only [C16]')
    rows=ts.decode('ascii').splitlines()
    eq('registered files',len(rows),56)
    for line in rows:
        file,n,h=line.split('\t')
        for op in ('WRITE','READ','CHECK'):record(op,'241',site+'/t5/'+file,'[C07][C16]')
    for forbidden in ('CONTROL.json','once'):
        record('FORBID','241',site+'/t5/'+str(D.parent.relative_to(T).as_posix())+'/'+forbidden,'No control in software attempt [C01]')
    lines+=['\x60'*3,'\x60'*3+'claims']
    for i,(file,h) in enumerate(refs.values(),1):
        lines.append(f'C{i:02} | sha | '+u.keypath(T/file)+' | '+h)
    for i,(file,h) in enumerate(fixed.items(),13):
        lines.append(f'C{i:02} | exec | '+u.keypath(file)+' | '+h)
    lines.append('\x60'*3)
    return ('\n'.join(lines)+'\n').encode('utf-8')
def check_slot():
    when=datetime.fromisoformat('2000-01-01T00:00:02+08:00')
    s=b'DT29O_SLOT P12_DT_INSTALL_29O01 P12_DT_29O_AUDIT01 1 180 2000-01-01T00:00:01+08:00 2000-01-01T00:00:03+08:00 [C01]'
    eq('fictional grammar only',u.slot(s,when)==(z.KEY,180),True)
    for key,test,expect in [('end excluded',s.replace(b'00:03+',b'00:02+'),'outside-slot'),
            ('duplicate',s+b'\n'+s,'registration-count'),('wrong instance',s.replace(b'01 1 180',b'01 2 180'),'slot')]:
        seen='not rejected'
        try:u.slot(test,when)
        except ValueError as err:seen=str(err)
        eq(key,seen,expect)
    tree=ast.parse((D/'issue_o.py').read_bytes())
    fun=next(node for node in ast.walk(tree) if isinstance(node,ast.FunctionDef) and node.name=='independent')
    eq('challenge cannot supply response',sum(isinstance(v,ast.Name) and v.id=='_untrusted_comparison' for v in ast.walk(fun)),0)
    eq('callback source',sorted({v.func.id for v in ast.walk(fun) if isinstance(v,ast.Call) and isinstance(v.func,ast.Name)}),['resolve','verify_attachment'])
