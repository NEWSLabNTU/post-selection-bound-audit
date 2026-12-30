from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[11]
O=W.parents[6]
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
    first=37903
    manual={
  "T5/cl_mainline_coord_resume_20261226/takeover/P06_ISSUE_PREP_30K.md": "前提 第0节 原令、回执、核对、批复口径及分工 C9100",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_ISSUE_PREP_30K.txt": "前提 第0节 原令、回执、核对、批复口径及分工 C9101",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/zero_issue_k.py": "前提 第0节 原令、回执、核对、批复口径及分工 C9102",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/zero_issue_k.txt": "前提 第0节 原令、回执、核对、批复口径及分工 C9103",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/sources_issue_k2.py": "前提 第0节 原令、回执、核对、批复口径及分工 C9105",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/sources_issue_k2.txt": "前提 第0节 原令、回执、核对、批复口径及分工 C9106",
  "T5/cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md": "前提 第0节 原令、回执、核对、批复口径及分工 C7012",
  "T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv": "前提 第0节 原令、回执、核对、批复口径及分工 C7013",
  "T5/cl_mainline_coord_resume_20261226/takeover/P06_JOIN_30J.md": "前提 第0节 原令、回执、核对、批复口径及分工 C8903",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_JOIN_30J.txt": "前提 第0节 原令、回执、核对、批复口径及分工 C8904",
  "T5/cl_mainline_coord_resume_20261226/takeover/P06_AUTH_30J.md": "前提 第0节 原令、回执、核对、批复口径及分工 C6720",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_AUTH_30J.txt": "前提 第0节 原令、回执、核对、批复口径及分工 C6721",
  "T5/cl_mainline_coord_resume_20261226/takeover/P09_P06_APPOINTMENTS_29H.md": "前提 第0节 原令、回执、核对、批复口径及分工 C8867",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/mandate_g.txt": "前提 第0节 原令、回执、核对、批复口径及分工 C5028",
  "T5/cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/duty_30k/DUTY_MTR_06_30K.md": "前提 第0节 原令、回执、核对、批复口径及分工 C9062",
  "T5/cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/duty_30k/CLAIMS_DUTY_MTR_06_30K.txt": "前提 第0节 原令、回执、核对、批复口径及分工 C9063",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_GATE_30J.md": "前提 第0节 原令、回执、核对、批复口径及分工 C9059",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_HANDOFF_GATE_30J.txt": "前提 第0节 原令、回执、核对、批复口径及分工 C9061",
  "T5/cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/mtr_binding.py": "前提 第1节 登记身份、协议、原口、保管及独立核交 C9107",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md": "前提 第1节 登记身份、协议、原口、保管及独立核交 C9108",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.bindings.in": "前提 第1节 登记身份、协议、原口、保管及独立核交 C9109",
  "T5/cl_mainline_coord_resume_20261226/takeover/MTR_NUPLAN_EXISTING_A_29P.md": "前提 第1节 登记身份、协议、原口、保管及独立核交 C9110",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_MTR_NUPLAN_EXISTING_A_29P.txt": "前提 第1节 登记身份、协议、原口、保管及独立核交 C9111",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/enter_request06_j.py": "前提 第1节 登记身份、协议、原口、保管及独立核交 C9112",
  "T5/cl131_post_seed2_tools/tools/cl131/common.py": "前提 第1节 登记身份、协议、原口、保管及独立核交 C9113",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/protocol_k.py": "前提 第1节 登记身份、协议、原口、保管及独立核交 C9115",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/protocol_k.txt": "前提 第1节 登记身份、协议、原口、保管及独立核交 C9116",
  "T5/cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py": "前提 第1节 登记身份、协议、原口、保管及独立核交 C8912",
  "T5/cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md": "前提 第1节 登记身份、协议、原口、保管及独立核交 C9070",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_FIRST_06H_r2.md": "前提 第1节 登记身份、协议、原口、保管及独立核交 C6724",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CALL_GATE_ENTRY_J.txt": "前提 第1节 登记身份、协议、原口、保管及独立核交 C9060",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/purpose06_k.py": "前提 第1节 登记身份、协议、原口、保管及独立核交 C9117",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/review06_k.py": "前提 第1节 登记身份、协议、原口、保管及独立核交 C9118",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CALL_ISSUE_30K.txt": "前提 第1节 登记身份、协议、原口、保管及独立核交 C9119",
  "T5/cl1001_wayformer_s07_s08_f3_scoring_prep/exec/gen_real_f3.py": "前提 第2节 原制件与核交先例仅看程序，权威日志分工、开发与留出交接 C9012",
  "T5/cl1001_wayformer_s07_s08_f3_scoring_prep/exec/reconcile_real_f3.py": "前提 第2节 原制件与核交先例仅看程序，权威日志分工、开发与留出交接 C9014",
  "T5/cl_mainline_coord_resume_20261226/takeover/records/custodian_initial_30k.py": "前提 第2节 原制件与核交先例仅看程序，权威日志分工、开发与留出交接 C9045",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper06.py": "前提 第2节 原制件与核交先例仅看程序，权威日志分工、开发与留出交接 C9068",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P06_JOIN_30J.md": "前提 第2节 原制件与核交先例仅看程序，权威日志分工、开发与留出交接 C9043",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P06_JOIN_30J.txt": "前提 第2节 原制件与核交先例仅看程序，权威日志分工、开发与留出交接 C9044",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/HANDOFF_08_N.md": "前提 第3节 旧交接已持行政出处，只作原时点佐证 C6706",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/CLAIMS_HANDOFF_08_N.txt": "前提 第3节 旧交接已持行政出处，只作原时点佐证 C6707",
  "T5/cl_mainline_coord_resume_20261226/takeover/DISPATCH_MTR_08_HELDOUT_29M.md": "前提 第3节 旧交接已持行政出处，只作原时点佐证 C6710",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_MTR_08_HELDOUT_29M.txt": "前提 第3节 旧交接已持行政出处，只作原时点佐证 C6711",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/accept_issue_k.py": "前提 第4节 仅本机验收和原始回执 C9120",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/PLAN_ISSUE_30K.md": "前提 第4节 仅本机验收和原始回执 C9121",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_PLAN_ISSUE_30K.txt": "前提 第4节 仅本机验收和原始回执 C9122",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_PLAN_ISSUE_30K.txt": "前提 第4节 仅本机验收和原始回执 C9123",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/accept_issue_k.txt": "前提 第4节 仅本机验收和原始回执 C9127",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/sources_issue_k.py": "背景 未执行初稿、旧交接工具和同单先前已核依据。上轮事项不重办 C9104",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_KEEP_G.md": "背景 未执行初稿、旧交接工具和同单先前已核依据。上轮事项不重办 C5047",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_KEEP_G.txt": "背景 未执行初稿、旧交接工具和同单先前已核依据。上轮事项不重办 C5048",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py": "背景 未执行初稿、旧交接工具和同单先前已核依据。上轮事项不重办 C5013",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/compose.py": "背景 未执行初稿、旧交接工具和同单先前已核依据。上轮事项不重办 C6124",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.request.in": "背景 未执行初稿、旧交接工具和同单先前已核依据。上轮事项不重办 C6717",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/owner_offline_j.txt": "背景 未执行初稿、旧交接工具和同单先前已核依据。上轮事项不重办 C6729",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/scan_join_end_j.py": "背景 未执行初稿、旧交接工具和同单先前已核依据。上轮事项不重办 C6883",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/scan_join_end_j.txt": "背景 未执行初稿、旧交接工具和同单先前已核依据。上轮事项不重办 C6884",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_P06_JOIN_30J.txt": "背景 未执行初稿、旧交接工具和同单先前已核依据。上轮事项不重办 C6982",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/scan_issue_k.py": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/scan_issue_k.txt": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_ISSUE_30K.md": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_ISSUE_30K.txt": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_ISSUE_30K.txt": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl958_reviewer_tools_v6/r3/gate_all.py": "工具 原文证程序按既有设计读取引用和自有依赖",
  "C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl": "工具 本会话原记录",
  "C:/Users/12254/.codex/skills/research-core/SKILL.md": "工具 沿原第七版已读技能",
  "C:/Users/12254/.codex/skills/research-analysis/SKILL.md": "工具 沿原第七版已读技能"
}
    log('SCOPE own Codex JSONL only',src,'first line',first)
    log('Calls only, no tool outputs. SHA256 input and line, available command/file events. Pattern hits can be code literals. No inference of OS-wide activity.')
    risk=re.compile(r'(?i)(?<![\w.])(?:rm|rmdir|del|erase|move|mv|unlink|shutil\.rmtree|os\.remove|os\.unlink|remove-item|move-item|clear-content|set-content|kill|stop-process|ssh|ssh_log\.py|scp|curl|wget|sudo|urllib|web__run|subprocess\.run|git\s+(?:reset|push|clean|restore)|start-process|invoke-webrequest)(?![\w.])|\.(?:unlink|rmdir|rename|replace_file)\s*\(')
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
            if e.get('type')=='message' and e.get('role')=='assistant' and '#12890 已实退，241 共用短口已交还' in str(e.get('content')):log('RETURNED',i,o.get('timestamp'),'12890')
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
            if hits:
                flags.append((mode,i,hits))
                for st,word in hits:log('CONTEXT',i,word,repr(body[max(0,st-54):st+86]))
            log(mode,i,o.get('timestamp'),note,'lex',hits)
            s=body.lower().replace(chr(92),'/')
            for p in manual:
                if p not in known and p.rsplit('/',1)[-1].lower() in s:known[p]=i
    log('SUMMARY',first,end,dict(counts),'unparsed',ignores)
    log('FLAG lexical occurrences only',flags)
    log('HEADER manual supplements by-design files, text references and dynamic filenames. First mention not proof of opening. Background references can be earlier files. No inspection of target paths by this scan.')
    log('SSH no station call for this order. Only the narrow assignment, own session and local records. No grant, private evidence, business inputs or log requested. Prior administrative record references are citations only.')
    for p,v in sorted(manual.items()): log(v,p,'mention',known.get(p,'manual'))
    log('SCOPE end',end,'session only. No other session opened. Reviewer gate reads citations and its own dependencies. Report and final gate after cutoff covered by hand.')

with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
