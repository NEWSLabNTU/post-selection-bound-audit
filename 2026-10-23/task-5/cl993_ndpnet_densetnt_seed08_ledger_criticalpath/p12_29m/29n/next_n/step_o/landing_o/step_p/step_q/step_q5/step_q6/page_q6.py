"""Private PC-only access sheet for the fresh software sequence. Never issues."""
from pathlib import Path
from hashlib import sha256
import sys,json,re,subprocess,ast
F=Path(__file__).resolve().parent
sys.path.insert(0,str(F))
if sha256((F/'prepare_instance_q6.py').read_bytes()).hexdigest()!='ba5e914efb7173b6e8755bb24933be205a77ec864e1548eb2f631eea229d453e':raise ValueError('loader')
import prepare_instance_q6 as init
D=init.I
T=init.T5
ISSUER=init.issuer
sha,eq=init.sha,init.eq
z=x=p=j=u=None
def source():
    refs={"C0":["cl_mainline_coord_resume_20261226/takeover/P12_REAL_ADMISSION_29Q6.md","679d4c2eff3d9b8758260ade3ddd281efc297514fe62a1ff7ef93f948017282b"],"CR":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_REAL_ADMISSION_29Q6.txt","d35677d98b5b404fc92fb9844c6811cbb16ed34843f1d6250897d21bdead84b1"],"C7296":["cl_mainline_coord_resume_20261226/takeover/P12_AUDIT_29O.md","a50a4ce6db4d5acfd6ac6085fae9cdbdc2e576f13bd6addf68499d784da97c13"],"C7297":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_AUDIT_29O.txt","51ea966ba9ade49caf17ea45ff9b575d5aa2e80dec7b607bcddaf11b9723524a"],"C7691":["cl_mainline_coord_resume_20261226/takeover/P12_CALL_FIX_29Q5.md","6d0ca2a492a3561186763e9d3ab81a81d1d484f99334a4ed5b591de4a58208ce"],"C7692":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_CALL_FIX_29Q5.txt","3e8612965c34cdca2fb227c416d2951e0e936d7fa96e7d687addc16db32ccb29"],"C6303":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_q5/work/variant/SOFTWARE.tsv","c276ebabf20123aea603f76ae17ad7995dce700d6fa89bf580c4eda951e33f52"],"original":["cl131_post_seed2_tools/phase_b/ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"C7012":["cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"C7013":["cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"C7763":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_q5/records/software.json","2ead6c5ce498fcbca90bd1654bfef45c5fed113b5120bf932fe88b352e9746db"],"C7783":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_q5/records/software_checks.txt","2c2580fcf57fd7c91942bf2dd06dce696bf30c4cac9a9fae6e7e2788255a7dcc"]}
    for k,(name,h) in refs.items():init.fixed(T/name,h,k)
    return refs
def script_set(root):
    items={D/'issue_o_r2.py':ISSUER,D/'contact_o.py':u.ENTRY,root/'ssh_log.py':j.BASE,root/'INSTALL_29Q5.sh':j.PIN}
    items.update({D.parent/name:h for name,h in z.PINS.items()})
    return items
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
       'Review release 07 and discipline v4 [C09][C10]. Only a later separately authenticated duty order and active allocator handoff may invoke the holder entry [C01][C02][C03][C04][C09][C10][C13].',
       'P12_DT_INSTALL_29Q05 and P12_DT_29Q_AUDIT05, sequence 1, software only, 180 seconds [C01][C03][C13][C14]. Exclusive local audit. The application does not issue a grant or call the business entry [C01][C03][C11][C12][C13][C14][C15][C16].',
       'Retain the full request, both streams, metadata, index, wait and registration. A normal wrapper exit is insufficient. A collision, timeout, missing or inconsistent record stops this attempt [C08][C14][C15][C17][C18].',
       'Do not open research material. The only new site contents are the registered software files in the new private tree [C05][C07][C16][C21].',
       'SUPERSEDED-OK ssh_log.py Exact original PC instance in the new domain. Shared reference for byte comparison only [C08][C15].',
       'SUPERSEDED-OK issue_o_r2.py Only this reviewed local copy is bound to the new instance [C01][C11][C13].',
       chr(96)*3+'access']
    def record(action,where,what,comment):
        lines.append(action+' | '+where+' | '+str(what)+' # '+comment)
    for i,(file,h) in enumerate(fixed.items(),13):
        tag='[C%d]'%i
        path=u.keypath(file)
        record('RUN','241' if file==root/'INSTALL_29Q5.sh' else 'pc',path,tag)
        for act in ('READ','CHECK'):record(act,'pc',path,tag)
    for f in ('prepared.json','ssh_log'):
        record('READ','pc',u.keypath(root/f),'[C17][C19]')
    for name in (u.DOC,u.RC,'attested_r2.json','draft_r2.sha'):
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
    site='/home/thsxw/P12_DT_29Q05'
    record('READ','241','/home','Direct parent only [C16]')
    record('READ','241',site,'Own new directories only [C16]')
    record('WRITE','241',site,'New tree only [C16]')
    record('WRITE','241','/dev/null','Help stdout and stderr only, no persistent allocation [C16]')
    rows=ts.decode('ascii').splitlines()
    eq('registered files',len(rows),56)
    for line in rows:
        file,n,h=line.split('\t')
        for op in ('WRITE','READ','CHECK'):record(op,'241',site+'/t5/'+file,'[C07][C16]')
    for forbidden in ('CONTROL.json','once'):
        record('FORBID','241',site+'/t5/'+str(init.D5.parents[4].relative_to(T).as_posix())+'/'+forbidden,'No control in software attempt [C01]')
    lines+=['\x60'*3,'\x60'*3+'claims']
    for i,(file,h) in enumerate(refs.values(),1):
        lines.append(f'C{i:02} | sha | '+u.keypath(T/file)+' | '+h)
    for i,(file,h) in enumerate(fixed.items(),13):
        lines.append(f'C{i:02} | exec | '+u.keypath(file)+' | '+h)
    lines.append('\x60'*3)
    return ('\n'.join(lines)+'\n').encode('utf-8')
