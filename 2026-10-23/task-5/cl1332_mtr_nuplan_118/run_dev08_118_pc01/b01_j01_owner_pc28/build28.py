"""PC only. Resolve the three administrative bindings. No shell, transport or research input."""
import ast,contextlib,hashlib,json,re,sys,difflib,traceback
from pathlib import Path
W=Path(__file__).resolve().parent
T=W.parents[2]
REF={
    'C1':('cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/HANDOFF_CAUSE_118_28.md','5f69a75d746736a16e67793bd540cfb5e490d07c3551ae2f180b1736317bb152'),
    'C9':('cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md','32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd'),
    'C11':('cl_mainline_coord_resume_20261226/takeover/records/owner_28am_mtr.json','fd57ab7c2108fd512ee76f57571348e2241465caa80485487199a51f2202123f'),
    'C27':('cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv','36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b'),
    'C2462':('cl1332_mtr_nuplan_118/exec/score_gates/ACCEPTANCE_PLAN_NEIGHBOURS.md','9158ee71e1fb35dd4e1e4d05b5105a2990115c1f04ccca5aa94cf259fa4ce8f5'),
    'C3166':('cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/PLAN_CHECK28.txt','40db528a4ce8f0b6b2f66707580d5158b7f630ccfeada3f08a4a7297307260cf'),
    'C3308':('cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_r2_G01_reconcile01.txt','e4672514ab974a074f7843893c08ddc8422c3602b9ddd73fddfb0120046381a2'),
    'C3516':('cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/LINKED_J01.sh.in','f8b5169c72b477997d7d817cd37be7ebeb123b5a0e40d3554d9696f95a2d7a7e'),
    'C3529':('cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_r2_D01.txt','902e4e7618d9c35882a8540d00b8cbc940dbe4f41803c936ef3802deda4cd46a'),
    'C3580':('cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_r2_D01_flags01.txt','707a0fe982e210c32310c42a9ae1e41eaa0bfbf712504cd4fa877a1724e354ea'),
    'C3587':('cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_r2_F01.txt','df7dd2a026721d9ac695ad6bf37e4f89dd8177a6c34d4c12d464b811ebaea021'),
    'C3588':('cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/records/receive_F01.txt','76d5e68b8065532a90a75d91254fbe1d1f76096f41dd39394886730c96ef33a2'),
    'C2042':('cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/tools/run118.py','93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6'),
    'C2043':('cl820_labdrive_loader/exec/transport.py','4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3'),
    'C3408':('cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/REQ_D01.sh','54f2deb796a0789bec0ffad36bf2fe24a2451f44c1f065b9dc409b87673144ec'),
    'C3251':('cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_r2_G01.txt','7e4a8b1ef4c4ce33570541de482da94dedb62f91afef5f626f0820c9236db00b'),
    'C3293':('cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/READ_EXISTING_G01.sh','8de91573c1876499781ea63c1f9aa7e47b2117eea28cec68968a7c452f63992d'),
    'C3519':('cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/records/test_parents.txt','3a70dd01e8816cf32c12914ef7029fdab522cb62c19dde0d6d439c5af4b104f7'),
    'C3521':('cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/PENDING_F01.sh','0a16afbb3a6ebd1ebabfb80db19d1e80ffe103e2d997dbbe310fc6eb2d38eeb1'),
    'C3524':('cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/bind_pending_J01.py','5f0a659e85301245073d5e010dc3e8e5fdac3dc34f0e41bccca54dcfaeb5362b'),
    'C3530':('cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/records/receive_D01_r2.txt','beb632a459b02205fd5a0ad799806011916a3f0f8ca64e3d47b340d62aa813e8'),
    'C3541':('cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_verdict01/READ_D01_FLAGS.sh','247a73c51d1ea743ae1c5bcf1afc33259bb43f87699dd53b7c22ac915e6ebd6b'),
    'C3545':('cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_verdict01/records/receive_flags.txt','db0c4d9e1cc17877a70e1546e7462f0dad13ee3036b0b4a4f035308148152ddd'),
    'C3542':('cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_verdict01/records/test_flags.txt','44c582896403b721ac6946221fbc112c60dca0a33ae1dc0c39a69bcb701f88fd'),
    'C2457':('cl1332_mtr_nuplan_118/exec/score_gates/gate_evidence_mtr.py','15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5'),
    'C2922':('cl1332_mtr_nuplan_118/exec/score_gates/neighbours.py','da9295aa6adfae1676617d8155f4729b77f392a1c32783240d7dd092d4ebd1a4'),
    'C3312':('cl_mainline_coord_resume_20261226/takeover/ACCEPT_G01_RECOVERED_EVIDENCE_20261228_r2.md','97e3b5403a34f580df2fd7c2a7991c0a86231b22a6c3acfd91c8037c2b9afcfb'),
    'C3522':('cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/receive_FJ.py','34c1fceb9714e0a36da620d3fbee65812d852bdfc5d90afee0a987a29ad2b049'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,v,want):
    print(k,'observed',v,'expected',want,flush=True)
    if v!=want:raise ValueError(k)
def pinned(p,h):
    s=p.read_bytes()
    check(p.name,sha(s),h)
    return s
def one(s,start):
    x,=[l for l in s.splitlines() if l.startswith(start)]
    return x[len(start):]
def grab(s,k):return ast.literal_eval(one(s,k+'='))
def args(s):
    tree=ast.parse('\n'.join(s.splitlines()[4:-1]))
    return tree.body[-1].value.args[0].args
def jline(lines,n,prefix):
    check(prefix+' tag',lines[n-1].split(' ',1)[0],prefix)
    return json.loads(lines[n-1].split(' ',1)[1])
def identity(raw,cmd,rc):
    lines=raw.splitlines()
    check(cmd+' script header',lines[1:5],['SCRIPT '+str(T/REF[cmd][0]),'SCRIPT_SHA256 '+REF[cmd][1],'--- remote output ---','1'])
    check(cmd+' exit',lines[-2],'SSH_EXIT '+str(rc))
    return lines
def get_proof(src,tag,cmd,key,recv,rc,state):
    lines=identity(src[key],cmd,rc)
    check(tag+' events',[s.split(' ',1)[0] for s in lines[5:-3] if s.strip()],
          ['RESOURCES','PLAN','RESOURCES','BEGIN','PROCESS_EXIT','REVIEW','END_08_DIAG'])
    begin,proc,rv,end=[jline(lines,i,k) for i,k in enumerate(('BEGIN','PROCESS_EXIT','REVIEW','END_08_DIAG'),9)]
    check(tag+' channel',[(p['stage'],p.get('rc')) for p in (begin,proc,rv,end)],[(tag,None)]+[(tag,rc)]*3)
    check(tag+' times',begin['when']<=proc['when']<=rv['when']<=end['when'],True)
    check(tag+' review',[rv['workers'],rv['state'],bool(re.fullmatch('[a-f0-9]{64}',rv['proof']))],[3,state,True])
    admin=src[recv]
    check(tag+' receipt state',admin.splitlines()[-1].startswith('ADMIN_ONLY '+tag+' '+state+' '),True)
    for k in (cmd,key):check(tag+' receipt '+k,'observed '+REF[k][1]+' expected '+REF[k][1] in admin,True)
    expected=[state,3,rc,rc,'SSH_EXIT '+str(rc),int(rc!=0)]
    check(tag+' wrapper','S08.EXIT observed '+str(expected)+' expected '+str(expected) in admin,True)
    return rv['proof'],[begin['when'],proc['when']]
def build(src,bridge,join):
    owner=json.loads(src['C11'])
    check('owner item 1',[owner['message'],owner['answers'][0]['answer']],
          ['01a2ba5a-e388-7d91-9144-3c9f5d453bd7','同意，仅做原近邻合判并代转'])
    d,dt=get_proof(src,'D01','C3408','C3529','C3530',3,'criteria_stop')
    f,ft=get_proof(src,'F01','C3521','C3587','C3588',0,'checked')
    flags=jline(identity(src['C3580'],'C3541',0),6,'D01_FLAGS')
    check('D01 flag receipt',json.dumps(flags,sort_keys=True)==json.dumps(dict(stage='D01',status='verified_stop',
          rules=dict(D1=True,D2=False,D3=False,D4=True)),sort_keys=True),True)
    check('same flag script and record',all('observed '+REF[k][1]+' expected '+REF[k][1] in src['C3545']
          for k in ('C3541','C3580')),True)
    x=grab(src['C3541'],'BOUND')
    tpl=src['C3516']
    active=grab(tpl,'BOUND')
    case=dict(active['source']['case'],stamped_by='D01')
    check('only named D01 proof and inputs',x==dict(case=case,program=grab(tpl,'D_PROGRAM'),detail=grab(tpl,'DETAIL'),
          python=grab(tpl,'PY'),proof=d,rc=3),True)
    g=jline(identity(src['C3308'],'C3293',0),6,'G01_RECONCILE')
    check('G01 independent reconciliation',[g['stage'],g['status'],g['outer_rc'],g['process_rc']],
          ['G01','existing_verified',1,0])
    failure=src['C3251'].splitlines()
    check('historical G01', [failure[2]=='SCRIPT_SHA256 '+active['request'],REF['C3251'][1]==active['record'],
          jline(failure,10,'PROCESS_EXIT')['rc'],jline(failure,11,'ENGINEERING_STOP')['kind'],failure[-2]],
          [True,True,0,'KeyError','SSH_EXIT 1'])
    check('G01 retained for F01',ast.literal_eval(args(src['C3521'])[-1])=={'G01':g['link']} and
          grab(src['C3521'],'G_PARTS')==g['parts_pin'] and grab(src['C3521'],'BOUND')==active,True)
    check('F01 independent receipt','same G01 admin binding observed True expected True' in src['C3588'],True)
    pins=dict(D01=d,G01=g['link'],F01=f)
    check('pins well formed',all(re.fullmatch('[a-f0-9]{64}',i) for i in [*pins.values(),g['parts_pin']]),True)
    check('gate binding',grab(tpl,'GATE'),REF['C2457'][1])
    for k in ('C3408','C3521'):
        check('common identity '+k,all(grab(tpl,t)==grab(src[k],t) for t in ('CASE','SEED','JOB_SHA','CODE','CK','WL','GATE','ORDERS','DETAIL','PY')),True)
    precision=grab(src['C3408'],'BUNDLE')['precision28.py']
    check('D producer',precision[1]==sha(precision[0].encode())==x['program'],True)
    code,program=grab(tpl,'BUNDLE')['neighbours28.py']
    check('unmodified G/F/J program',sha(code.encode())==program==grab(tpl,'F_BUNDLE')['neighbours28.py'] and
          grab(src['C3521'],'BUNDLE')['neighbours28.py']==(code,program),True)
    def judge(s):
        fn,=[n for n in ast.parse(s).body if isinstance(n,ast.FunctionDef) and n.name=='judge']
        return ast.get_source_segment(s,fn)
    check('judge exact source vs registered',judge(code)==judge(src['C2922']),True)
    # Retain validators and original scientific bundle. Drop non-J deployment and launch paths.
    lines=tpl.splitlines()
    take=lambda a,b:'\n'.join(lines[a-1:b])+'\n'
    check('template structure',[len(lines),lines[293],lines[322],lines[436],lines[447]],
          [448,'def parent(stage,pin,active):','def metadata(stage):',
           'def main28(stage,workers,required,owed,sources,parent_pins):','END_ACTION_08'])
    base=take(1,4)+take(6,63)+take(70,104)+take(105,107)+take(120,126)+take(132,244)+take(246,272)+take(319,322)
    base=base.replace('@G01_PARTS@',g['parts_pin']).replace('summary=g_sha(summary)),r\n','summary=g_sha(summary)),r,rows,summary\n')
    check('G01 same buffered return',base.count(')),r,rows,summary\n'),1)
    for name,value in [('PRECISION',x),('D_RULES',flags['rules']),('EXACT',pins),('INTERVAL',dict(D01=dt,F01=ft)),('BRIDGE',bridge)]:
        base+=name+'='+repr(value)+'\n'
    out=base+join.rstrip()+'\n'+take(437,448)
    for tag,value in pins.items():
        token='@'+tag+'_PROOF@'
        check(tag+' placeholder',out.count(token),1)
        out=out.replace(token,value)
    check('unresolved',re.findall(r'@[A-Z0-9_]+@',out),[])
    check('J role/resources',[ast.literal_eval(a) for a in args(out)[:4]],['J01',0,[0,2147483648,40000000000,500000000000],[0]*4])
    check('only intended invocation',ast.literal_eval(args(out)[-1])==pins and out.splitlines()[-3]==lines[445],True)
    check('shell',out.splitlines()[:4]==lines[:4] and out.startswith('nvidia-smi'),True)
    pattern=ast.literal_eval(one(src['C2042'],'DENY = re.compile(')[:-1])
    check('original wrapper denies',bool(re.search(pattern,out)),False)
    compile('\n'.join(out.splitlines()[4:-1]),'candidate','exec')
    compile(bridge,'bridge','exec')
    check('standalone CPU code',grab(out,'BRIDGE')==bridge and 'N.judge(' in bridge,True)
    return out
def main():
    local=['build28.py','bridge28.py','join28.py','PLAN_J01_PC28.txt']
    pins=sys.argv[1:]
    check('local count',len(pins),len(local))
    files={n:pinned(W/n,h).decode('utf8') for n,h in zip(local,pins)}
    src={k:pinned(T/p,h).decode('utf8').replace('\r\n','\n') for k,(p,h) in REF.items()}
    out=build(src,files['bridge28.py'],files['join28.py'])
    delta=''.join(difflib.unified_diff(src['C3516'].splitlines(True),out.splitlines(True),
        fromfile='LINKED_J01.sh.in',tofile='PENDING_J01.sh',n=1))
    for p,data in [('PENDING_J01.sh',out),('join28.diff',delta)]:
        with (W/p).open('xb') as f:f.write(data.encode('utf8'))
        check(p,sha((W/p).read_bytes()),sha(data.encode('utf8')))
    for k,h in zip(local,pins):check('unchanged '+k,sha((W/k).read_bytes()),h)
    print('PC_BUILD_ONLY. Original D01 stop retained. G01 outer 1 retained. F01 checked. No approval to send.')
if __name__=='__main__':
    with (W/'records/build28.txt').open('x',encoding='utf8') as f,contextlib.redirect_stdout(f),contextlib.redirect_stderr(f):
        try: main()
        except Exception:traceback.print_exc();sys.exit(1)
