from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[6]
O=W.parent.parent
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
    first=30296
    manual={
     "T5/cl_mainline_coord_resume_20261226/takeover/P12_OWNER_BRIDGES_29P.md": "前提 0 派单和共用前提 C9100",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_OWNER_BRIDGES_29P.txt": "前提 0 派单和共用前提 C9101",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/records/zero_bridge.txt": "前提 0 派单和共用前提 C9103",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/records/basis_port.txt": "前提 0 派单和共用前提 C9105",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/records/basis_consume.txt": "前提 0 派单和共用前提 C9112",
     "T5/cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md": "前提 0 派单和共用前提 C7012",
     "T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv": "前提 0 派单和共用前提 C7013",
     "T5/cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt": "前提 0 派单和共用前提 C7014",
     "T5/cl_mainline_coord_resume_20261226/takeover/records/ports_29p01.py": "前提 0 派单和共用前提 C7112",
     "T5/cl_mainline_coord_resume_20261226/takeover/records/ports_29p01.txt": "前提 0 派单和共用前提 C7113",
     "T5/cl_mainline_coord_resume_20261226/takeover/PRIMARY_CONTACT_29P.md": "前提 0 派单和共用前提 C7057",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_CONTACT_29P.txt": "前提 0 派单和共用前提 C7058",
     "T5/cl_mainline_coord_resume_20261226/takeover/PRIMARY_HANDOFF_BOUNDARIES_29O.md": "前提 0 派单和共用前提 C7025",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt": "前提 0 派单和共用前提 C7043",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/HANDOFF_118_LINK_29OP.md": "前提 0 派单和共用前提 C9050",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/CLAIMS_HANDOFF_118_LINK_29OP.txt": "前提 0 派单和共用前提 C9051",
     "T5/cl_mainline_coord_resume_20261226/takeover/P06_CURRENT_BASE_AND_P12_MEASURE_29O.md": "前提 1 同范围单口与原观察边界 C7020",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt": "前提 1 同范围单口与原观察边界 C7038",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/combined_29p.sh": "前提 1 同范围单口与原观察边界 C7106",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/build.py": "前提 1 同范围单口与原观察边界 C7109",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/records/build.txt": "前提 1 同范围单口与原观察边界 C7110",
     "T5/cl_mainline_coord_resume_20261226/takeover/P12_HOME_OBSERVE_29O_r2.md": "前提 1 同范围单口与原观察边界 C9109",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_HOME_OBSERVE_29O_r2.txt": "前提 1 同范围单口与原观察边界 C9110",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/capacity_29o.sh": "前提 1 同范围单口与原观察边界 C6366",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/P12_HOME_EFFECTIVE_29O.sh": "前提 1 同范围单口与原观察边界 C9106",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/records/core_to_combined.diff": "前提 1 同范围单口与原观察边界 C9150",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/records/home_to_combined.diff": "前提 1 同范围单口与原观察边界 C9151",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/PLAN.txt": "前提 2 回收、投影和控制 C7105",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/receive.py": "前提 2 回收、投影和控制 C7107",
     "T5/cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/SHIFT_O.txt": "前提 2 回收、投影和控制 C9107",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/join_29p.py": "前提 2 回收、投影和控制 C9113",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/records/join_only.diff": "前提 2 回收、投影和控制 C9152",
     "T5/cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md": "前提 3 原消费与额度条件 C7096",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_BUDGET_29N.txt": "前提 3 原消费与额度条件 C7097",
     "T5/cl_mainline_coord_resume_20261226/takeover/P12_EFFECTIVE_SPACE_29O.md": "前提 3 原消费与额度条件 C8600",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_EFFECTIVE_SPACE_29O.txt": "前提 3 原消费与额度条件 C8601",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/HANDOFF_QUOTA_O.md": "前提 3 原消费与额度条件 C6576",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/CLAIMS_HANDOFF_QUOTA_O.txt": "前提 3 原消费与额度条件 C6577",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/fd_effective.py": "前提 3 原消费与额度条件 C8606",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py": "前提 3 原消费与额度条件 C6443",
     "T5/cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/desk_o.py": "前提 3 原消费与额度条件 C9108",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/records/first.txt": "前提 4 增量验收 C7108",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/test.py": "前提 4 增量验收 C7111",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/accept_port.py": "前提 4 增量验收 C9114",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/PLAN_PORT_118.md": "前提 4 增量验收 C9115",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/CLAIMS_PLAN_PORT_118.txt": "前提 4 增量验收 C9116",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/records/gate_PLAN_PORT_118.txt": "前提 4 增量验收 C9117",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/records/accept_port.txt": "前提 4 增量验收 C9118",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/records/terminal_port.txt": "前提 4 增量验收 C9119",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/HANDOFF_P12Q_29O01.md": "背景 旧时点不作临发保证 C8785",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/CLAIMS_HANDOFF_P12Q_29O01.txt": "背景 旧时点不作临发保证 C8786",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/link06.py": "背景 原交接末段和软件来源复用 C8820",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/accept_link06.txt": "背景 原交接末段和软件来源复用 C8922",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/project_current.txt": "背景 原交接末段和软件来源复用 C8927",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/records/accept_identity08.txt": "背景 原交接末段和软件来源复用 C9011",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/scan_delivery.py": "背景 原交接末段和软件来源复用 C9014",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/records/scan_delivery.txt": "背景 原交接末段和软件来源复用 C9015",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/records/gate_HANDOFF_118_LINK_29OP.txt": "背景 原交接末段和软件来源复用 C9052",
     "T5/cl_mainline_coord_resume_20261226/takeover/p06_later_29n/envpath/HANDOFF_P06_ENVPATH_29N.md": "背景 原交接末段和软件来源复用 C5934",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/HANDOFF_P06_SOFT_N.md": "背景 原交接末段和软件来源复用 C6328",
     "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_BASE_29L.md": "背景 原交接末段和软件来源复用 C6804",
     "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/HANDOFF_P06_DEPLOY_29L.md": "背景 原交接末段和软件来源复用 C5597",
     "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_29K.md": "背景 原交接末段和软件来源复用 C5180",
     "T5/cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh": "背景 原交接末段和软件来源复用 C4416",
     "T5/cl_mainline_coord_resume_20261226/takeover/PRIMARY_BIND_AND_PREP_29N.md": "背景 原交接末段和软件来源复用 C5878",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/zero_bridge.py": "工具 脚本 C9102",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/basis_port.py": "工具 脚本 C9104",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/basis_consume.py": "工具 脚本 C9111",
     "C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl": "工具 本会话",
     "T5/cl958_reviewer_tools_v6/r3/gate_all.py": "工具 文证自动核查",
     "T5/cl958_reviewer_tools_v6/r3/commit_gate.py": "工具 文证自动核查",
     "T5/cl836_reviewer_superseded_check/superseded_check.py": "工具 文证程序自动调用",
     "T5/cl834_reviewer_dispatch_conflict_check/handover_digest.py": "工具 文证程序自动调用",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/HANDOFF_PORT_118.md": "工具 截止后交接",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/CLAIMS_HANDOFF_PORT_118.txt": "工具 截止后交接",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/records/gate_HANDOFF_PORT_118.txt": "工具 截止后交接",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/HANDOFF_PORT_118.md.nowfill": "工具 截止后交接"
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
    for sub in [W]:
        for g in [sub,sub/'records']:
            for name in sorted(g.iterdir()):
                if name.is_file():
                    k='T5/'+name.relative_to(T).as_posix()
                    if k not in manual:manual[k]='工具 自用脚本或交接记录'
    for p,v in sorted(manual.items()): log(v,p,'mention',known.get(p,'manual'))
    log('SCOPE end',end,'session only. No new server command intended. Reviewer gate engine follows its declared bindings. Post-snapshot final gate, report, adjacent receipt and SHA readback are manual additions.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
