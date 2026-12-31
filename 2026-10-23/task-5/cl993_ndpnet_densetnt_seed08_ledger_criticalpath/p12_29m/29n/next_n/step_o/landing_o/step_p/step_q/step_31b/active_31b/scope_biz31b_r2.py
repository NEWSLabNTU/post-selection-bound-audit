"""Original holder. Construct and have v6 independently review the private annex.
The attachment generator has no service or issuance. All resulting bytes are confined to protected owner storage.
"""
import ast, hashlib, json, os, re, subprocess, sys
from pathlib import Path, PurePosixPath
T=Path(__file__).resolve().parent.parents[9]
def sha(b):return hashlib.sha256(b).hexdigest()
def pc(path):return 'T5\\'+str(path.relative_to(T))
def require(b,f):
    if not b:raise ValueError(f)
def roles(mapping):
    # Only constant declarations of the installed anchor. PurePosixPath never opens them.
    source,mass,h=mapping['anchor_n.py']
    blob=(T/source).read_bytes()
    require(len(blob)==mass and sha(blob)==h,'anchor')
    nodes=[z for z in ast.parse(blob).body if z.lineno in (8,14,15,25,26,27,28,45,47,49)]
    require([z.lineno for z in nodes]==[8,14,15,25,26,27,28,45,47,49],'layout')
    module=ast.Module(nodes,type_ignores=[])
    require(all(isinstance(c.func,ast.Name) and c.func.id=='Path' for c in ast.walk(module)
                if isinstance(c,ast.Call)),'declaration')
    ns=dict(Path=PurePosixPath,__builtins__={})
    exec(compile(module,'<registered constant expressions>','exec'),ns)
    expected=['native','cache','features']+[n+'.'+k for n in ('20261006','20261007','20261008')
                                            for k in ('manifest','index','stream')]
    require(list(ns['FIXED'])==expected,'roles')
    loc={'close':ns['CLOSE'],**ns['FIXED']}
    require(len(set(loc.values()))==13 and all(y.is_absolute() and '..' not in y.parts for y in loc.values()),'origin')
    return loc,(T/source,h)
