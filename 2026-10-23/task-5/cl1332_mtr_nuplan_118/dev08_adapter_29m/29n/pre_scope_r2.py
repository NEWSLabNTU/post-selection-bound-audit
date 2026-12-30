"""Primary 29N item 1. Assigned sources only, no operational invocation."""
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
 "C4622": [
  "cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md",
  "ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb"
 ],
 "C4756": [
  "cl_mainline_coord_resume_20261226/takeover/P12_AB_WATCH_29K_r2.md",
  "eafa14dd60fc3088e6b47ad51c51799fc346d4b1a31b2693ab31f1ab602e9801"
 ],
 "C5800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "C5806": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md",
  "c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"
 ],
 "C5840": [
  "cl_mainline_coord_resume_20261226/takeover/CAPACITY_ORDER_29N.md",
  "f21a542559dc9e9506c46286b1f9e3cf9752f68d4c8033c61c5e17ec9ef713f2"
 ],
 "C5940": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12823_10.4.42.241/meta.json",
  "fbd362fc0d2f806fb63c4267e6b9c1ccfcd686c928d34c21cb847749ec406b8e"
 ],
 "C5941": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12823_10.4.42.241/stdout.txt",
  "9fc306f978b9e74a133fce54a2fb3c3d75512c8304f1d550a94a0ff947256c9e"
 ],
 "C5952": [
  "cl_mainline_coord_resume_20261226/takeover/intake_p06_and_ndp_29n.py",
  "d64bdc3b738bf426d27beb06f8a0278a37f46fd5a083cc06745af6f8cbbb37a2"
 ],
 "C5953": [
  "cl_mainline_coord_resume_20261226/takeover/records/intake_p06_and_ndp_29n.txt",
  "e116ce939fcf22cf1d3b8106c731bfe0d0ec8f2c55ef7bcd684f8fb28bc2fa5e"
 ],
 "C5962": [
  "cl_mainline_coord_resume_20261226/takeover/mtr_join3_29m/29n/WORKSPACE_29N.md",
  "ba581b92880a4e7f096b65eeff67ee8f6da7256dafea603edf41dae2df8a1e3e"
 ],
 "C5963": [
  "cl_mainline_coord_resume_20261226/takeover/mtr_join3_29m/29n/CLAIMS_WORKSPACE_29N.txt",
  "a894ddc851baa9d421217c9628de3e186a02a3f5d21a31daf1ec27db10fdacc6"
 ],
 "C5971": [
  "cl_mainline_coord_resume_20261226/takeover/mtr_join3_29m/29n/P06_EXTRA_REASON_29N.sh",
  "60081f7edc50259d5e3d17bc9529cf7fe0b91102771a1d68496ae07912ac22db"
 ],
 "C5972": [
  "cl_mainline_coord_resume_20261226/takeover/mtr_join3_29m/29n/EXTRA_PLAN.md",
  "04e6e0fe7a0290703f11ebfc9b259f961b79ea1d5a96c0e020cf3adfbbd999bf"
 ],
 "C5973": [
  "cl_mainline_coord_resume_20261226/takeover/mtr_join3_29m/29n/check_extra.py",
  "bd64156e9ca7a7f711f04773efd62711166de20efce1ada344e9ad196513b7b3"
 ],
 "C5974": [
  "cl_mainline_coord_resume_20261226/takeover/mtr_join3_29m/29n/records/extra01.txt",
  "f742d0fb1e00070327723ab042ab561017fe2f9c3f09c1c582fe6e14d1315771"
 ],
 "C5975": [
  "cl_mainline_coord_resume_20261226/takeover/mtr_join3_29m/29n/records/extra01_status.txt",
  "f403b225e45f73de217cd76c018020ad500fe34865c7ebc9fe6b04fb50919a53"
 ],
 "C5976": [
  "cl_mainline_coord_resume_20261226/takeover/mtr_join3_29m/29n/EXTRA_HANDOFF_29N.md",
  "3845bf7e84564df13e6fd168f7af9db7d4f5cbab701b21ba787a735d3e3f8835"
 ],
 "C5977": [
  "cl_mainline_coord_resume_20261226/takeover/mtr_join3_29m/29n/CLAIMS_EXTRA_HANDOFF_29N.txt",
  "96c58e0b7e9a6a1af2d4446e585d830cd841e65d8791d0ca0a61785e14048b10"
 ],
 "C5980": [
  "cl_mainline_coord_resume_20261226/takeover/P06_EXTRA_29N_ORDER.md",
  "63cdb4c2b95c23cadeedd3fdc4d955230cd4e7217d5576ccba426547ef663699"
 ],
 "C5981": [
  "cl_mainline_coord_resume_20261226/takeover/records/first_extra_order29n.txt",
  "979587c630a4b98e7a7c0f0402f43f28a48be8fc14ed96a741f511a4caec232f"
 ],
 "C5984": [
  "cl_mainline_coord_resume_20261226/takeover/records/second_extra_order29n.txt",
  "323fcb13722ab7ba2831829962fdbdcd858fa9bb83f17c49f38b7362e98f5908"
 ],
 "C7862": [
  "cl_mainline_coord_resume_20261226/takeover/P06_EXTRA_29N_ORDER_r3.md",
  "539d5f954e8040e9edf8de2e38ad9704754bc423185b68f2497a74382d25f9a9"
 ],
 "C7863": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_EXTRA_29N_ORDER_r3.txt",
  "5c810071668ab54d3d35c98c1867cdb6981c54ec52ad749da70865aa00afe46d"
 ],
 "C7601": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29N.txt",
  "e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"
 ],
 "C7631": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_CAPACITY_ORDER_29N.txt",
  "980ff96afbdf9a9a744d16d88f6a341f37219a4a902d8654431830167cd29df7"
 ],
 "C7685": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/verify_actual_n.txt",
  "ff8113872b5007c441ab60dbf11c6af48e12831641b23f42ae84aa4cf3c4eff0"
 ],
 "C7864": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/extra_zero_n.py",
  "04f30326dc308cad03996759f6c141e3988d2dd4088bdf2d154615eaabf2599d"
 ],
 "C7865": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/extra_zero_n.txt",
  "e206c7ac76f624e182c3a7fad35072b1f9dc3cce389d8c2526b67c06479ab260"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/pre_scope_r2.txt').open('x',encoding='utf-8') as out:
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
    order=pair('C7862','C7863')
    pair('C5976','C5977')
    pair('C5806','C7601')
    pair('C5840','C7631')
    pair('C5962','C5963')
    claims=[x.split(' | ') for x in order if re.match(r'^C\d+ [|] ',x)]
    eq('all order bindings',len(claims),27)
    eq('exact order keys',[v[0] for v in claims],list(pins)[:27])
    receipt=lines('C7863')
    for k,t,path,digest in claims:
        eq(k+' order path and digest',(t,path,digest),('sha','T5\\'+pins[k][0].replace('/','\\'),pins[k][1]))
        eq(k+' independently receipted',sum(l.startswith(k+' sha ') and l.endswith('expected '+digest+' | observed '+digest+' | MATCH') for l in receipt),1)
        if k in ('C4201','C4756','C5952','C5953'):
            log(k,'history or shared cross-task evidence: coordinator receipt only. No other calls opened.')
        else:raw(k)
    for k in list(pins)[27:]:raw(k)
    appointment=raw('C4038').decode('utf8')
    eq('appointed',all(s in appointment for s in ('241 环境由 118 原岗量、统筹核','以上不含任何读标签或评分许可')),True)
    eq('delegated engineering','工程、排期、资源和验收你代批' in raw('C13').decode('utf-8-sig'),True)
    eq('approval',order[2],'Action: read-only')
    eq('scope',all(s in order[3] for s in ('2026-12-29 13:18','当日 14 时前','原 118 岗','统筹明确交口才发一次','不复测 home 和 evo')),True)
    eq('original constraints',all(t in order[4] for t in ('首句只取设备帮助','不遍历目录','合计须为二',pins['C5971'][1])),True)
    eq('original 12823', (json.loads(raw('C5940'))['n'],json.loads(raw('C5941'))['unresolved'],lines('C7685')[-1]),(12823,2,'RESULT: PASS'))
    eq('test unchanged and real exit',lines('C5975')[2:],['exit 0','before '+pins['C5973'][1].upper(),'after '+pins['C5973'][1].upper()])
    result=lines('C5974')
    eq('original synthetic evidence',(len(result),result[1],result[-1]),(40,'P06_EXTRA_REASON_29N.sh observed '+pins['C5971'][1]+' expected '+pins['C5971'][1],'complete'))
    eq('included scenarios',all(any(l.startswith(v+' observed ') for l in result) for v in ('space','different','full','inodes','denied','missing','search','no-write','io','readonly','too few','too many','shared fixed','ambiguous fixed','no eligible anchor')),True)
    command='python -B '+pins['C3895'][0]+' 10.4.42.241 --script '+pins['C5971'][0]+' --timeout 90'
    eq('literal order command',order[4].split('唯一命令 ')[1].split(' 。SHA256')[0],command)
    wrapper=raw('C3895').decode('utf-8-sig')
    eq('original account',all(x in wrapper for x in ("'thsxw@' + a.host","'BatchMode=yes'","'StrictHostKeyChecking=yes'","'10.4.42.241'","'bash --noprofile --norc -s'")),True)
    req=raw('C5971').decode('ascii')
    pats={n.targets[0].id:re.compile(ast.literal_eval(n.value.args[0]))
              for n in ast.parse(wrapper).body if isinstance(n,ast.Assign) and
              getattr(n.targets[0],'id',None) in ('DENY','RM')}
    eq('both restrictions',sorted(pats),['DENY','RM'])
    eq('static forbidden', [k for k,v in pats.items() if v.search(req)],[])
    eq('first',req.splitlines()[0],'nvidia-smi --help >/dev/null 2>&1 || exit $?')
    eq('no CR', '\r' in req,False)
    eq('host and user',all(x in req for x in ('newslab-server-241','pw_name=="thsxw"')),True)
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
            if Path(pins['C5971'][0]).name not in body:continue
            direct=bool(re.search(r'tools[.]exec_command\s*\(|sandbox_permissions\s*:|require_escalated',body))
            log('literal filename mention',pos,sha(body.encode()),'direct/tool escalation',direct)
            if direct:mentions.append(pos)
    eq('identifiable prior sends',mentions,[])
    home=(T/pins['C3895'][0]).parent/'ssh_log'
    eq('original audit root local permission',home.is_dir() and os.access(home,os.R_OK|os.W_OK),True)
    names=[v.name for v in home.iterdir() if v.is_dir()]
    n=len(names)+1
    log('names only numbering',max(int(v.split('_')[0]) for v in names if v.endswith('_10.4.42.241') and v.split('_')[0].isdigit()),'provisional',n)
    log('only latest exclusive handoff after retirement of 12825 through 12827, local record names only')
    eq('available next number',('%04d_10.4.42.241'%n) not in names,True)
    eq('already received this request here',any((W/'records'/k).exists() for k in ('extra_terminal.txt','receipt_extra_n.txt')),False)
    log('Coordinator handed this foreground window to original 118, two ongoing P12 calls excluded. No withdrawal, conflicting order or prior submission observed in this session. No additional status probe.')
    raw('C3895')
    raw('C5971')
    now=dt.datetime.now(dt.timezone(dt.timedelta(hours=8)))
    log('Taipei preflight',now.isoformat())
    eq('active window',dt.datetime.fromisoformat('2026-12-29T13:18:00+08:00')<=now<dt.datetime.fromisoformat('2026-12-29T14:00:00+08:00'),True)
    log('command',command)
    me()
    log('RESULT: PASS')
print('P06 extra preflight only.')
