from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[7]
O=W.parents[2]
R=O/'ready2_link_r2'
A=O/'ready2'
H=T/'cl_mainline_coord_resume_20261226/takeover'
Z=W/'records'
Z.mkdir(exist_ok=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def log(*a): print(*a,file=out,flush=True)
def eq(k,x,y):
    log(k,'observed=',x,'expected=',y)
    if x!=y: raise ValueError(k)
def pin(p,h):
    eq(str(p)+' exists',p.is_file(),True)
    b=p.read_bytes()
    eq(str(p),sha(b),h)
    return b
def pair(p,h,c):
    b=pin(p.with_name('CLAIMS_'+p.stem+'.txt'),c).decode('utf-8-sig').splitlines()
    eq(p.name+' last',b[-1],'RESULT: PASS')
    row=[x for x in b if h in x]
    log('receipt line',row)
    eq(p.name+' recorded SHA',any(h in x for x in row),True)
    return pin(p,h).decode('utf-8-sig')
def put(p,b):
    with p.open('xb') as f: f.write(b)
    eq(str(p),sha(p.read_bytes()),sha(b))
def run():
    from collections import Counter
    src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
    first=30587
    manual={
     "T5/cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md": "前提 第零步 受理与范围 C7012",
     "T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv": "前提 第零步 受理与范围 C7013",
     "T5/cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt": "前提 第零步 受理与范围 C7014",
     "T5/cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json": "前提 第零步 受理与范围 C7015",
     "T5/cl_mainline_coord_resume_20261226/takeover/P12_WOMD_29A_EVIDENCE.md": "前提 第零步 受理与范围 C7186",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_WOMD_29A_EVIDENCE.txt": "前提 第零步 受理与范围 C7187",
     "T5/cl_mainline_coord_resume_20261226/takeover/records/initial_29q.txt": "前提 第零步 受理与范围 C7188",
     "T5/cl_mainline_coord_resume_20261226/takeover/PRIMARY_RUNWAY_29Q.md": "前提 第零步 受理与范围 C9200",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_RUNWAY_29Q.txt": "前提 第零步 受理与范围 C9201",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/records/zero_29q.txt": "前提 第零步 受理与范围 C9203",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/records/basis_29q.txt": "前提 第零步 受理与范围 C9206",
     "T5/cl_mainline_coord_resume_20261226/takeover/OBSERVE_P12_ND_DT_29Q_r2.md": "前提 第零步 受理与范围 C9220",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_OBSERVE_P12_ND_DT_29Q_r2.txt": "前提 第零步 受理与范围 C9221",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/records/zero_observe_q.txt": "前提 第零步 受理与范围 C9223",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/records/before_q.txt": "前提 第零步 受理与范围 C9225",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/HANDOFF_PORT_118.md": "前提 第零步 受理与范围 C7179",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/CLAIMS_HANDOFF_PORT_118.txt": "前提 第零步 受理与范围 C7180",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/PLAN.txt": "前提 第1节 站端单次与回执 C7105",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/combined_29p.sh": "前提 第1节 站端单次与回执 C7106",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/receive.py": "前提 第1节 站端单次与回执 C7107",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/records/first.txt": "前提 第1节 站端单次与回执 C7108",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log.py": "前提 第1节 站端单次与回执 C7189",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/records/issued_q.json": "前提 第1节 站端单次与回执 C9226",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/records/receive_q.txt": "前提 第1节 站端单次与回执 C9228",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12860_10.4.42.241/meta.json": "前提 第1节 站端单次与回执 C9229",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12860_10.4.42.241/request.txt": "前提 第1节 站端单次与回执 C9230",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12860_10.4.42.241/stdout.txt": "前提 第1节 站端单次与回执 C9231",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12860_10.4.42.241/stderr.txt": "前提 第1节 站端单次与回执 C9232",
     "T5/cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md": "前提 第2节 计量和入口 C7096",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_BUDGET_29N.txt": "前提 第2节 计量和入口 C7097",
     "T5/cl_mainline_coord_resume_20261226/takeover/PRIMARY_HANDOFF_BOUNDARIES_29O.md": "前提 第2节 计量和入口 C7025",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt": "前提 第2节 计量和入口 C7043",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/join_29p.py": "前提 第2节 计量和入口 C9113",
     "T5/cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/SHIFT_O.txt": "前提 第2节 计量和入口 C9107",
     "T5/cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/desk_o.py": "前提 第2节 计量和入口 C9108",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py": "前提 第2节 计量和入口 C6443",
     "T5/cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/preflight_o.py": "前提 第2节 计量和入口 C9204",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/finite_29q.py": "前提 第2节 计量和入口 C9207",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/accept_29q.py": "前提 第3节 验收和差异 C9208",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/PLAN_29Q.md": "前提 第3节 验收和差异 C9209",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/CLAIMS_PLAN_29Q.txt": "前提 第3节 验收和差异 C9210",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/records/gate_PLAN_29Q.txt": "前提 第3节 验收和差异 C9211",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/records/accept_29q.txt": "前提 第3节 验收和差异 C9212",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/records/terminal_29q.txt": "前提 第3节 验收和差异 C9213",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/records/join.diff": "前提 第3节 验收和差异 C9214",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/records/project.diff": "前提 第3节 验收和差异 C9215",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/records/select.diff": "前提 第3节 验收和差异 C9216",
     "T5/cl_mainline_coord_resume_20261226/takeover/P12_HOME_OBSERVE_29O_r2.md": "背景 上一轮普通依据与扫描 C7190",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_HOME_OBSERVE_29O_r2.txt": "背景 上一轮普通依据与扫描 C7191",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/fd_effective.py": "背景 上一轮普通依据与扫描 C8606",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/records/scan_port.txt": "背景 上一轮普通依据与扫描 C9181",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/records/basis_consume.txt": "背景 上一轮普通依据与扫描 C9112",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/records/basis_port.txt": "背景 上一轮普通依据与扫描 C9105",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/zero_29q.py": "工具 本地核对 C9202",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/basis_29q.py": "工具 本地核对 C9205",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/zero_observe_q.py": "工具 本地核对 C9222",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/before_q.py": "工具 本地核对 C9224",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/receive_q.py": "工具 本地核对 C9227",
     "C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl": "工具 本会话",
     "T5/cl958_reviewer_tools_v6/r3/gate_all.py": "工具 文证自动核查",
     "T5/cl958_reviewer_tools_v6/r3/commit_gate.py": "工具 文证自动核查",
     "T5/cl836_reviewer_superseded_check/superseded_check.py": "工具 文证自动核查",
     "T5/cl834_reviewer_dispatch_conflict_check/handover_digest.py": "工具 文证自动核查",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/index.jsonl": "工具 包装器只追加不读",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log": "工具 包装器及发前只核编号",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/records/gate_HANDOFF_PORT_118.txt": "工具 原交接收尾",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/HANDOFF_PORT_118.md.nowfill": "工具 原交接收尾",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/PLAN_29Q.md.nowfill": "工具 文证和截止后交付",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/HANDOFF_118_29Q.md": "工具 文证和截止后交付",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/CLAIMS_HANDOFF_118_29Q.txt": "工具 文证和截止后交付",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/HANDOFF_118_29Q.md.nowfill": "工具 文证和截止后交付",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/records/gate_HANDOFF_118_29Q.txt": "工具 文证和截止后交付"
    }
    log('SCOPE own Codex JSONL only',src,'first line',first)
    log('Calls only, no tool outputs. SHA256 input and line, available command/file events. Pattern hits can be code literals. No inference of OS-wide activity.')
    risk=re.compile(r'(?i)(?<![\w.])(?:rm|rmdir|del|erase|move|mv|unlink|shutil\.rmtree|os\.remove|os\.unlink|remove-item|move-item|clear-content|set-content|kill|stop-process|ssh|ssh_log\.py|scp|curl|wget|sudo|git\s+(?:reset|push|clean|restore)|start-process|invoke-webrequest)(?![\w.])|\.(?:unlink|rmdir|rename|replace_file)\s*\(')
    known={}; counts=Counter(); flags=[]; offsets=[]; ignores=[]
    end=0
    with src.open('rb') as f:
        for i,b in enumerate(f,1):
            if i<first or not b.endswith(b'\n'): continue
            end=i
            try: o=json.loads(b)
            except ValueError:
                ignores.append(i)
                continue
            e=o.get('payload',{})
            if not isinstance(e,dict):continue
            k=e.get('type',''); typ=o.get('type','')
            if typ=='response_item' and k in ('custom_tool_call','function_call'):
                body=str(e.get('input',e.get('arguments',''))); mode='call'
                ops=re.findall(r"""(?:eval\(load\(['"]([a-z0-9_]+)['"]\)\)|tools\.([a-z_]+))""",body)
                note=(e.get('name'),e.get('call_id'),sha(body.encode()),[x or y for x,y in ops][:18])
            elif k in ('exec_command_end','apply_patch_end','item_completed'):
                item=e.get('item',{}) if k=='item_completed' else e
                if not isinstance(item,dict):continue
                what=item.get('type','')
                if what in ('command_execution','CommandExecution','exec_command_end'):
                    c=item.get('command','')
                    body=str(c[-1]) if isinstance(c,list) and c else str(c)
                    mode='shell';note=(body,item.get('exit_code',item.get('exitCode')))
                elif what in ('FileChange','file_change','apply_patch_end'):
                    files=item.get('changes',{})
                    body=' '.join(str(x if isinstance(x,str) else x.get('path','')) for x in files if isinstance(x,(str,dict)))
                    mode='edit';note=body
                else:continue
            else:continue
            counts[mode]+=1
            offsets.append(i)
            hits=[(m.start(),m.group()) for m in risk.finditer(body)]
            if hits: flags.append((mode,i,hits))
            log(mode,i,o.get('timestamp'),note,'lex',hits)
            s=body.lower().replace(chr(92),'/')
            for p in manual:
                if p not in known and p.rsplit('/',1)[-1].lower() in s:known[p]=i
    log('SUMMARY',first,end,dict(counts),'unparsed',ignores)
    log('FLAG lexical occurrences only',flags)
    log('HEADER manual supplements by-design files, text references and dynamic filenames. First mention not proof of opening. Background references can be earlier files. No inspection of target paths by this scan.')
    log("SSH MANUAL 1 in-scope issued command from step_q/records/issued_q.json, preserved wrapper result recorded there. Original request.txt L1-252 CRLF copy, submitted LF combined_29p.sh L1-252, meta.json L1-10, stdout.txt L1, stderr.txt zero bytes. Observation 2026-12-29T22:25:36+08:00 to 22:25:38+08:00 per wrapper. Index append by wrapper only. No index read.")
    for sub in [W]:
        for g in [sub,sub/'records']:
            for name in sorted(g.iterdir()):
                if name.is_file():
                    k='T5/'+name.relative_to(T).as_posix()
                    if k not in manual:manual[k]='工具 自用脚本或交接记录'
    for p,v in sorted(manual.items()): log(v,p,'mention',known.get(p,'manual'))
    log('SCOPE end',end,'session only. One authorized wrapper call. #12860 if present in shell events is the only issuance. No other SSH logs opened. Reviewer gate engine follows its declared bindings. Post-snapshot final gate, report, adjacent receipt and SHA readback are manual additions.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