def compose(*,ctx,book,b,root,support,safe,cmd,body,driver,me):
    a=ctx['local_port']
    j=a.j
    subfolder,digest=json.loads(ctx['data']['C7790'])['files']['SOFTWARE.tsv']
    tsv=a.O/subfolder
    table=tsv.read_bytes()
    require(sha(table)==digest==a.pins['SOFTWARE.tsv'],'software-manifest')
    rows=[(k,int(n),h) for k,n,h in [v.split('\t') for v in table.decode('ascii').splitlines()]]
    require(len(rows)==len(set(k for k,_,_ in rows))==61,'manifest')
    loc,anchor=roles({Path(k).name:(k,n,h) for k,n,h in rows})
    fixed={k:(T/f,h) for k,(f,h,mode) in ctx['pairs'].items() if mode=='exec'}
    require(len(fixed)==ctx['exec_count'] and fixed['C7955']==(a.D/'port_31b.py',b.ENTRY),'executors')
    fixed.update({'C01':(root/'ssh_log.py',j.BASE),'C02':(safe/'reviewed_command.sh',sha(cmd)),
                  'C03':driver,'C04':me})
    checks={'C05':(safe/'ordered_binding.json',sha(body)),'C06':(ctx['order'],ctx['grant']),
            'C07':(ctx['ack'],ctx['rc']),'C08':anchor,'C09':(safe/'approved_control.json',ctx['control']),
            'C10':(safe/'review_plan.txt',ctx['plan']),'C11':(tsv,digest),
            'C12':(a.O/'install_ready'/'issue_o_r2.py',a.dt.bridge.SW_ISSUER)}
    for k in ctx['premises']:
        name,h,_=ctx['pairs'][k]
        checks[k]=(T/name,h)
    quote=chr(96)*3
    require(re.fullmatch(r'C[0-9]+ \| plan \| [A-Za-z0-9._-]+',ctx['plan_row']),'plan reference')
    require('C8264' in checks and 'C7828' in checks and 'C7829' in checks,'signed prefix')
    text=['# DenseTNT P12 holder scope for the single duty assignment [C06][C07]',
          'Tier 1 - Current control and foreground parent in the original protected account [C06][C7955].',
          'Action: run',
          'P12_DT_31B01 control-supervise P12_DT_31B_AUDIT01 sequence 2 [C06][C7955][C01].',
          'DT31B1_BIND '+sha(body)+' '+sha(cmd)+' [C05][C02]',
          'DT31B1_TARGET '+pc(root/'CONTROL_AND_RUN.sh')+' [C02][C7955]',
          'Original wrapper bound to the isolated instance and retained input [C01][C02][C06][C7864].',
          'Foreground timeout 172800 seconds, numerical single thread and CPU placement from the independent projection [C06][C7954][C7955].',
          'Only the metered process may set up the six direct numerical workers before input [C7600]. Each has one private duplex endpoint and no further launch authority [C06][C7856].',
          'The signed software admission and verified installation precede this second operation [C7828][C7829][C06][C12][C7955].',
          'The approved raw inputs are the fixed administrative closure and twelve unlabelled roles under the registered reader [C06][C08][C7856].',
          'No change of permissions, label read, extra role, early observation, release, retry or recovery is authorized [C06][C07].',
          'The original custodian retains both streams, registration, typed exit, readback and complete journal [C01][C7955][C7864].',
          'SUPERSEDED-OK ssh_log.py Exact approved separate instance. The shared baseline is a software reference [C01][C06][C7296].',
          'The independent echo governs the original placement and resource commitment [C7868][C7954].',
          'SUPERSEDED-OK dt_book_29q_r2.py Shared fixed source definitions only. Current assignment is dt_book_31b.py [C06][C7954].',
          'SUPERSEDED-OK issue_o_r2.py Existing signed installation identity only. No repeated issue [C12][C7828][C7829].',
          'A failed supervisor may check only the fixed failed marker for a limited terminal reason [C7856].',
          'The first signed software has been read back under this specific assignment ['+ctx['plan_row'].split()[0]+'][C06][C8264].',
          'SUPERSEDED-OK dt_book_29q5.py Retained constant source only. Actual projection uses dt_book_31b.py [C06][C7954].',
          'DT31B1_PC_PROOF '+checks['C9013'][1]+' '+checks['C9014'][1]+' [C9013][C9014][C7600]',
          'SUPERSEDED-OK port_31b.py The original module authenticates the original binding. The supplemental PC entry checks the second pair and invokes the approved command once [C7600][C7955][C9012][C9013].',
          quote+'access']
    seen=set()
    def add(act,host,path,comment):
        key=act,host,str(path)
        if key in seen:return
        require(not any(t in key[2] for t in ('\n','\r','|','#')),'role format')
        text.append(' | '.join(key)+' # '+comment)
        seen.add(key)
    # Retain the signed command's exact access rows. Scope of coordinator records
    # remains read only here: the holder writes exclusively inside its private domain.
    page=ctx['doc'].decode('utf-8-sig')
    for row in page.split(quote+'access\n',1)[1].split(quote,1)[0].splitlines():
        if not row.strip():continue
        act,where,name=[s.strip() for s in row.split('#',1)[0].split('|')]
        if where=='pc' and act=='WRITE':continue
        add(act,where,name,'Operative order and its fixed literal audit [C06]')
    for label,(path,identity) in {**fixed,**checks}.items():
        require(path.resolve()==path and sha(path.read_bytes())==identity,'bound '+label)
        tag='['+label+']'
        if label in fixed:
            add('RUN','241' if label in {'C02','C7856','C7860','C7861'} else 'pc',pc(path),tag)
        for act in ('READ','CHECK'):add(act,'pc',pc(path),tag)
    for f,h,kind in ctx['pairs'].values():
        add('READ','pc',pc(T/f),'Named administrative source or frozen program [C06]')
    for f,h in book.old.P.values():
        add('READ','pc',pc(T/f),'Bound dispatch input [C7954]')
    for src,h in json.loads(ctx['data']['C7790'])['files'].values():
        add('READ','pc',pc(a.O/src),'Frozen variant or software source [C7790]')
    for path in (root,support,safe,safe/'records',root/'ssh_log',root/'prepared.json',
                 root/'INSTALL_31B1.sh',root/'issued1.json',root/'registration1.json',
                 root/'wait1.json',root/'retained1.json',root/'outer1.err'):
        add('READ','pc',pc(path),'Owner-only history and exact placement [C7955][C7864]')
    for path in (support/a.PAGE,support/a.ACK,safe/'reviewed_command.sh',safe/'ordered_binding.json',
                 safe/'approved_control.json',safe/'review_plan.txt',safe/'verified.json',
                 safe/'records',safe/'records'/'v6.out',safe/'records'/'v6.err',safe/'records'/'v6.exit'):
        for act in ('READ','WRITE'):add(act,'pc',pc(path),'Exclusive custody and retained checks [C03][C04]')
    for filename in ('issued2.json','CONTROL_AND_RUN.sh','registration2.json','wait2.json',
                     'retained2.json','outer2.out','outer2.err','unresolved2.json','ssh_log/index.jsonl'):
        for act in ('READ','WRITE'):add(act,'pc',pc(root/filename),'Original chain [C01][C7955][C7864]')
    for seq in (1,2):
        place=root/'ssh_log'/j.serial(seq)
        for path in [place]+[place/n for n in sorted(j.FILES)]:
            for act in (['READ'] if seq==1 else ['READ','WRITE']):
                add(act,'pc',pc(path),'Original enclosed journal [C01][C7864]')
    original=support/'business31b'
    for rel in ('approved_control.json','ordered_binding.json','reviewed_command.sh','records/driver.post','records/inflight.post'):
        add('READ','pc',pc(original/rel),'Verify unchanged prior bytes and custody [C7600][C9012][C9013]')
    add('READ','pc',pc(root/'outer1.out'),'First occupancy name only [C7955]')
    require(cmd.startswith(b'nvidia-smi --help >/dev/null 2>&1 || exit $?\n'),'device-help')
    require(('WRITE','241','/dev/null') in seen and ('NOWRITE','241','/dev/null') not in seen,'device-scope')
    add('READ','pc',pc(book.D/'dt_book_29q_r2.py'),'Shared immutable definitions [C7954]')
    add('READ','pc',pc(book.D/'dt_book_29q5.py'),'Historical index, original placement and common pins [C7954]')
    add('READ','pc',pc(book.H/'stderr.txt'),'Pinned empty error stream [C7954]')
    for number,_,_,_,_ in book.other:
        require(type(number) is str and len(number)==64,'peer admin binding')
    for i in (12990,12989):
        add('READ','pc',pc(book.H.parent/(str(i)+'_10.4.42.241')/'stdout.txt'),'Bound peer state, no peer contact [C7954]')
    for path,h in json.loads(ctx['data']['C7870']):
        add('READ','pc',pc(T/path),'Software reference [C7870]')
    for path in (safe,driver[0].parent/'PLAN_BIZ31B_r2.txt',driver[0].parent/'records'/'commands_biz31b_r2.json',
                 driver[0].parent/'notice_biz31b.py'):
        add('READ','pc',pc(path),'Local admission records [C03][C04]')
    add('WRITE','pc',pc(safe),'Exclusive scopes only [C03]')
    add('READ','pc',sys.executable,'Held original Windows interpreter and runtime [C06]')
    for n in ('biz31b_r2.pre','biz31b_r2.post','biz31b_notice.pre','biz31b_notice.post'):
        for act in ('READ','WRITE'):add(act,'pc',pc(driver[0].parent/'records'/n),'Public administrative state only [C03]')
    for f in ('gate_all.py','commit_gate.py','README_v6.md'):
        add('READ','pc',pc(T/'cl958_reviewer_tools_v6/r3'/f),'Local reviewer tools [C04]')
    # The installed tree and source roles are just literal addresses on this PC.
    control=[v[2] for v in seen if v[0:2]==('WRITE','241') and v[2].endswith('/CONTROL.json')]
    require(len(control)==1,'placement')
    dest=PurePosixPath(control[0]).parent
    rel=Path(a.dt.r.REL)
    require(str(dest).endswith('/t5/'+rel.as_posix()),'tree')
    site=dest.parents[len(rel.parts)-1]
    require(site.name=='t5','root')
    for name in ('gate_all.py','commit_gate.py'):
        add('CHECK','pc',pc(T/'cl958_reviewer_tools_v6/r3'/name),'Reviewer program [C04]')
    for name,weight,digest in rows:
        for act in ('READ','CHECK'):add(act,'241',site/name,'Exact installed code under manifest [C11][C7860]')
    for role,path in loc.items():
        for act in ('READ','CHECK','NOWRITE'):
            add(act,'241',path,'Input '+role+' under original fixed reader [C08][C7856]')
    for q in [dest/'CONTROL.json',dest/'once',*[dest/'once'/k for k in a.dt.MARKS]]:
        for act in ('READ','WRITE'):add(act,'241',q,'Exact original admin role at its applicable stage [C7856][C7860]')
    add('READ','241','/proc','Only the frozen supervisor resource checks [C7856]')
    for path in ('/proc/self/stat','/proc/self/statm','/proc/self/status','/proc/stat'):
        add('READ','241',path,'Original measurement from the authorized process [C7856]')
    # These descriptors are created before business entry by the metered child.
    add('READ','241','/proc/self','Current process and verified direct team only [C7600][C06][C7856]')
    # The reviewed request and its four role links are bound before emission.
    for field in ['receipt.intent','context.json','driver.pre','driver.post','active.json','scope.json','admission.post','inflight.post']:
        for op in ('READ','WRITE'):add(op,'pc',pc(safe/'records'/field),'Role-specific original admin custody [C03][C04]')
    text.extend([quote,quote+'claims'])
    for collection,kind in ((fixed,'exec'),(checks,'sha')):
        for k,(path,h) in collection.items():text.append(k+' | '+kind+' | '+pc(path)+' | '+h)
    text.append(quote)
    draft=('\n'.join(text)+'\n').encode('utf-8')
    current,linked=cited(draft=draft,source=ctx['doc'],plan_row=ctx['plan_row'],port=a)
    require(len(linked)==12,'citation coverage')
    return current,len(fixed),len(seen)

