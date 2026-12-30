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
 "C5807": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29N.txt",
  "e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"
 ],
 "C5819": [
  "cl_mainline_coord_resume_20261226/takeover/records/P12_scope_29K_11.txt",
  "18c1c8302de4161023d98402ccd63be5e4cd2f1d1a14dbb210621eb6899779c2"
 ],
 "C5834": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/P06_CAPACITY_29N.sh",
  "35daa79d3e2c82f64a0ca081423e09e2d796bc02ef62b87aee3800a3850a3d45"
 ],
 "C5835": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/basis29n.py",
  "c7dda6e1c6fa1986282471feb0fc083c753aa5c5c2f388319d6c90937e1fcf36"
 ],
 "C5836": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/basis29n.txt",
  "e7c0932bc1ad0c8d22dc8a5016a6837aa0b90f450399e0662b2d9889838d233f"
 ],
 "C5837": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/input_loc.txt",
  "bd5c6384e7af2dbec2f1aa10112b7fdf86977fd087c845cb3e3df38a4b6ba4dd"
 ],
 "C5838": [
  "cl_mainline_coord_resume_20261226/takeover/capacity_offline_29n.py",
  "dcd1cccfbff05620f94e3a7c91943129ef93cde1245744ee74ea812f4e7c2fab"
 ],
 "C5839": [
  "cl_mainline_coord_resume_20261226/takeover/records/capacity_offline_29n.txt",
  "49ac6adacd35f3e110233d5b00fd2155e539d1477c760d93b278b95296fb2647"
 ],
 "C7630": [
  "cl_mainline_coord_resume_20261226/takeover/CAPACITY_ORDER_29N.md",
  "f21a542559dc9e9506c46286b1f9e3cf9752f68d4c8033c61c5e17ec9ef713f2"
 ],
 "C7631": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_CAPACITY_ORDER_29N.txt",
  "980ff96afbdf9a9a744d16d88f6a341f37219a4a902d8654431830167cd29df7"
 ],
 "C7632": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/step0_capacity.py",
  "bbf1389ea89503b70640615a45da6370883ed2ed7414daeee6d5a0a11bb38cb5"
 ],
 "C7633": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/step0_capacity.txt",
  "cea6ad23fcc8cd50852f22b4cc536eac6db07eb018bc1bcc9c3ea8cd03132c08"
 ],
 "C7634": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/accept_capacity.py",
  "4ed53e30182ca27411c9033b9917e619e35464b0c538fbb53006efceda63f261"
 ],
 "C7635": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/PLAN_CAPACITY_29N.md",
  "df83827c90963c2a5f64f440175b35663a550875b05ac7d72acc8af563614c9c"
 ],
 "C7636": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/CLAIMS_PLAN_CAPACITY_29N.txt",
  "5f8de276ac9939d0b23a81e6449c9775711a4e2158ef5189c8fdc92b3f268336"
 ],
 "C7637": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/accept_capacity.txt",
  "31636c522191333fd4960cb1a56dbb0fa2dbf0177c4ee8aa50709982c2636fb5"
 ],
 "C7638": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/accept_capacity_exit.txt",
  "4afdd809c77310c598d374137307962953d0aa51b9e574e6dc6f2b6a6892f2bd"
 ],
 "C7639": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/diag_capacity.py",
  "194cca236875e7937310bf71722b7530b64a2c40bca4ecebaea62837bb677b36"
 ],
 "C7640": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/diag_capacity.txt",
  "da4e2de4593f600230e8209926b8fbe43dcf7381b54ae4ef1fb063730c052673"
 ],
 "C7650": [
  "cl_mainline_coord_resume_20261226/takeover/RECOVERY_PC_PRIMARY_29N_r2.md",
  "a1e442faeb173709c03271498c959402cef184be2061e57e0845ea0d8f841709"
 ],
 "C7651": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECOVERY_PC_PRIMARY_29N_r2.txt",
  "01124a9729cec8600023bcb78bfa121727f6a9e81e735121eda0c2d60850c288"
 ],
 "C7652": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/step0_recovery.py",
  "6be26d63375eee5af14a3fff5efc8b7cb0848554c9762c4f94a9d6cad6eff34e"
 ],
 "C7653": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/step0_recovery.txt",
  "dd84e7d4d17f99f4b1879057018e82ac19f2198b879f7806a59fe2b234a47ebb"
 ],
 "C7654": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/COUNT_REASON_29N.txt",
  "39034308f32ed63b2f4863b872608973a9155873ff1b707d5a71040e7b26e194"
 ],
 "C7655": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/judge_count_29n.py",
  "8c2e7bb7e6d3c1a5d9a08a167962cb1d1eed5375ce0c7f2283891bfa5e0fdd81"
 ],
 "C7656": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/verify_count_diff.py",
  "9e3317ca87c35df99e1f6320fd5a1601191757e20ca610bcf6a4aacae5ff09c2"
 ],
 "C7657": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/verify_count_diff.txt",
  "3142ac18e48642b0b2cfda854eb7fd8b289eb045c416e7e023f8cb3a2e30836b"
 ],
 "C7658": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/count_29n.diff",
  "b1f6bdd3e1694d9014dd2c4a478e5418a77f4a9f270f8913f590eb0dc9a38d60"
 ],
 "C7659": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/judge_count_29n.txt",
  "a3c965be2b428bd65a6e0537ad8a4bc77988b77d9660d2b447725a1b76a8e87c"
 ],
 "C7660": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/exit_second_29n.txt",
  "fa24aaa6530b389e054f451ad4cf773be635b11542e28a39afff41df8a9d8e0d"
 ],
 "C7661": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/source_entry_diag.py",
  "7693f9c847a921c97586f4b6efa7a058d99bd78857db0a7a40a5ea6d00a2a02a"
 ],
 "C7662": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/source_entry_diag.txt",
  "065b3a8b7042ed642dff07e50f84581458710e20c5623d6626924948b9ce7781"
 ],
 "C7667": [
  "cl_mainline_coord_resume_20261226/takeover/CAPACITY_FIXTURE_29N.md",
  "84e127626b496a3200c448b0294529b46b68f69662da344bf59a2437cbcae3e1"
 ],
 "C7668": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_CAPACITY_FIXTURE_29N.txt",
  "e001298d1ba819d4fd9cce453b41f5b0c4b65ed8bf8cdb58bd1c8b2f31d644c5"
 ],
 "C7669": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/step0_fixture.py",
  "24299773bf6a246445ee6a413c9ce9d239350ce5f0c79ff5ef6f27365839766e"
 ],
 "C7670": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/step0_fixture.txt",
  "7dbe0ae02389ccdddd4dc96ac08e201f0dd86c148c16ba603e3d7df83f86e1b9"
 ],
 "C7671": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/MODE_REASON_29N.txt",
  "d11c22d1cdc70c75fcdd0b6bd51de921a887594619d593f437b33b15efea3451"
 ],
 "C7672": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/check_mode_29n.py",
  "a07a161f81233ba69205ba33a209d5c451c308014ee1d0a6e9367a2de1313706"
 ],
 "C7673": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/mode_delta.py",
  "030d207faeba58661826e209e0204f69227a311e315b31768c29532c50fef3df"
 ],
 "C7674": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/mode_delta.txt",
  "343c601054ce68c2ad31bd5a9e2ff4e0f146797b40e62b41dff0dd0fe0801e98"
 ],
 "C7675": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/fixture_mode.diff",
  "c3a6576a1077e043396f000c0343deb9a6ad160484ffdea88d767433b61c9abd"
 ],
 "C7676": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/check_mode_29n.txt",
  "e88f31ad8ac191fe542b4dd96e8a1f85aabbd7eec6953bfef21b6c30db785f7a"
 ],
 "C5907": [
  "cl_mainline_coord_resume_20261226/takeover/diag_29n_capacity_raw.py",
  "e4981b6ec563b3ed9f2c353433c731885c40b6e2057b04956c262c27e48dea67"
 ],
 "C5908": [
  "cl_mainline_coord_resume_20261226/takeover/records/diag_29n_capacity_raw.txt",
  "fc19a53b42d7304bdf2a141444d234a0bf507d781c1873c1aad9acf8a0165dd2"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/preflight_n.txt').open('x',encoding='utf-8') as out:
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
    order=pair('C7630','C7631')
    rec=pair('C7650','C7651')
    fix=pair('C7667','C7668')
    pair('C5806','C5807')
    pair('C7635','C7636')
    claims=[x.split(' | ') for x in order if re.match(r'^C\d+ [|] ',x)]
    eq('all order bindings',len(claims),18)
    eq('exact order keys',[v[0] for v in claims],list(pins)[:18])
    receipt=lines('C7631')
    for k,t,path,digest in claims:
        eq(k+' order path and digest',(t,path,digest),('sha','T5\\'+pins[k][0].replace('/','\\'),pins[k][1]))
        eq(k+' independently receipted',sum(l.startswith(k+' sha ') and l.endswith('expected '+digest+' | observed '+digest+' | MATCH') for l in receipt),1)
        if k in ('C4201','C4756','C5819'):
            log(k,'historical wrapper/P12 exclusions only, original coordinator receipt. No other job logs opened.')
        else:raw(k)
    for k in list(pins)[18:]:raw(k)
    appointment=raw('C4038').decode('utf8')
    eq('appointed',all(s in appointment for s in ('241 环境由 118 原岗量、统筹核','以上不含任何读标签或评分许可')),True)
    eq('delegated engineering','工程、排期、资源和验收你代批' in raw('C13').decode('utf-8-sig'),True)
    eq('approval',order[2],'Action: read-only')
    eq('exclusive window',all(t in order[3] for t in ('2026-12-29 13:02','当日 14 时前','118 原岗','一次执行','12781、12787 两笔前台不动')),True)
    eq('original constraints',all(t in order[4] for t in ('首行只取设备帮助','不列数据目录','不试写','无标签或实验权限',pins['C5834'][1])),True)
    eq('recovery and handover','必须另从 C5838 的 pins 字典核得确切计数' in rec[4] and '本机通过后即把原 C5840 和 C5841 的唯一短口交给 118 原岗' in fix[4],True)
    eq('fixture and previous evidence', [lines(k)[-1] for k in ['C7633','C7653','C7657','C7670','C7674','C7676']],['RESULT: PASS']*6)
    post=lines('C7676')
    eq('review count and positive',(post[10],post[12],post[35]),('static input dictionary count observed 10 expected 10','original static review observed ACCEPTED_CHECK 10 expected ACCEPTED_CHECK 10',"complete entry observed (0, 'P06_CAPACITY_29N_ONLY') expected (0, 'P06_CAPACITY_29N_ONLY')"))
    eq('full frame check',post[38].startswith('whole public payload observed'),True)
    eq('negative and bound branches',tuple(sum(x.startswith(t) for x in post) for t in ('entry reject ','unknown ','extra not usable ','write over line','write under line','no exposed identity')), (7,2,4,1,1,1))
    for key,head in [('C7672','self '),('C5834','C7616 ')]:
        eq('after and before '+key,sum(x.startswith(head) and x.endswith('observed '+pins[key][1]+' expected '+pins[key][1]) for x in post),2)
    eq('original reviewer evidence',lines('C5839')[-1],'ACCEPTED_CHECK 10')
    command='python -B '+pins['C3895'][0]+' 10.4.42.241 --script '+pins['C5834'][0]+' --timeout 90'
    eq('literal order command',order[4].split('唯一命令 ')[1].split(' 。原脚本')[0],command)
    wrapper=raw('C3895').decode('utf-8-sig')
    eq('original account',all(x in wrapper for x in ("'thsxw@' + a.host","'BatchMode=yes'","'StrictHostKeyChecking=yes'","'10.4.42.241'","'bash --noprofile --norc -s'")),True)
    req=raw('C5834').decode('ascii')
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
            if Path(pins['C5834'][0]).name not in body:continue
            direct=bool(re.search(r'tools[.]exec_command\s*\(|sandbox_permissions\s*:|require_escalated',body))
            log('literal filename mention',pos,sha(body.encode()),'direct/tool escalation',direct)
            if direct:mentions.append(pos)
    eq('identifiable prior sends',mentions,[])
    home=(T/pins['C3895'][0]).parent/'ssh_log'
    eq('original audit root local permission',home.is_dir() and os.access(home,os.R_OK|os.W_OK),True)
    names=[v.name for v in home.iterdir() if v.is_dir()]
    n=len(names)+1
    log('names only numbering',max(int(v.split('_')[0]) for v in names if v.endswith('_10.4.42.241') and v.split('_')[0].isdigit()),'provisional',n)
    eq('available next number',('%04d_10.4.42.241'%n) not in names,True)
    eq('already received this request here',any((W/'records'/k).exists() for k in ('capacity_terminal.txt','verify_actual_n.txt')),False)
    log('Coordinator handed this foreground window to original 118, two ongoing P12 calls excluded. No withdrawal, conflicting order or prior submission observed in this session. No additional status probe.')
    raw('C3895')
    raw('C5834')
    now=dt.datetime.now(dt.timezone(dt.timedelta(hours=8)))
    log('Taipei preflight',now.isoformat())
    eq('active window',dt.datetime.fromisoformat('2026-12-29T13:02:00+08:00')<=now<dt.datetime.fromisoformat('2026-12-29T14:00:00+08:00'),True)
    log('command',command)
    me()
    log('RESULT: PASS')
print('P06 capacity preflight only.')