def prepare():
    with x.locked() as (root,user):
        z.opening(root,user)
        support=u.section(user)
        with p.held(support,user):
            page=access(root,user)
            lines=page.decode('utf8').splitlines()
            eq('execution roles',sum(' | exec | ' in row for row in lines),10)
            eq('binding roles',sum(' | sha | ' in row for row in lines),12)
            eq('access',sum(r.startswith(('READ |','WRITE |','CHECK |','NOWRITE |','RUN |','FORBID |')) for r in lines),250)
            eq('no business',sum(r.startswith('FORBID |') for r in lines),2)
            eq('current revision',all(any(n in row for row in lines) for n in
                (u.DOC,u.RC,'attested_r2.json','draft_r2.sha')),True)
            eq('unused',all(init.absent(support/k) for k in (u.DOC,u.RC,'attested_r2.json','draft_r2.sha')),True)
            p.write(support/u.DOC,page,user)
            eq('readback',x.read(support,user,u.DOC)==page,True)
            p.write(support/'draft_r2.sha',sha(page).encode('ascii'),user)
            print('PREPARED ORIGINAL PRIVATE PAGE')
def gate():
    z.flags()
    with x.locked() as (root,user):
        z.opening(root,user)
        support=u.section(user)
        with p.held(support,user),p.held(support/u.DOC,user,False):
            h=x.read(support,user,'draft_r2.sha').decode('ascii')
            eq('separate prior record',sha((support/u.DOC).read_bytes())==h,True)
            eq('original receipt unused',(support/u.RC).exists(),False)
            v=subprocess.run([sys.executable,'-B','-X','utf8',str(T/'cl958_reviewer_tools_v6/r3/gate_all.py'),
                str(support/u.DOC),'--t5',str(T),'--expect-sha',h],capture_output=True,stdin=subprocess.DEVNULL)
            for k,b in [('out',v.stdout),('err',v.stderr),('exit',str(v.returncode).encode('ascii'))]:
                p.write(support/('gate_r2.'+k),b,user)
            lines=v.stdout.decode('utf8','replace').splitlines()
            summary=[m.groups() for s in lines if (m:=re.fullmatch('SUMMARY entries=([0-9]+) refusals=([0-9]+)',s))]
            print('access counts',summary)
            if v.returncode:
                print('failure category only',[(i+1,s.split()[0]) for i,s in enumerate(lines) if s.startswith(
                    ('REFUSE','ERROR','FAIL','P1:','P2:','ACCESS','SUPERSEDED','COMMIT'))])
            eq('v6 execution',v.returncode,0)
            eq('access check',len(summary)==1 and summary[0][1]=='0',True)
            with x.inherited(support/u.RC,user,False):
                ack=(support/u.RC).read_bytes()
            obs=ack.decode('utf8').splitlines()
            eq('receipt',obs[-1],'RESULT: PASS')
            eq('correspondence',obs[1]=='draft sha256 after fill: '+h,True)
            eq('actual exec roles',sum(' exec ' in row and 'MATCH' in row for row in obs),10)
            p.write(support/'attested_r2.json',j.wire(dict(document=h,receipt=sha(ack),issuer=ISSUER)),user)
            u.verify_attachment(user,root,ISSUER)
            eq('all ten original roles plus private receipt',True,True)
            z.opening(root,user)
    print('EXCLUSIVE SOFTWARE AUDIT ATTACHMENT PASS. No launch, no reservation.')
if __name__=='__main__':
    try:
        init.fixed(Path(__file__),sys.argv[1],'self')
        u,cfg=init.setup()
        z,x,p,j=u.z,u.x,u.p,u.j
        if sys.argv[2:]==['prepare']:prepare()
        elif sys.argv[2:]==['gate']:gate()
        else:raise ValueError('invocation')
    except BaseException as err:
        print('HALT',type(err).__name__,getattr(err,'winerror',None))
        raise SystemExit(1)