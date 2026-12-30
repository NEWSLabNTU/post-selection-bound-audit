"""29O P12 and P06 local engineering. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[6]
pins={
 "C8700": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_PREP_LIVE_LINKS_29O.md",
  "71dab0e3cdd06edab71606e4262862c4d4160c4b21691e436d59461e08fde57d"
 ],
 "C8701": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_PREP_LIVE_LINKS_29O.txt",
  "3f67eee2372fb98f68883a1a0f93dbfbdde4d4eb7a7a9d0591bcbea83defd637"
 ],
 "C8750": [
  "cl_mainline_coord_resume_20261226/takeover/P12_HOME_OBSERVE_29O_r2.md",
  "d42b53513caa7602a91826dd30401ead197223c3eade8a2f8c42d443c9d22c40"
 ],
 "C8751": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_HOME_OBSERVE_29O_r2.txt",
  "fde05f2708b21c52ae44c80dfa331c7c7ffcb95fa3ab5d6308d3548279eec723"
 ],
 "C8752": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step0_q29o01.py",
  "bcea945dc50974fb6cec427fe334b08ddb1adb13305f76a1daf9f5aebc54aab6"
 ],
 "C8753": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/records/step0_q29o01.txt",
  "42ee7bcdf10c4e1ca185f1f4c8b24cba7f2008057e8bad4682c9a8e65ccb3f71"
 ],
 "C13": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "C4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C5800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "C6196": [
  "cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md",
  "60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"
 ],
 "C6576": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/HANDOFF_QUOTA_O.md",
  "4ab1c7ed5b9ef71bf105f1671d161e000d73976750daf3d46a449b436967730e"
 ],
 "C6577": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/CLAIMS_HANDOFF_QUOTA_O.txt",
  "ed240286f16c164022e9dc513fc933cf3b62e090f5d38d03e33cf2dce6cc73bc"
 ],
 "C6651": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_HOME_OBSERVE_29O.txt",
  "4d583a032dd6f54717a84092bfd305e14142cfe9db213696d9113d335575dee3"
 ],
 "C8706": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/P12_HOME_EFFECTIVE_29O.sh",
  "064507542809db0db5c9b89d55912ac5a472ba89db2737b21d1b3e6adf6e5ec8"
 ],
 "C8707": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/accept_home2.py",
  "b3fe8fb1c0a17119ebba04121efd037b88d167c1f6d0717cb5cc9d06abd6d1ab"
 ],
 "C8708": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/PLAN_HOME2.md",
  "95663752bdf1f69d70f06f67f52fe57200c08a6527229e77e614d89b3fb0b64a"
 ],
 "C8709": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/CLAIMS_PLAN_HOME2.txt",
  "4e1c1838740c9dec1fc7196f83394eb013771898fd081f7040c4684d66f10ddc"
 ],
 "C8710": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/records/accept_home2.txt",
  "3679d352abe3a702403df3f43ded10e3154b2d11fdbfd08ef8618994ed40f7a1"
 ],
 "C8713": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/HANDOFF_HOME2.md",
  "793eb994e725ef71f93d1b65f57120d75aeb4ca1ebbf41d937a9e686cfdf03e0"
 ],
 "C8714": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/CLAIMS_HANDOFF_HOME2.txt",
  "7de674d4740ba5f4b10a436411aa345428a44c61eafbcae5828736ec9944ba52"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/pre_q29o01.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    import ast,datetime as dt,os,mmap
    me()
    order=pair('C8750','C8751')
    receipt=lines('C8751')
    pair('C8700','C8701')
    pair('C6576','C6577')
    pair('C8708','C8709')
    pair('C8713','C8714')
    for k in pins:raw(k)
    eq('zero',lines('C8753')[-1],'RESULT: PASS')
    eq('appointed',all(s in raw('C4038').decode('utf8') for s in ('241 环境由 118 原岗量、统筹核','以上不含任何读标签或评分许可')),True)
    eq('delegated engineering','工程、排期、资源和验收你代批' in raw('C13').decode('utf-8-sig'),True)
    eq('approval',order[2],'Action: run')
    eq('scope',all(s in order[3] for s in ('2026-12-29 14:48','118 环境原岗','接到实名交口起一小时内受理一次','原两长时演练继续','不写站')),True)
    eq('command order','python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script C6643原件绝对路径 --timeout 90' in order[4],True)
    aliases={'C6627':'C8700','C6643':'C8706','C6645':'C8708','C6646':'C8709','C6647':'C8707','C6648':'C8710'}
    claims=[x.split(' | ') for x in order if re.match(r'^C\d+ [|] (sha|exec) [|] ',x)]
    eq('19 file bindings',len(claims),19)
    eq('ordered keys',[x[0] for x in claims],'C13 C27 C1800 C3895 C4038 C4201 C5800 C6196 C6576 C6577 C6627 C6633 C6634 C6643 C6645 C6646 C6647 C6648 C6651'.split())
    for k,kind,path,digest in claims:
        eq(k+' original type',kind,'exec' if k in ('C3895','C6643') else 'sha')
        eq(k+' original claims match',sum(x.startswith(k+' '+kind+' ') and x.endswith('expected '+digest+' | observed '+digest+' | MATCH') for x in receipt)==1,True)
        if k in ('C4201','C6633','C6634'):
            log(k,'coordinator prior calls: receipt only, no opening',path)
        else:
            label=aliases.get(k,k)
            eq(k+' concrete binding',(path[3:].replace('\\','/'),digest),tuple(pins[label]))
    for t in lines('C6651')[-9:]:log('retained prior',t)
    trial=lines('C8710')
    eq('same 24 originals',('total observed 24 expected 24' in trial,trial[-1]),(True,'RESULT: PASS'))
    for k in ['C8706','C8708','C8709']:
        eq(k+' before and after',all(any(row.startswith(p+k+' ') and row.endswith('observed '+pins[k][1]+' expected '+pins[k][1]) for row in trial) for p in ('','post ')),True)
    eq('same test program',sum(r=='self observed '+pins['C8707'][1]+' expected '+pins['C8707'][1] for r in trial)>=2,True)
    command='python -B '+pins['C3895'][0]+' 10.4.42.241 --script '+str(T/pins['C8706'][0])+' --timeout 90'
    wrapper=raw('C3895').decode('utf-8-sig')
    eq('original account',all(x in wrapper for x in ("'thsxw@' + a.host","'BatchMode=yes'","'StrictHostKeyChecking=yes'","'10.4.42.241'","'bash --noprofile --norc -s'")),True)
    req=raw('C8706').decode('ascii')
    pats={n.targets[0].id:re.compile(ast.literal_eval(n.value.args[0]))
              for n in ast.parse(wrapper).body if isinstance(n,ast.Assign) and
              getattr(n.targets[0],'id',None) in ('DENY','RM')}
    eq('both restrictions',sorted(pats),['DENY','RM'])
    eq('static forbidden', [k for k,v in pats.items() if v.search(req)],[])
    eq('first',req.splitlines()[0],'nvidia-smi --help >/dev/null 2>&1 || exit $?')
    eq('no CR', '\r' in req,False)
    eq('ABI, identities and scope',all(x in req for x in ['UID=1000090','u.nodename=="newslab-server-241"','HOME="/home/thsxw"','u.machine=="x86_64"','>=(5,14)','abi.word==8','sys.byteorder=="little"','syscall(c.c_long(443)','0x800005<<8','0x800007<<8','policy=None','scope="P12_HOME_29O"','io.path.samestat(st,after)','io.O_RDONLY|io.O_DIRECTORY|io.O_CLOEXEC|io.O_NOFOLLOW']),True)
    eq('single measurement',req.count('out=measure(Linux(),os,time.time_ns)'),1)
    eq('local root',Path.cwd(),T)
    src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
    mentions=[]
    with src.open('rb') as fh,mmap.mmap(fh.fileno(),0,access=mmap.ACCESS_READ) as snap:
        ix=snap.find(b'PRIMARY_PREP_LIVE_LINKS_29O.md')
        eq('scope anchor',ix>=0,True)
        snap.seek(snap.rfind(b'\n',0,ix)+1)
        log('own tool inputs since initial PC preparation',ix,len(snap))
        while snap.tell()<len(snap):
            pos=snap.tell()
            b=snap.readline()
            if not b.endswith(b'\n') or b'response_item' not in b[:200]:continue
            e=json.loads(b)['payload']
            if e.get('type') not in ('function_call','custom_tool_call'):continue
            body=str(e.get('input',e.get('arguments','')))
            if Path(pins['C8706'][0]).name not in body:continue
            direct=bool(re.search(r'tools[.]exec_command\s*\(|sandbox_permissions\s*:|require_escalated',body))
            log('literal filename mention',pos,sha(body.encode()),'direct/tool escalation',direct)
            if direct:mentions.append(pos)
    eq('identifiable prior sends',mentions,[])
    home=(T/pins['C3895'][0]).parent/'ssh_log'
    eq('original audit root local permission',home.is_dir() and os.access(home,os.R_OK|os.W_OK),True)
    names=[v.name for v in home.iterdir() if v.is_dir()]
    n=len(names)+1
    log('names only numbering',max(int(v.split('_')[0]) for v in names if v.endswith('_10.4.42.241') and v.split('_')[0].isdigit()),'provisional',n)
    eq('previously returned per dispatch',all(('%04d_10.4.42.241'%i) in names for i in (12850,12851)),True)
    log('Coordinator confirms #12850, #12851 released. Names only for wrapper numbering. P12 long calls untouched.')
    eq('available next number',('%04d_10.4.42.241'%n) not in names,True)
    eq('already received this request here',any((W/'records'/k).exists() for k in ('q29o01_terminal.txt','post_q29o01.txt')),False)
    log('Original 118 accepts sole foreground slot. No conflicting order, previous submission or withdrawal seen. No additional status probe.')
    raw('C3895')
    raw('C8706')
    now=dt.datetime.now(dt.timezone(dt.timedelta(hours=8)))
    log('Taipei preflight',now.isoformat())
    eq('active window',dt.datetime.fromisoformat('2026-12-29T14:48:00+08:00')<=now<dt.datetime.fromisoformat('2026-12-29T15:48:00+08:00'),True)
    log('command',command)
    me()
    log('RESULT: PASS')