def gate(*,a,root,support,safe,user,raw,nexec,naccess):
    p,x,j=a.p,a.x,a.j
    rec=safe/'records'
    page,ack=support/a.PAGE,support/a.ACK
    require(not page.exists() and not ack.exists(),'unused')
    p.write(page,raw,user)
    pin=sha(raw)
    with p.held(page,user,False):
        require(page.read_bytes()==raw,'before')
        run=subprocess.run([sys.executable,'-B','-X','utf8',str(T/'cl958_reviewer_tools_v6/r3/gate_all.py'),
                    str(page),'--t5',str(T),'--expect-sha',pin],stdin=subprocess.DEVNULL,capture_output=True)
        for code,data in [('out',run.stdout),('err',run.stderr),('exit',str(run.returncode).encode('ascii'))]:
            p.write(rec/('v6.'+code),data,user)
        require(run.returncode==0,'v6')
        z=run.stdout.decode('utf-8').splitlines()
        require([u for u in z if u.startswith('SUMMARY entries=')]==[
            'SUMMARY entries='+str(naccess)+' refusals=0'],'v6-access')
        with x.inherited(ack,user,False):
            ref=ack.read_bytes()
        r=ref.decode('utf-8-sig').splitlines()
        require(r[-1]=='RESULT: PASS' and r[1]=='draft sha256 after fill: '+pin and
                sum(' exec ' in row and row.endswith('MATCH') for row in r)==nexec and page.read_bytes()==raw,'v6-receipt')
    return pin,sha(ref)


