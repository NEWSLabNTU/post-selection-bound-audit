from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[2]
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
    first=31373
    manual={
     "T5/cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md": "前提 第0节 派发与复用 C7012",
     "T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv": "前提 第0节 派发与复用 C7013",
     "T5/cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt": "前提 第0节 派发与复用 C7014",
     "T5/cl_mainline_coord_resume_20261226/takeover/AUX_RESUME_29Q.md": "前提 第0节 派发与复用 C9510",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_AUX_RESUME_29Q.txt": "前提 第0节 派发与复用 C9511",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/records/zero_auxq.txt": "前提 第0节 派发与复用 C9513",
     "T5/cl_mainline_coord_resume_20261226/takeover/records/AUX_QUEUE_29Q.tsv": "前提 第0节 派发与复用 C7195",
     "T5/cl_mainline_coord_resume_20261226/takeover/RECEIPT_AUX_28K_r2.md": "前提 第0节 派发与复用 C7202",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_AUX_28K_r2.txt": "前提 第0节 派发与复用 C7203",
     "T5/cl_mainline_coord_resume_20261226/takeover/DISPATCH_N10_FORMAT_28K.md": "前提 第0节 派发与复用 C7204",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_N10_FORMAT_28K.txt": "前提 第0节 派发与复用 C7205",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k/HANDOFF_NM_28K.md": "前提 第0节 派发与复用 C9514",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k/CLAIMS_HANDOFF_NM_28K.txt": "前提 第0节 派发与复用 C9515",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/records/prior_nm.txt": "前提 第0节 派发与复用 C9517",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/records/reuse_nm.txt": "前提 第0节 派发与复用 C9519",
     "T5/cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/registered_scores.py": "前提 第1节 接口逐行对应 C3744",
     "T5/cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/scoring.py": "前提 第1节 接口逐行对应 C3747",
     "T5/cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/ledger.py": "前提 第1节 接口逐行对应 C3765",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k/noise06_window.py": "前提 第1节 接口逐行对应 C3780",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/records/source_links.txt": "前提 第1节 接口逐行对应 C9564",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/HANDOFF_NM_FORMAT_28K.md": "前提 第2节 缺口及验收边界 C3740",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/CLAIMS_HANDOFF_NM_FORMAT_28K.txt": "前提 第2节 缺口及验收边界 C3741",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/records/trace_format.txt": "前提 第2节 缺口及验收边界 C3742",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/records/keys_format.txt": "前提 第2节 缺口及验收边界 C3743",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/records/raw_lexical_input.txt": "前提 第3节 本机引注工具纠正 C9626",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/records/citation_tool_reason.txt": "前提 第3节 本机引注工具纠正 C9627",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/records/prepare_citation_edit.txt": "前提 第3节 本机引注工具纠正 C9629",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/records/citations_01.js": "前提 第3节 本机引注工具纠正 C9630",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/records/citations_02.js": "前提 第3节 本机引注工具纠正 C9631",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/records/citations.diff": "前提 第3节 本机引注工具纠正 C9632",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/scan_5q.py": "背景 上一交接和共同扫描 C9520",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/records/scan_5q.txt": "背景 上一交接和共同扫描 C9521",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/lex_5q.py": "背景 上一交接和共同扫描 C9522",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/records/lex_5q.txt": "背景 上一交接和共同扫描 C9523",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/HANDOFF_118_ASSEMBLY5_29Q.md": "背景 上一交接和共同扫描 C9560",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/CLAIMS_HANDOFF_118_ASSEMBLY5_29Q.txt": "背景 上一交接和共同扫描 C9561",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/records/gate_HANDOFF_118_ASSEMBLY5_29Q.txt": "背景 上一交接和共同扫描 C9562",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/zero_auxq.py": "工具 本机审阅 C9512",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/prior_nm.py": "工具 本机审阅 C9516",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/reuse_nm.py": "工具 本机审阅 C9518",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/source_links.py": "工具 本机审阅 C9563",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/raw_lexical_input.py": "工具 本机审阅 C9625",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/prepare_citation_edit.py": "工具 本机审阅 C9628",
     "C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl": "工具 本会话",
     "T5/cl958_reviewer_tools_v6/r3/gate_all.py": "工具 文证自动核查",
     "T5/cl958_reviewer_tools_v6/r3/commit_gate.py": "工具 文证自动核查",
     "T5/cl836_reviewer_superseded_check/superseded_check.py": "工具 文证自动核查",
     "T5/cl834_reviewer_dispatch_conflict_check/handover_digest.py": "工具 文证自动核查",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/HANDOFF_N10_LINKS_29Q.md": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/CLAIMS_HANDOFF_N10_LINKS_29Q.txt": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/HANDOFF_N10_LINKS_29Q.md.nowfill": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/records/gate_HANDOFF_N10_LINKS_29Q.txt": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/lex_n10q.py": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/records/lex_n10q.txt": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/HANDOFF_118_ASSEMBLY5_29Q.md.nowfill": "工具 装配项填时副本"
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
