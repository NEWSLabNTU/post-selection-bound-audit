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
    first=35730
    manual={
  "T5/cl_mainline_coord_resume_20261226/takeover/OBSERVE_P12_ND_30H_r2.md": "前提 第0、1和2节 派单、时窗与原工具锁 C5700",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_OBSERVE_P12_ND_30H_r2.txt": "前提 第0、1和2节 派单、时窗与原工具锁 C5701",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/zero_30h.py": "前提 第0、1和2节 派单、时窗与原工具锁 C5702",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/zero_30h.txt": "前提 第0、1和2节 派单、时窗与原工具锁 C5703",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/before_30h.py": "前提 第0、1和2节 派单、时窗与原工具锁 C5704",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/before_30h.txt": "前提 第0、1和2节 派单、时窗与原工具锁 C5705",
  "T5/cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md": "前提 第0、1和2节 派单、时窗与原工具锁 C7012",
  "T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv": "前提 第0、1和2节 派单、时窗与原工具锁 C7013",
  "T5/cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt": "前提 第0、1和2节 派单、时窗与原工具锁 C7014",
  "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/combined_29p.sh": "前提 第0、1和2节 派单、时窗与原工具锁 C7106",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log.py": "前提 第0、1和2节 派单、时窗与原工具锁 C7189",
  "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/receive.py": "前提 第0、1和2节 派单、时窗与原工具锁 C7107",
  "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/records/first.txt": "前提 第0、1和2节 派单、时窗与原工具锁 C7108",
  "T5/cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json": "前提 第0、1和2节 派单、时窗与原工具锁 C7015",
  "T5/cl_mainline_coord_resume_20261226/takeover/P12_HOME_OBSERVE_29O_r2.md": "前提 第0、1和2节 派单、时窗与原工具锁 C7190",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_HOME_OBSERVE_29O_r2.txt": "前提 第0、1和2节 派单、时窗与原工具锁 C7191",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/HANDOFF_PORT_118.md": "前提 第0、1和2节 派单、时窗与原工具锁 C7179",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/CLAIMS_HANDOFF_PORT_118.txt": "前提 第0、1和2节 派单、时窗与原工具锁 C7180",
  "T5/cl_mainline_coord_resume_20261226/takeover/PRIMARY_RUNWAY_29Q.md": "前提 第0、1和2节 派单、时窗与原工具锁 C7193",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_RUNWAY_29Q.txt": "前提 第0、1和2节 派单、时窗与原工具锁 C7194",
  "T5/cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md": "前提 第0、1和2节 派单、时窗与原工具锁 C7096",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_BUDGET_29N.txt": "前提 第0、1和2节 派单、时窗与原工具锁 C7097",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/issued_30h.json": "前提 第1节 唯一原测量与回读 C5706",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/receive_30h.py": "前提 第1节 唯一原测量与回读 C5707",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/receive_30h.txt": "前提 第1节 唯一原测量与回读 C5708",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12890_10.4.42.241/meta.json": "前提 第1节 唯一原测量与回读 C5709",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12890_10.4.42.241/request.txt": "前提 第1节 唯一原测量与回读 C5710",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12890_10.4.42.241/stdout.txt": "前提 第1节 唯一原测量与回读 C5711",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12890_10.4.42.241/stderr.txt": "前提 第1节 唯一原测量与回读 C5712",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py": "前提 第1节 唯一原测量与回读 C6443",
  "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/PLAN.txt": "背景 第2节 旧验收复用，不重测 C7105",
  "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/test.py": "背景 第2节 旧验收复用，不重测 C7111",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30f_r2/before_30f_r2.py": "背景 旧模板，仅会话缓存 C4214",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30f_r2/receive_30f.py": "背景 旧模板，仅会话缓存 C4217",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30f_r2/HANDOFF_P12_30F.md": "背景 旧模板，仅会话缓存 C4225",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30f_r2/scan_30f.py": "背景 旧模板，仅会话缓存 C4223",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30f_r2/records/scan_30f.txt": "背景 旧模板，仅会话缓存 C4224",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/scan_30h.py": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/scan_30h.txt": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P12_30H.md": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P12_30H.txt": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_P12_30H.txt": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl958_reviewer_tools_v6/r3/gate_all.py": "工具 原文证程序按既有设计读取引用和自有依赖",
  "C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl": "工具 本会话原记录",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/index.jsonl": "工具 原包装器自有索引按设计追加，无内容读取",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log": "工具 发前仅列编号",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper_basis_g.py": "背景 并行本机受托工程与此口无关，另交全扫描",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/keeper_basis_g.txt": "背景 并行本机受托工程与此口无关，另交全扫描",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper_scope_g.py": "背景 并行本机受托工程与此口无关，另交全扫描",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/keeper_scope_g.txt": "背景 并行本机受托工程与此口无关，另交全扫描",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper06.py": "背景 并行本机受托工程与此口无关，另交全扫描",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper07.py": "背景 并行本机受托工程与此口无关，另交全扫描"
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
    log('SSH 30H #12890 start 2026-12-30 12:16:16 end 12:16:18 +08, meta 1-10, request 1-252, stdout 1, stderr empty. No other call. Original command in records/issued_30h.json. Wrapper writes own logs.')
    log('Parallel P06 activity belongs to its own local report, not a 30H prerequisite.')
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
