"""PC-only new software audit. Does not invoke a wrapper, create an issue, or inspect another domain."""
from pathlib import Path
from hashlib import sha256
from contextlib import redirect_stdout,redirect_stderr
from io import StringIO
import sys,os,json
D6=Path(__file__).resolve().parent
D5=D6
W=D5/'work'
T5=D5.parents[8]
I=W/'install_ready'
ref={"C7014":["cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"C7012":["cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"C7013":["cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"C7015":["cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json","e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"],"C7296":["cl_mainline_coord_resume_20261226/takeover/P12_AUDIT_29O.md","a50a4ce6db4d5acfd6ac6085fae9cdbdc2e576f13bd6addf68499d784da97c13"],"C7297":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_AUDIT_29O.txt","51ea966ba9ade49caf17ea45ff9b575d5aa2e80dec7b607bcddaf11b9723524a"],"C7691":["cl_mainline_coord_resume_20261226/takeover/P12_CALL_FIX_29Q5.md","6d0ca2a492a3561186763e9d3ab81a81d1d484f99334a4ed5b591de4a58208ce"],"C7692":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_CALL_FIX_29Q5.txt","3e8612965c34cdca2fb227c416d2951e0e936d7fa96e7d687addc16db32ccb29"],"C7795":["cl_mainline_coord_resume_20261226/takeover/P12_REAL_ADMISSION_29Q6.md","679d4c2eff3d9b8758260ade3ddd281efc297514fe62a1ff7ef93f948017282b"],"C7796":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_REAL_ADMISSION_29Q6.txt","d35677d98b5b404fc92fb9844c6811cbb16ed34843f1d6250897d21bdead84b1"],"C7763":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b02/records/software.json","68e91d0baf925983004fcea33d8ecea08feb229720116b2ca23af5704ea7b7a9"],"C7783":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b02/records/software_checks.txt","9140e69c725e07f336a214691b148cbb814cf51a79b678bb55bf60645db0141e"],"C7785":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b02/build_31b02.py","256156a9e67eb16716602e38d8b7895b3309b6849700f9b616c63ae4f8fa33d8"],"C7784":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b02/records/build_31b02.pre","3db462eea8e84ab89656a5f514d0828e361538932b7f437bed8a01cc8e1da712"],"C7791":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b02/records/build_31b02.post","f033ecc34e0df7222a5878f42e9b891ce81b298d70ee7d111c6ba66593c10a8b"],"C7761":["cl_mainline_coord_resume_20261226/takeover/records/owner_DT_ND_TERM_31A.json","4a1e0aef702ae6c544e1fc2f94b646a938c82fff2e8480f087047da960eff849"],"C7762":["cl_mainline_coord_resume_20261226/takeover/DT_TERM_31B_r2.md","e27f6432b51b313063864c614e329d534b1fc77a0d805776c5bb4c2a1665769e"],"C7189":["cl131_post_seed2_tools/phase_b/ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"C7770":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b02/work/variant/SOFTWARE.tsv","caa5db3e06b64945d4fc4c5b5a872ec3b824965c53c6505c09cd38021a419bf9"],"C7771":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b02/work/install_ready/contact_o.py","f8d329edc7da5d256dd38d399b209b9be927017d1d3ce7e7b2cf02ad974e8421"],"C7772":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b02/work/control_o.py.in","8a8ce704e0e045c36d484c9c73c8e6b8054a77ee017fe72b2d41361076269415"],"C7773":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b02/work/custody_o.py","dcec562494eca3b640cc1568f0a1e26b7897dd7719615cfddd82991311a309f3"],"C7774":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b02/work/install_o.py.in","30a2291acbe2b1bb0fc8b8f1a18d9e5264f4d984087cabda81b4bb73bccec708"],"C7775":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b02/work/install_ready/issue_o_r2.py","3175f4c6caf3bbec1d3fe43624d76e257b5ef0cbfc7990805af5b77cfd9534f6"],"C7776":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b02/work/journal_o.py","0705aa7b747625a9c7fbbc24d8c50cb2b572d5bb248d7445b8bf3ff10fa5f2ea"],"C7777":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b02/work/variant/launch_dense.py","066aebcced029e8c7fcea1702facdf565f4bc0232a427dc7c98f562ebb6283f0"],"C7778":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b02/work/pack_o.py","44e6e296589e85cca8919c780a2857bf45ded102a4c5c5a33eb9d1909ca2c610"],"C7779":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b02/work/private_o.py","882377793d0d30fa257d5ceda589b4dea15730c65bd3c8754bb68af8d9182fc9"],"C7780":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b02/work/seal_o.py","df87bb98ffad275a8eaff5dbe9d942d1c2e253ac3878b4fc94d995014ff30cba"],"C7781":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b02/work/software_o.py","b9b48bbf7497d18aa0f94a8333562f229135612e37874bb5bfee051986fb90f7"],"C7782":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b02/work/tree_o.py","bc3bc30f2f4ff3070d2b170ccf543c0b007087cc2991e8985f58897bf10e112d"],"C0":["cl_mainline_coord_resume_20261226/takeover/DT_INSTALL_31B2_r2.md","4f2e7166fd796c4aa64d1ec0284314ace343e12b0982a4e8e769337de5b78c68"],"CR":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_DT_INSTALL_31B2_r2.txt","eba64aed557fdca3e8791c87e0b330ad6054d6c4126057651df3ff9454a0bdc4"]}
issuer=ref['C7775'][1]
step='start'
def sha(b):return sha256(b).hexdigest()
def eq(k,a,b):
    print(k,'observed=',a,'expected=',b,flush=True)
    if type(a)!=type(b) or a!=b:raise ValueError(k)
