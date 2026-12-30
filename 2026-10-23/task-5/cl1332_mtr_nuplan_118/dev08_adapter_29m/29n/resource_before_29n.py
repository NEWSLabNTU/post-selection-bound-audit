"""P12 resource preflight only. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[2]
pins={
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
 "C4201": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12765_10.4.42.241/meta.json",
  "cbebeea7bdfc069fbb0e933c7e287ae674ad63282a6d0ef9ee059bf00c38c474"
 ],
 "C4756": [
  "cl_mainline_coord_resume_20261226/takeover/P12_AB_WATCH_29K_r2.md",
  "eafa14dd60fc3088e6b47ad51c51799fc346d4b1a31b2693ab31f1ab602e9801"
 ],
 "C5800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "C6071": [
  "cl_mainline_coord_resume_20261226/takeover/P12_JOINT_RUNTIME_29N.md",
  "d11f0eb5c638e27e96d554e89479dcf817c49edf630da1e8b2fd967041caeda9"
 ],
 "C6137": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/HANDOFF_RUNTIME.md",
  "783912e2d5ac3926ae669cbcd544d015a16981f6af331976b061c116280513d9"
 ],
 "C6138": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/CLAIMS_HANDOFF_RUNTIME.txt",
  "e662fb0130adfec5c2f4cabf70797c0c17b96bd88db8fb1c8abb5963806ca3d6"
 ],
 "C6139": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/capacity_29n.sh",
  "1b524cce5f8703ef36f9a1a318ebb16c85717a8501a210a6cf2529172c40f4ad"
 ],
 "C6148": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_SIGN_AND_ENGINE_29N.md",
  "201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52"
 ],
 "C6150": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/records/accepted.json",
  "af1673264813004e40db0fe253a1565cbb518a506e2f43954ce378940f941ee3"
 ],
 "C6152": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12832_10.4.42.241/meta.json",
  "b1d5a727c44c1117e188243383d121faad1fbf392bcd8b09f54386ea377a400c"
 ],
 "C6156": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/records/verify_runtime.txt",
  "d80aa2ff1f60741790ea0e4bcb52ef1df1a4540eba52b8499caf6e5cd6670031"
 ],
 "C6158": [
  "cl_mainline_coord_resume_20261226/takeover/records/check_real12832_29n.txt",
  "8eb38295c6c82f9f03d533904b98bb486ea47503027ec50bf829f4f65856c7e4"
 ],
 "C8160": [
  "cl_mainline_coord_resume_20261226/takeover/P12_RESOURCE_ONLY_29N.md",
  "2071d874f195c060079bcf968af81732d5cd87908cab5a02e0c1c2bd2add8541"
 ],
 "C8161": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_RESOURCE_ONLY_29N.txt",
  "7e111644a0678de72d7c3d600188cda91e2c812fc4c590d84f6c9f4d64ca4aad"
 ],
 "C8162": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/res_zero_29n.py",
  "869be7fed9a0eed8327d9e6ded8d390f43d52f1fa583a3c20546604e14ec9959"
 ],
 "C8163": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/res_zero_29n.txt",
  "0414a2c9292a45fd1fb2afe2bd464fa34c325e50734a38dde03418027cd969a7"
 ],
 "C8151": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt",
  "84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/resource_before_29n.txt').open('x',encoding='utf-8') as out:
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
    order=pair('C8160','C8161')
    pair('C6148','C8151')
    source=pair('C6137','C6138')
    receipt=lines('C8161')
    claims=[x.split(' | ') for x in order if re.match(r'^C\d+ [|] ',x)]
    eq('all order bindings',len(claims),17)
    eq('exact order keys',[v[0] for v in claims],list(pins)[:17])
    for k,t,path,digest in claims:
        eq(k+' order path and digest',(t,path,digest),('sha','T5\\'+pins[k][0].replace('/','\\'),pins[k][1]))
        eq(k+' independently receipted',sum(l.startswith(k+' sha ') and l.endswith('expected '+digest+' | observed '+digest+' | MATCH') for l in receipt),1)
        if k in ('C4201','C4756','C6150','C6152'):
            log(k,'only coordinator binding and previously verified administrative record. No alien SSH logs or operation.')
        else:raw(k)
    for k in list(pins)[17:]:raw(k)
    eq('step0',lines('C8163')[-1],'RESULT: PASS')
    eq('appointed',all(s in raw('C4038').decode('utf8') for s in ('241 环境由 118 原岗量、统筹核','以上不含任何读标签或评分许可')),True)
    eq('delegated engineering','工程、排期、资源和验收你代批' in raw('C13').decode('utf-8-sig'),True)
    eq('approval',order[2],'Action: read-only')
    eq('scope',all(s in order[3] for s in ('2026-12-29 13:38','台北 14 时 30 分前','118 岗在 T5 只受理一次','原两项 P12 前台不动')),True)
    eq('script scope',all(t in order[4] for t in ('首句仅设备帮助','只回既定聚合容量和时间',pins['C6139'][1])),True)
    for ref,key in [('C4310','C6139'),('C4317','C6156')]:
        eq(ref+' bound in runtime handoff',[l for l in source if l.startswith(ref+' | ')],[ref+' | sha | T5\\'+pins[key][0].replace('/','\\')+' | '+pins[key][1]])
    pretrial=lines('C6156')
    eq('same verified sample',pretrial[7],'binding 4310 observed '+pins['C6139'][1]+' expected '+pins['C6139'][1])
    eq('original rehearsal and status',('RESULT: PASS' in pretrial,pretrial[-2]==pretrial[0].replace('before ','after '),pretrial[-1]),(True,True,'exit observed 0 expected 0'))
    prev=lines('C6158')
    eq('coordinator checked retired 12832',all(s in prev for s in ('n observed 12832 expected 12832','rc observed 0 expected 0','record wrapper_rc observed 0 expected 0','sample request observed True expected True','pretrial observed True expected True','ACCEPTED_CHECK 36')),True)
    command='python -B '+pins['C3895'][0]+' 10.4.42.241 --script '+pins['C6139'][0]+' --timeout 90'
    eq('literal order command',order[4].split('唯一命令 ')[1].split(' 。按原包装器')[0],command)
    wrapper=raw('C3895').decode('utf-8-sig')
    eq('original account',all(x in wrapper for x in ("'thsxw@' + a.host","'BatchMode=yes'","'StrictHostKeyChecking=yes'","'10.4.42.241'","'bash --noprofile --norc -s'")),True)
    req=raw('C6139').decode('ascii')
    pats={n.targets[0].id:re.compile(ast.literal_eval(n.value.args[0]))
              for n in ast.parse(wrapper).body if isinstance(n,ast.Assign) and
              getattr(n.targets[0],'id',None) in ('DENY','RM')}
    eq('both restrictions',sorted(pats),['DENY','RM'])
    eq('static forbidden', [k for k,v in pats.items() if v.search(req)],[])
    eq('first',req.splitlines()[0],'nvidia-smi --help >/dev/null 2>&1 || exit $?')
    eq('no CR', '\r' in req,False)
    eq('single result and state',('state="sample_only"' in req,'time.time_ns' in req,req.count('sample(get,')),(True,True,1))
    eq('local root',Path.cwd(),T)
    src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
    mentions=[]
    with src.open('rb') as fh,mmap.mmap(fh.fileno(),0,access=mmap.ACCESS_READ) as snap:
        ix=snap.find(b'DISPATCH_PRIMARY_29N.md')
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
            if pins['C6139'][0] not in body.replace(chr(92),'/'):continue
            direct=bool(re.search(r'tools[.]exec_command\s*\(|sandbox_permissions\s*:|require_escalated',body))
            log('literal filename mention',pos,sha(body.encode()),'direct/tool escalation',direct)
            if direct:mentions.append(pos)
    eq('identifiable prior sends',mentions,[])
    home=(T/pins['C3895'][0]).parent/'ssh_log'
    eq('original audit root local permission',home.is_dir() and os.access(home,os.R_OK|os.W_OK),True)
    names=[v.name for v in home.iterdir() if v.is_dir()]
    n=len(names)+1
    log('names only numbering',max(int(v.split('_')[0]) for v in names if v.endswith('_10.4.42.241') and v.split('_')[0].isdigit()),'provisional',n)
    eq('previously returned per dispatch',all(('%04d_10.4.42.241'%i) in names for i in (12833,12834)),True)
    log('Coordinator confirms #12833, #12834 released. Names only for wrapper numbering. P12 long calls untouched.')
    eq('available next number',('%04d_10.4.42.241'%n) not in names,True)
    eq('already received this request here',any((W/'records'/k).exists() for k in ('resource_terminal_29n.txt','resource_after_29n.txt')),False)
    log('Original 118 accepts sole foreground slot. No conflicting order, previous submission or withdrawal seen. No additional status probe.')
    raw('C3895')
    raw('C6139')
    now=dt.datetime.now(dt.timezone(dt.timedelta(hours=8)))
    log('Taipei preflight',now.isoformat())
    eq('active window',dt.datetime.fromisoformat('2026-12-29T13:38:00+08:00')<=now<dt.datetime.fromisoformat('2026-12-29T14:30:00+08:00'),True)
    log('command',command)
    me()
    log('RESULT: PASS')