"""Original holder: current 31B01 page citation assembly.
No I/O. No old file, booking, admission, reviewer or transport call.
The next verified dispatch must independently authenticate the actual new port,
its module location, claims, program pins, grant, and the generated draft.
"""
import re
from pathlib import Path

PAGE='DT_CONTROL_ACCESS_31B1_r2.md'
ACK='CLAIMS_DT_CONTROL_ACCESS_31B1_r2.txt'
ROLE=('DenseTNT','control-supervise','P12_DT_31B01','P12_DT_31B_AUDIT01',2)
FENCE=chr(96)*3

def require(ok,field):
    if not ok:raise ValueError(field)

def layout(port):
    require((port.PAGE,port.ACK)==(PAGE,ACK),'assigned pair')
    require(ACK=='CLAIMS_'+Path(PAGE).stem+'.txt','adjacency')
    require(port.EXPECTED==ROLE and port.TIMEOUT==172800 and port.WALL==86400,'account role')
    require((port.MAX_BYTES,port.MAX_INODES)==(64<<20,64),'ceilings')

def cited(*,draft,source,plan_row,port):
    """Work on a newly assembled, unissued draft for the signed new program.
    Source is the independently authenticated public dispatch, never a private page.
    The plan row is copied literally from its claims block. Leave each access path,
    the declared roles and the original command binding untouched.
    """
    layout(port)
    require(type(draft) is bytes and type(source) is bytes and type(plan_row) is str,'sources')
    require(b'\r' not in draft and draft.endswith(b'\n'),'serialization')
    public=source.decode('utf-8-sig').split(FENCE+'claims\n',1)[1].split(FENCE,1)[0].splitlines()
    require(public.count(plan_row)==1 and re.fullmatch(r'C[0-9]+ \| plan \| [A-Za-z0-9._-]+',plan_row),'dispatch plan')
    tag=plan_row.split()[0]
    mark='['+tag+']'
    lines=draft.decode('utf-8').splitlines(keepends=True)
    require(lines[-1]==FENCE+'\n' and lines.count(FENCE+'claims\n')==1,'claims')
    boundary=lines.index(FENCE+'claims\n')
    require(all(not line.startswith(tag+' | ') for line in lines[boundary+1:]),'fresh plan')
    access=lines[lines.index(FENCE+'access\n')+1:boundary-1]
    for name in (PAGE,ACK):
        for act in ('READ','WRITE'):
            require(sum(row.startswith(act+' | pc | ') and row.split('#',1)[0].rstrip().endswith('\\'+name)
                        for row in access)==1,'private pair')
    for old in ('DT_CONTROL_ACCESS_Q5.md','CLAIMS_DT_CONTROL_ACCESS_Q5.txt','DT_CONTROL_ACCESS_Q5_r3.md','CLAIMS_DT_CONTROL_ACCESS_Q5_r3.txt'):
        require(all(not s.split('#',1)[0].rstrip().endswith('\\'+old) for s in access),'retired page')
    # Match the actual affected descriptions, independent of line offsets in the new order.
    fragments=(('A failed supervisor may check only the fixed failed marker',1),
               ('First occupancy name only',1),('Exclusive scopes only',1),
               ('Public administrative state only',8),('Only the frozen supervisor resource checks',1))
    updated=lines.copy()
    changed=[]
    for fragment,count in fragments:
        group=[i for i,line in enumerate(lines[:boundary]) if fragment in line]
        require(len(group)==count,'cited role count')
        for i in group:
            row=lines[i]
            start=row.index(fragment)
            pos=row.index('[C',start)
            require(mark not in row and i not in changed and
                    (i<lines.index(FENCE+'access\n') or row.index('#')<start),'citation position')
            updated[i]=row[:pos]+mark+row[pos:]
            require(updated[i].replace(mark,'',1)==row,'reversible')
            changed.append(i)
    require(len(changed)==12,'twelve citations')
    updated.insert(-1,plan_row+'\n')
    return ''.join(updated).encode('utf-8'),tuple(i+1 for i in sorted(changed))
