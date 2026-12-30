from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[10]
O=W.parents[5]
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
    first=34144
    manual={
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/raw_c3352.py": "工具 本岗审计和文证 C3800",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/records/raw_c3352.txt": "工具 本岗审计和文证 C3801",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/amend_c3352.py": "工具 本岗审计和文证 C3802",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/records/amend_c3352.txt": "工具 本岗审计和文证 C3803",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/HANDOFF_ENV149_r2.md": "前提 1 本号及接点 C3804",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/CLAIMS_HANDOFF_ENV149_r2.txt": "前提 1 本号及接点 C3805",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/records/gate_HANDOFF_ENV149_r2.txt": "工具 本岗审计和文证 C3806",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30c/scan_30c.py": "背景 交叉文证 C3613",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30c/records/scan_30c.txt": "背景 交叉文证 C3614",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30c/lex_30c.py": "背景 交叉文证 C3615",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30c/records/lex_30c.txt": "背景 交叉文证 C3616",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30c/HANDOFF_P12_30C.md": "背景 交叉文证 C3617",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30c/CLAIMS_HANDOFF_P12_30C.txt": "背景 交叉文证 C3618",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30c/records/gate_HANDOFF_P12_30C.txt": "背景 交叉文证 C3619",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/records/gate_PLAN_ENV149.txt": "背景 交叉文证 C3210",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/PLAN_ENV149.md": "背景 交叉文证 C3208",
  "T5/cl_mainline_coord_resume_20261226/takeover/P06_CL149_INSTALL_30A.md": "背景 交叉文证 C3200",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CL149_INSTALL_30A.txt": "背景 交叉文证 C3201",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/receive_id7.py": "前提 1 本号及接点 C4810",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/build_contact7.py": "前提 1 本号及接点 C4811",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/scan_id7.py": "工具 本岗审计和文证 C3440",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/scan_id7.txt": "工具 本岗审计和文证 C3441",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/lex_id7.py": "工具 本岗审计和文证 C3442",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/lex_id7.txt": "工具 本岗审计和文证 C3443",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/HANDOFF_ENV149.md": "背景 单件安装文证订正",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/CLAIMS_HANDOFF_ENV149.txt": "背景 单件安装文证订正",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/records/gate_HANDOFF_ENV149.txt": "背景 单件安装文证订正",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/records/reason_c3352.txt": "背景 单件安装文证订正",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/records/c3352.diff": "背景 单件安装文证订正",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/end_id30.py": "工具 收尾及截点后手补",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/end_id30.txt": "工具 收尾及截点后手补",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/gate_HANDOFF_ID7.txt": "工具 收尾及截点后手补",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/HANDOFF_ID7.md": "工具 收尾及截点后手补",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/CLAIMS_HANDOFF_ID7.txt": "工具 收尾及截点后手补",
  "C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl": "工具 本会话",
  "T5/cl958_reviewer_tools_v6/r3/gate_all.py": "工具 文证门"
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
    for p,v in sorted(manual.items()):log(v,p,'mention',known.get(p,'manual'))
    log('SCOPE local supplement. Cutoff',end,'full lines. References from earlier handoffs and gate-managed dependencies are covered by the preceding scans and document bindings.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
