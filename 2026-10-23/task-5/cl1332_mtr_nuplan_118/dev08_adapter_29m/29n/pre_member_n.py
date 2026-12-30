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
 "C5800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "C7600": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md",
  "c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"
 ],
 "C7601": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29N.txt",
  "e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"
 ],
 "C7877": [
  "cl_mainline_coord_resume_20261226/takeover/P06_DELTA_ACTIONS_29N_r3.md",
  "5cc339bff63849380bac0f21a34e133dadb02115fb4f61933949ad4c2e0ae661"
 ],
 "C7878": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DELTA_ACTIONS_29N_r3.txt",
  "f9d8a393b8e22961eedc188de99f5e68f794cbd6bf6d725fa0deb9bd38101d8f"
 ],
 "C7884": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/delta_basis_n.txt",
  "24ff111ef5b5c9d6dfea5e0165df1607e4c8beeacec158bf1595eb2b585cd6ce"
 ],
 "C6021": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/P07_VERSION_29N.sh",
  "725b1c646f38800bbfe41d199abdfd16242dada4f46d911b0b5574c2fea43800"
 ],
 "C6022": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/accept_n07.py",
  "eb5a80433d5a1bf74959cf66d5812806b12597c32061a4549f179d1616df8a73"
 ],
 "C6023": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/accept_n07.txt",
  "5ff32752c7f77480f1db3351187a5feafcc1f59ffd9528c9424ac6ce79555398"
 ],
 "C6024": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/diag_edges07.txt",
  "fe0c2acf0d31cf4c0e3344cb72d20b4bce0872d1bc919d8048198b2886a76c26"
 ],
 "C6025": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/exit07_versions.txt",
  "7b2bf335190218604e0d76bb46f00a347b831b6360e1130b841447b57469f3bd"
 ],
 "C6026": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/PLAN_SOFTWARE_29N.md",
  "ecd4708c8f21624f30028a49b5130d18e51b9d2dea8481acc2ea9d251c2b21da"
 ],
 "C6027": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/CLAIMS_PLAN_SOFTWARE_29N.txt",
  "823b4abf0d1662a60aca1eb6e6e07f887763e2b51dac7534c7d375fc30cbc0d5"
 ],
 "C6028": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/origins_n.txt",
  "8bcb45dca852f4cc8b694b386caddbc88b16280d1cf06dcd691dbfe5c55c8f19"
 ],
 "C6033": [
  "cl_mainline_coord_resume_20261226/takeover/records/review_extra_and_07.txt",
  "5ff5c1162906cc01f0de4e64bad69175d02ba8e222c31feb735b45d23e0841fd"
 ],
 "C6038": [
  "cl_mainline_coord_resume_20261226/takeover/records/P07_VERSION_29N_r2.sh",
  "ea3140f9b3e73d4304080d054a02bb6b3e36774cd3cc40e70415f05e1a3bafa5"
 ],
 "C5460": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/P06_DEPLOY_DELTA_29L_r2.sh",
  "e0bad52faca36a30b4c92c1b71a5508461badb1e32e58743692fccf646d60b1a"
 ],
 "C7892": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/revise_member_n.py",
  "8070ac47238fac8b60d3601c197715097b5178ee75349b8d0a70198ef2306ed9"
 ],
 "C7893": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/revise_member_n.txt",
  "5a0bdf75fd6d812c44d17d7e465aa2018f9cdb10a68d1509ec7e37ba8cd48cb7"
 ],
 "C7894": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/P07_VERSION_29N_r2.sh",
  "ea3140f9b3e73d4304080d054a02bb6b3e36774cd3cc40e70415f05e1a3bafa5"
 ],
 "C7895": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/accept_member_r2.py",
  "64d5e77456e2f1a85985f5a6907db04a4800206573fbbd6e9ec549e8a349cc20"
 ],
 "C7896": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/P07_VERSION_29N_r2.sh.diff",
  "6010863a559e7f8de16f0f4f96019546535774e90e872525916e336255eb3da8"
 ],
 "C7897": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/accept_member_r2.py.diff",
  "613eae6bc39bf2f6a04ce0662c98dfa14b0cdf87ff34acb0c2360bb33ac97dc5"
 ],
 "C7898": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/accept_member_r2.txt",
  "087480af403712a3b735fcfdde4dd0c51368758266cb9324503a3dad69943342"
 ],
 "C7899": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/receipt_extra_n.py",
  "0152937b7a2fedc455e500be798558f32c29291645d86271368b4db64d991a16"
 ],
 "C7900": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/receipt_extra_n.txt",
  "aa730bbdb5b52cff86ae78c514ba9adad3a3e69b2e121470c1f88fd7c7d34a3a"
 ],
 "C7891": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12828_10.4.42.241/meta.json",
  "847e3194b47f106f9bf2edc2916a6b6fe195e9974218b2ce7679f2a3344aca21"
 ],
 "C7692": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.bindings.in",
  "37c8cf9c9659ef0cc67c5363af69e0f137b25fcf8b63c68b171218b55152c61a"
 ],
 "C7693": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/04_s07_score.bindings.in",
  "f7bbdec0053016f6132eda3126f45431288f721fd5dc3b53cc6cf38c3b2f61ee"
 ],
 "C5040": [
  "cl1332_mtr_nuplan_118/exec/site241/remote/d03_scoring_r3.sh",
  "3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/pre_member_n.txt').open('x',encoding='utf-8') as out:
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
    order=pair('C7877','C7878')
    pair('C7600','C7601')
    pair('C6026','C6027')
    for k in pins:raw(k)
    appointment=raw('C4038').decode('utf8')
    eq('appointed',all(s in appointment for s in ('241 环境由 118 原岗量、统筹核','以上不含任何读标签或评分许可')),True)
    eq('delegated engineering','工程、排期、资源和验收你代批' in raw('C13').decode('utf-8-sig'),True)
    eq('approval',order[2],'Action: read-only')
    eq('scope', all(s in order[3] for s in ('2026-12-29 13:23','118 原岗','先办额外盘','两个具体请求各一次')),True)
    eq('time and procedure','台北当日 14 时前' in order[6] and '07 既定十五件部署软件字节' in order[6],True)
    eq('first real terminal',(json.loads(raw('C7891'))['rc'],json.loads(raw('C7891'))['n']),(0,12828))
    for k in ('C7884','C7893','C7898','C7900'):eq(k+' done',lines(k)[-1],'RESULT: PASS')
    tests=lines("C7898")
    eq('pre and post unchanged',[(tag,sum(t.startswith(tag) and t.endswith('observed '+pins[key][1]+' expected '+pins[key][1]) for t in tests)) for tag,key in [('self ','C7895'),('C7696 ','C7894')]],[('self ',2),('C7696 ',2)])
    eq('positive and cases',('07 complete observed True expected True' in tests,sum(t.startswith('one byte ') for t in tests),sum(t.startswith('no handles ') for t in tests)),(True,15,23))
    eq('changed',[t for t in tests if t.startswith('changed observed')],["changed observed (5, {'kind': 'HOLD', 'reason': 'path_change'}) expected (5, {'kind': 'HOLD', 'reason': 'path_change'})"])
    expected=raw('C6038')
    eq('original reviewer', (raw('C7894')==expected,len(expected),pins['C7894'][1] in order[5]),(True,7004,True))
    eq('covered 15',len(json.loads(next(x[8:] for x in lines('C6028') if x.startswith('TARGETS ')))),15)
    command='python -B '+pins['C3895'][0]+' 10.4.42.241 --script '+pins['C7894'][0]+' --timeout 90'
    eq('literal order command',order[6].split('唯一命令 ')[1].split(' 。首句')[0],command)
    wrapper=raw('C3895').decode('utf-8-sig')
    eq('original account',all(x in wrapper for x in ("'thsxw@' + a.host","'BatchMode=yes'","'StrictHostKeyChecking=yes'","'10.4.42.241'","'bash --noprofile --norc -s'")),True)
    req=raw('C7894').decode('ascii')
    pats={n.targets[0].id:re.compile(ast.literal_eval(n.value.args[0]))
              for n in ast.parse(wrapper).body if isinstance(n,ast.Assign) and
              getattr(n.targets[0],'id',None) in ('DENY','RM')}
    eq('both restrictions',sorted(pats),['DENY','RM'])
    eq('static forbidden', [k for k,v in pats.items() if v.search(req)],[])
    eq('first',req.splitlines()[0],'nvidia-smi --help >/dev/null 2>&1 || exit $?')
    eq('no CR', '\r' in req,False)
    eq('host and user',all(x in req for x in ('newslab-server-241',"pw_name == 'thsxw'")),True)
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
            if Path(pins['C7894'][0]).name not in body:continue
            direct=bool(re.search(r'tools[.]exec_command\s*\(|sandbox_permissions\s*:|require_escalated',body))
            log('literal filename mention',pos,sha(body.encode()),'direct/tool escalation',direct)
            if direct:mentions.append(pos)
    eq('identifiable prior sends',mentions,[])
    home=(T/pins['C3895'][0]).parent/'ssh_log'
    eq('original audit root local permission',home.is_dir() and os.access(home,os.R_OK|os.W_OK),True)
    names=[v.name for v in home.iterdir() if v.is_dir()]
    n=len(names)+1
    log('names only numbering',max(int(v.split('_')[0]) for v in names if v.endswith('_10.4.42.241') and v.split('_')[0].isdigit()),'provisional',n)
    log('only latest exclusive handoff after retirement of 12828, local record names only')
    eq('available next number',('%04d_10.4.42.241'%n) not in names,True)
    eq('already received this request here',any((W/'records'/k).exists() for k in ('member_terminal.txt','receipt_member_n.txt')),False)
    log('Coordinator handed this foreground window to original 118, two ongoing P12 calls excluded. No withdrawal, conflicting order or prior submission observed in this session. No additional status probe.')
    raw('C3895')
    raw('C7894')
    now=dt.datetime.now(dt.timezone(dt.timedelta(hours=8)))
    log('Taipei preflight',now.isoformat())
    eq('active window',dt.datetime.fromisoformat('2026-12-29T13:23:00+08:00')<=now<dt.datetime.fromisoformat('2026-12-29T14:00:00+08:00'),True)
    log('command',command)
    me()
    log('RESULT: PASS')
print('P07 static preflight only.')
