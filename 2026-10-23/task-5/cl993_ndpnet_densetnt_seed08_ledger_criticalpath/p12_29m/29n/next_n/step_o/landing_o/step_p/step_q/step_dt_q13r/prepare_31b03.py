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
ref={"C7014":["cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"C7012":["cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"C7013":["cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"C7015":["cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json","e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"],"C7296":["cl_mainline_coord_resume_20261226/takeover/P12_AUDIT_29O.md","a50a4ce6db4d5acfd6ac6085fae9cdbdc2e576f13bd6addf68499d784da97c13"],"C7297":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_AUDIT_29O.txt","51ea966ba9ade49caf17ea45ff9b575d5aa2e80dec7b607bcddaf11b9723524a"],"C7691":["cl_mainline_coord_resume_20261226/takeover/P12_CALL_FIX_29Q5.md","6d0ca2a492a3561186763e9d3ab81a81d1d484f99334a4ed5b591de4a58208ce"],"C7692":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_CALL_FIX_29Q5.txt","3e8612965c34cdca2fb227c416d2951e0e936d7fa96e7d687addc16db32ccb29"],"C7795":["cl_mainline_coord_resume_20261226/takeover/P12_REAL_ADMISSION_29Q6.md","679d4c2eff3d9b8758260ade3ddd281efc297514fe62a1ff7ef93f948017282b"],"C7796":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_REAL_ADMISSION_29Q6.txt","d35677d98b5b404fc92fb9844c6811cbb16ed34843f1d6250897d21bdead84b1"],"C7763":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_dt_q13r/records/software.json","7adf838fba14938675a2547e5580ae54de8868cb594a8b1393a04cc06e752a8a"],"C7783":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_dt_q13r/records/software_checks.txt","4d9bf8df356a285dc2b56d27ea3b1759ec217cff621c595137502c6ab117a31e"],"C7785":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_dt_q13r/build_31b03.py","bcadaa5f448021de80b43296e7e8bc8c641d08c1f141efdfeeb514aa5eb0cdaf"],"C7791":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_dt_q13r/records/assemble.post","7b2b172db87cbedb42a3052f0b1e2205690b871e19e26703a978999fac383cb7"],"C7761":["cl_mainline_coord_resume_20261226/takeover/records/owner_DT_cond_31G.json","2aeb14d52d209fb69a53a82778a75b5748b2484d1eb80b5cbb9f678dca92f1ba"],"C7762":["cl_mainline_coord_resume_20261226/takeover/DT_TERM_31B_r2.md","e27f6432b51b313063864c614e329d534b1fc77a0d805776c5bb4c2a1665769e"],"C7189":["cl131_post_seed2_tools/phase_b/ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"C7770":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_dt_q13r/work/variant/SOFTWARE.tsv","e359d91a6491a771987715943f253edc68b5ed003fb8068a581c2a4d552a1df1"],"C7771":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_dt_q13r/work/install_ready/contact_o.py","1dc6296226ba85a946a3519e47bedf59dcd28f22a3170818534c4be06416020d"],"C7772":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_dt_q13r/work/control_o.py.in","c20aaf8280c4f88f8b1e7146a4557774a8417ab181efaf3b23d3411dcb9e0433"],"C7773":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_dt_q13r/work/custody_o.py","52a6c25112e23a5a8dbfaaabd1d4c632a3171ec9dfa20e1584c6d8eef7d38358"],"C7774":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_dt_q13r/work/install_o.py.in","bc78eb28a8234e40923c3512370de34d101452b7b74103041d94a2e87e029f66"],"C7775":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_dt_q13r/work/install_ready/issue_o_r2.py","d36bbdd040ecd5bb2bae660888e5cbba1cba58c48d663a59729eab11db650d60"],"C7776":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_dt_q13r/work/journal_o.py","fe69abb209e625991177bec78e8fa57d546d190c0aa8f059be23f71fe16d249e"],"C7777":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_dt_q13r/work/variant/launch_dense.py","3460a04a8e3216a378ed43d2bc7f1d4db132ef9073d1b482d09b8d5a89457bde"],"C7778":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_dt_q13r/work/pack_o.py","017156a8c2c9b8f2731017a3993aaef62015c54a40905be2ab3af8dfd12728c4"],"C7779":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_dt_q13r/work/private_o.py","9b65ba396ff4473bbb4746ec92d59c428eaa6717abcad44d0291b23767c2e648"],"C7780":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_dt_q13r/work/seal_o.py","fe74fcf5e88c0795619c76c046a1212dacb205779e43de1089497c29604837ea"],"C7781":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_dt_q13r/work/software_o.py","9e24d348241d9cc8447fad02e2b06782f14046972eba7a7014149daf9ff0a6b1"],"C7782":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_dt_q13r/work/tree_o.py","5d470e2fae83b6259fa6bd9922b1ff2d3a584486f31bcb508aa9fedcb0eb0b42"],"C0":["cl_mainline_coord_resume_20261226/takeover/DT_INSTALL_31B3.md","8fb92aba00be4e6080d91fc0b44bf062897cb00df3d718262171d506f106d012"],"CR":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_DT_INSTALL_31B3.txt","5e4b321670cf88c7897a24fc20eeb5e8cdf621de3a7e646a0e4d8e542bce65cd"]}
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
    eq("public claims count",len(ref)-2,30)
    eq("original file count",len(documents["C7770"].splitlines()),61)
    step='software'
    cfg=json.loads(documents['C7763'])
    eq('local role count',len(cfg['files']),21)
    for name,(rel,h) in cfg['files'].items():fixed(W/rel,h,'static '+name)
    eq('issuer',cfg['issuer']==issuer and cfg['contact']==ref['C7771'][1],True)
    eq('attempt',cfg['attempt']=='P12_DT_INSTALL_31B03' and cfg['domain']=='P12_DT_31B_AUDIT03',True)
    eq('declared budget',(cfg['forecast_at_4096']<=4<<20 and cfg['software_nodes']<=256),True)
    eq('wire software fields',(cfg['software'],cfg['transport'],cfg['software_nodes']),(487368,341916,126))
    eq('exact transmission source',documents['C7783'].decode('utf8').splitlines()[76]=='PC candidate 341916 '+cfg['request'],True)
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
        fixed(D6/'PLAN_PREP31B3.txt','0dc9b76df38994f88494b9ea1c888d78c35a31fa3a544bb2c009bc0caff61160','plan')
        fixed(Path(__file__),sys.argv[1],'self')
        prepare()
    except BaseException as err:
        print('HALT',step,type(err).__name__,getattr(err,'winerror',None))
        sys.exit(1)