def valid(b,h):
    return type(b) is bytes and type(h) is str and len(h)==64 and sha(b)==h
def fixed(f,h,label):
    b=f.read_bytes()
    eq(label,f.resolve(strict=True)==f and valid(b,h),True)
    return b
def setup():
    global step
    step='reference'
    documents={}
    for k in ['CR','C0']+[x for x in ref if x not in ('CR','C0')]:
        name,pin=ref[k]
        documents[k]=fixed(T5/name,pin,k)
    for k,v in [('C0','CR'),('C7296','C7297'),('C7691','C7692'),('C7795','C7796')]:
        lines=documents[v].decode('utf-8-sig').splitlines()
        eq('correspondence '+k,lines[1]=='draft sha256 after fill: '+ref[k][1] and lines[-1]=='RESULT: PASS',True)
    eq('in-memory negative',valid(documents['C7775']+b' ',issuer),False)
    eq("public claims count",len(ref)-2,31)
    eq("original file count",len(documents["C7770"].splitlines()),61)
    step='software'
    cfg=json.loads(documents['C7763'])
    eq('local role count',len(cfg['files']),17)
    for name,(rel,h) in cfg['files'].items():fixed(W/rel,h,'static '+name)
    eq('issuer',cfg['issuer']==issuer and cfg['contact']==ref['C7771'][1],True)
    eq('attempt',cfg['attempt']=='P12_DT_INSTALL_31B02' and cfg['domain']=='P12_DT_31B_AUDIT02',True)
    eq('declared budget',(cfg['forecast_at_4096']<=4<<20 and cfg['software_nodes']<=256),True)
    eq('wire software fields',(cfg['software'],cfg['transport'],cfg['software_nodes']),(485105,340316,126))
    eq('exact transmission source',documents['C7783'].decode('utf8').splitlines()[76]=='PC candidate 340316 '+cfg['request'],True)
    eq('fixed environment',Path(sys.executable)==T5/'cl_mainline_coord_resume_20261226/takeover/p12_dt_runtime_29n/py312/Scripts/python.exe',True)
    sys.path.insert(0,str(I))
    import issue_o_r2 as u
    u.z.flags()
    eq('origin',Path(u.__file__)==I/'issue_o_r2.py' and u.T==T5,True)
    eq('source',u.z.ATTEMPT==cfg['attempt'] and u.j.DOMAIN==cfg['domain'] and
        u.j.BASE==cfg['wrapper'] and u.j.PIN==cfg['request'],True)
    return u,cfg
def absent(path):
    try:os.lstat(path)
    except FileNotFoundError:return True
    return False
def prepare():
    global step
    u,cfg=setup()
    p,j,z,x=u.p,u.j,u.z,u.x
    step='new-only'
    user=p.s.owner()
    root=p.private_root(user)
    support=u.section(user)
    eq('fixed local domain',root.parent==W and support.parent==W and root!=support,True)
    empty=absent(root)
    eq('fresh instance',empty,True)
    eq('support available',absent(support),True)
    captured=StringIO()
    if empty:
        step='exclusive-creation'
        with redirect_stdout(captured),redirect_stderr(captured):
            p.main()
    step='holder-check'
    with x.locked() as (actual,who):
        eq('current-holder',actual==root and who==user,True)
        data=z.opening(actual,who)
        eq('full payload',len(data)==cfg['transport'] and sha(data)==cfg['request'],True)
        eq('original check',sha(x.read(actual,who,'ssh_log.py'))==cfg['wrapper'],True)
        eq('empty audit',x.history(root/'ssh_log',user,0)==([],b''),True)
        step='support'
        p.folder(support,user)
        with p.held(support,user):
            p.write(support/'preparation.out',captured.getvalue().encode('utf8'),user)
            eq('private transcript',x.read(support,user,'preparation.out')==captured.getvalue().encode('utf8'),True)
    step='prior-unused'
    facts=z.software_only()
    eq('ready empty instance',facts==dict(key=z.KEY,bytes=cfg['transport'],request=j.PIN,
                                         wrapper=j.BASE,used=False,timeout=180),True)
    print('INITIALIZED' if empty else 'EXISTING VERIFIED','NO RESERVATION OR DISPATCH')
if __name__=='__main__':
    try:
        fixed(D6/'PLAN_PREP31B2.txt','4c53a3a86e617a8928c0af5ab02c4da973d8f1ddf0ef8ac9dc751cfeb8098ecf','plan')
        fixed(Path(__file__),sys.argv[1],'self')
        prepare()
    except BaseException as err:
        print('HALT',step,type(err).__name__,getattr(err,'winerror',None))
        sys.exit(1)
