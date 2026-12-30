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
    first=34421
    manual={
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30c/before_30c.py":"背景 只复用本岗原稿结构",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30c/receive_30c.py":"背景 只复用本岗原稿结构",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30c/zero_30c.py":"背景 只复用本岗原稿结构",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30c/scan_30c.py":"工具 已在会话中的前次扫描器",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30c/lex_30c.py":"工具 已在会话中的前次扫描器",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30c/HANDOFF_P12_30C.md":"背景 原格式及原验收",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30c/records/issued_30c.json":"背景 原命令格式",

     "T5/cl_mainline_coord_resume_20261226/takeover/OBSERVE_P12_ND_30E.md": "前提 30E 第0节 交口与原证 C3900",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_OBSERVE_P12_ND_30E.txt": "前提 30E 第0节 交口与原证 C3901",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30e/records/zero_30e.txt": "前提 30E 第0节 交口与原证 C3903",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30e/records/before_30e.txt": "前提 30E 第0节 交口与原证 C3905",
     "T5/cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md": "前提 30E 第0节 交口与原证 C7012",
     "T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv": "前提 30E 第0节 交口与原证 C7013",
     "T5/cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt": "前提 30E 第0节 交口与原证 C7014",
     "T5/cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json": "前提 30E 第0节 交口与原证 C7015",
     "T5/cl_mainline_coord_resume_20261226/takeover/P12_HOME_OBSERVE_29O_r2.md": "前提 30E 第0节 交口与原证 C7190",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_HOME_OBSERVE_29O_r2.txt": "前提 30E 第0节 交口与原证 C7191",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/HANDOFF_PORT_118.md": "前提 30E 第0节 交口与原证 C7179",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/CLAIMS_HANDOFF_PORT_118.txt": "前提 30E 第0节 交口与原证 C7180",
     "T5/cl_mainline_coord_resume_20261226/takeover/PRIMARY_RUNWAY_29Q.md": "前提 30E 第0节 交口与原证 C7193",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_RUNWAY_29Q.txt": "前提 30E 第0节 交口与原证 C7194",
     "T5/cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md": "前提 30E 第1节 预算、原件和实收 C7096",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_BUDGET_29N.txt": "前提 30E 第1节 预算、原件和实收 C7097",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py": "前提 30E 第1节 预算、原件和实收 C6443",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/combined_29p.sh": "前提 30E 第1节 预算、原件和实收 C7106",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/receive.py": "前提 30E 第1节 预算、原件和实收 C7107",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log.py": "前提 30E 第1节 预算、原件和实收 C7189",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/finite_29q.py": "前提 30E 第1节 预算、原件和实收 C9207",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30e/records/issued_30e.json": "前提 30E 第1节 预算、原件和实收 C3906",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30e/records/receive_30e.txt": "前提 30E 第1节 预算、原件和实收 C3908",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12879_10.4.42.241/meta.json": "前提 30E 第1节 预算、原件和实收 C3909",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12879_10.4.42.241/request.txt": "前提 30E 第1节 预算、原件和实收 C3910",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12879_10.4.42.241/stdout.txt": "前提 30E 第1节 预算、原件和实收 C3911",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12879_10.4.42.241/stderr.txt": "前提 30E 第1节 预算、原件和实收 C3912",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/PLAN.txt": "前提 30E 第2节 复用原计划和手例 C7105",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/test.py": "前提 30E 第2节 复用原计划和手例 C7111",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/records/first.txt": "前提 30E 第2节 复用原计划和手例 C7108",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/ready_p12.py": "前提 30E 第2节 复用原计划和手例 C4812",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/ready_p12.txt": "前提 30E 第2节 复用原计划和手例 C4813",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30e/zero_30e.py": "工具 30E 本机程序 C3902",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30e/before_30e.py": "工具 30E 本机程序 C3904",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30e/receive_30e.py": "工具 30E 本机程序 C3907",
     "C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl": "工具 本会话",
     "T5/cl958_reviewer_tools_v6/r3/gate_all.py": "工具 原文证程序和本会话扫描源码",
     "T5/cl958_reviewer_tools_v6/r3/commit_gate.py": "工具 原文证程序和本会话扫描源码",
     "T5/cl836_reviewer_superseded_check/superseded_check.py": "工具 原文证程序和本会话扫描源码",
     "T5/cl834_reviewer_dispatch_conflict_check/handover_digest.py": "工具 原文证程序和本会话扫描源码",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/scan_link6.py": "工具 原文证程序和本会话扫描源码",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/lex_link6.py": "工具 原文证程序和本会话扫描源码",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30e/HANDOFF_P12_30E.md": "工具 交接及截点后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30e/CLAIMS_HANDOFF_P12_30E.txt": "工具 交接及截点后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30e/HANDOFF_P12_30E.md.nowfill": "工具 交接及截点后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30e/records/gate_HANDOFF_P12_30E.txt": "工具 交接及截点后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30e/lex_30e.py": "工具 交接及截点后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30e/records/lex_30e.txt": "工具 交接及截点后手补",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/index.jsonl": "背景 只由包装器按设计追加，未读"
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
    log('SSH MANUAL 1 only under 30E. 10.4.42.241 #12879 2026-12-30 +08 11:14:02-11:14:03. One absolute path, same original request. meta.json 1-10, request.txt 1-252, stdout.txt 1, stderr.txt empty.')
    for sub in [W]:
        for g in [sub,sub/'records']:
            for name in sorted(g.iterdir()):
                if name.is_file():
                    k='T5/'+name.relative_to(T).as_posix()
                    if k not in manual:manual[k]='工具 自用脚本或交接记录'
    for p,v in sorted(manual.items()): log(v,p,'mention',known.get(p,'manual'))
    log('SCOPE end',end,'session only. Sole site action as listed above. Prior local handoff gate checks its own citations. Reviewer gate engine follows its declared bindings. Post-snapshot final gate, report, adjacent receipt and SHA readback are manual additions.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
