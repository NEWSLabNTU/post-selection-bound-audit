from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[8]
O=W.parents[3]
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
    first=31167
    manual={
     "T5/cl_mainline_coord_resume_20261226/takeover/PRIMARY_ASSEMBLY_29Q.md": "前提 第0节 原单和本岗范围 C9500",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_ASSEMBLY_29Q.txt": "前提 第0节 原单和本岗范围 C9501",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/assembly5/records/zero_assembly.txt": "前提 第0节 原单和本岗范围 C9503",
     "T5/cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md": "前提 第0节 原单和本岗范围 C7012",
     "T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv": "前提 第0节 原单和本岗范围 C7013",
     "T5/cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt": "前提 第0节 原单和本岗范围 C7014",
     "T5/cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json": "前提 第0节 原单和本岗范围 C7015",
     "T5/cl_mainline_coord_resume_20261226/takeover/ORDER_ONCE_BY_KEEPER_29B.md": "前提 第0节 原单和本岗范围 C7536",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_ONCE_BY_KEEPER_29B.txt": "前提 第0节 原单和本岗范围 C7537",
     "T5/cl_mainline_coord_resume_20261226/takeover/AUX_35_ASSIGNMENTS_28K_r2.md": "前提 第0节 原单和本岗范围 C7565",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_AUX_35_ASSIGNMENTS_28K_r2.txt": "前提 第0节 原单和本岗范围 C7566",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/records/prior_combined.txt": "前提 第0节 原单和本岗范围 C9505",
     "T5/cl_mainline_coord_resume_20261226/takeover/records/AUX_PRIOR_29Q.tsv": "前提 第1节 领用与归口 C7260",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/records/own_29b.txt": "前提 第1节 领用与归口 C9507",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/records/prior_nm.txt": "前提 第1节 领用与归口 C9517",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28j/HANDOFF_NM_28J.md": "前提 第2节 各颗已交和缺件 C3710",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28j/CLAIMS_HANDOFF_NM_28J.txt": "前提 第2节 各颗已交和缺件 C3711",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k/HANDOFF_NM_28K.md": "前提 第2节 各颗已交和缺件 C9514",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k/CLAIMS_HANDOFF_NM_28K.txt": "前提 第2节 各颗已交和缺件 C9515",
     "T5/cl_mainline_coord_resume_20261226/takeover/RECEIPT_AUX_28K_r2.md": "前提 第2节 各颗已交和缺件 C7202",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_AUX_28K_r2.txt": "前提 第2节 各颗已交和缺件 C7203",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/records/reuse_nm.txt": "前提 第2节 各颗已交和缺件 C9519",
     "T5/cl_mainline_coord_resume_20261226/takeover/AUX_RESUME_29Q.md": "背景 独立格式项 C9510",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_AUX_RESUME_29Q.txt": "背景 独立格式项 C9511",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/records/zero_auxq.txt": "背景 独立格式项 C9513",
     "T5/cl_mainline_coord_resume_20261226/takeover/records/AUX_QUEUE_29Q.tsv": "背景 独立格式项 C7195",
     "T5/cl_mainline_coord_resume_20261226/takeover/DISPATCH_N10_FORMAT_28K.md": "背景 独立格式项 C7204",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_N10_FORMAT_28K.txt": "背景 独立格式项 C7205",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/HANDOFF_NM_FORMAT_28K.md": "背景 独立格式项 C3740",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/CLAIMS_HANDOFF_NM_FORMAT_28K.txt": "背景 独立格式项 C3741",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/records/trace_format.txt": "背景 独立格式项 C3742",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/records/keys_format.txt": "背景 独立格式项 C3743",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/assembly5/zero_assembly.py": "工具 本机核出处 C9502",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/prior_combined.py": "工具 本机核出处 C9504",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/own_29b.py": "工具 本机核出处 C9506",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/zero_auxq.py": "工具 本机核出处 C9512",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/prior_nm.py": "工具 本机核出处 C9516",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/reuse_nm.py": "工具 本机核出处 C9518",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/five06/scan_five.py": "背景 前单收尾 C9416",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/five06/records/scan_five.txt": "背景 前单收尾 C9417",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/five06/lex_five.py": "背景 前单收尾 C9418",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/five06/records/lex_five.txt": "背景 前单收尾 C9419",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/five06/STOP_CL131_FIVE_29Q.md": "背景 前单收尾 C9470",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/five06/CLAIMS_STOP_CL131_FIVE_29Q.txt": "背景 前单收尾 C9471",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/five06/records/gate_STOP_CL131_FIVE_29Q.txt": "背景 前单收尾 C9472",
     "C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl": "工具 本会话",
     "T5/cl958_reviewer_tools_v6/r3/gate_all.py": "工具 文证自动核查",
     "T5/cl958_reviewer_tools_v6/r3/commit_gate.py": "工具 文证自动核查",
     "T5/cl836_reviewer_superseded_check/superseded_check.py": "工具 文证自动核查",
     "T5/cl834_reviewer_dispatch_conflict_check/handover_digest.py": "工具 文证自动核查",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/HANDOFF_118_ASSEMBLY5_29Q.md": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/CLAIMS_HANDOFF_118_ASSEMBLY5_29Q.txt": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/HANDOFF_118_ASSEMBLY5_29Q.md.nowfill": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/records/gate_HANDOFF_118_ASSEMBLY5_29Q.txt": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/lex_5q.py": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/records/lex_5q.txt": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/five06/STOP_CL131_FIVE_29Q.md.nowfill": "工具 原异常填时备份",
     "T5/cl1332_mtr_nuplan_118/admin_29b": "工具 只核目录与单层交接名",
     "T5/cl1332_mtr_nuplan_118/aux_28i": "工具 只核目录与单层交接名",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28j": "工具 只核目录与单层交接名",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28j_parent": "工具 只核目录与单层交接名",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k": "工具 只核目录与单层交接名",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format": "工具 只核目录与单层交接名"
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
    log("SSH MANUAL No server commands or measurement in this local assignment. Closing receipts from earlier work belong to their own interventions. No server time to report.")
    for sub in [W]:
        for g in [sub,sub/'records']:
            for name in sorted(g.iterdir()):
                if name.is_file():
                    k='T5/'+name.relative_to(T).as_posix()
                    if k not in manual:manual[k]='工具 自用脚本或交接记录'
    for p,v in sorted(manual.items()): log(v,p,'mention',known.get(p,'manual'))
    log('SCOPE end',end,'session only. Local-only assignment. Prior stop report gate may check its earlier cited administrative receipts. Reviewer gate engine follows its declared bindings. Post-snapshot final gate, report, adjacent receipt and SHA readback are manual additions.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
