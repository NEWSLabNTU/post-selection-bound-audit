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
    first=34496
    manual={
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30e/scan_30e.py": "背景 前单扫描收尾及文证，独立交付 C3913",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30e/records/scan_30e.txt": "背景 前单扫描收尾及文证，独立交付 C3914",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30e/lex_30e.py": "背景 前单扫描收尾及文证，独立交付 C3915",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30e/records/lex_30e.txt": "背景 前单扫描收尾及文证，独立交付 C3916",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30e/HANDOFF_P12_30E.md": "背景 前单扫描收尾及文证，独立交付 C3917",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30e/CLAIMS_HANDOFF_P12_30E.txt": "背景 前单扫描收尾及文证，独立交付 C3918",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30e/records/gate_HANDOFF_P12_30E.txt": "背景 前单扫描收尾及文证，独立交付 C3919",
  "T5/cl_mainline_coord_resume_20261226/takeover/DIRECT_30E.md": "前提 第0节 职责、原件、已核范围和停点 C4000",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_DIRECT_30E.txt": "前提 第0节 职责、原件、已核范围和停点 C4001",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/records/zero_py30e.txt": "前提 第0节 职责、原件、已核范围和停点 C4003",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/records/basis_py30e.txt": "前提 第0节 职责、原件、已核范围和停点 C4005",
  "T5/cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md": "前提 第0节 职责、原件、已核范围和停点 C7012",
  "T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv": "前提 第0节 职责、原件、已核范围和停点 C7013",
  "T5/cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt": "前提 第0节 职责、原件、已核范围和停点 C7014",
  "T5/cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json": "前提 第0节 职责、原件、已核范围和停点 C7015",
  "T5/cl_mainline_coord_resume_20261226/takeover/P06_CLOSURE_29Q7.md": "前提 第0节 职责、原件、已核范围和停点 C8310",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CLOSURE_29Q7.txt": "前提 第0节 职责、原件、已核范围和停点 C8311",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/HANDOFF_ID7.md": "前提 第0节 职责、原件、已核范围和停点 C8300",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/CLAIMS_HANDOFF_ID7.txt": "前提 第0节 职责、原件、已核范围和停点 C8301",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/HANDOFF_PREOPEN_30B.md": "前提 第0节 职责、原件、已核范围和停点 C8308",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/CLAIMS_HANDOFF_PREOPEN_30B.txt": "前提 第0节 职责、原件、已核范围和停点 C8309",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/zero_py30e.py": "工具 程序身份和原文见本次附表 C4002",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/basis_py30e.py": "工具 程序身份和原文见本次附表 C4004",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/tools_py30e.py": "工具 程序身份和原文见本次附表 C4006",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/decoder_py30e.py": "工具 程序身份和原文见本次附表 C4008",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/get_cf30e.py": "工具 程序身份和原文见本次附表 C4010",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/unz_cf.cjs": "工具 程序身份和原文见本次附表 C4022",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/cf_build.py": "工具 程序身份和原文见本次附表 C4023",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/records/decoder_py30e.txt": "前提 第3节 增量验收 C4009",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/PLAN_CF_FETCH.md": "前提 第3节 增量验收 C4011",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/CLAIMS_PLAN_CF_FETCH.txt": "前提 第3节 增量验收 C4012",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/records/get_fixture.txt": "前提 第3节 增量验收 C4014",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/records/terminal_get_fixture.txt": "前提 第3节 增量验收 C4015",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/PLAN_CF_BUILD.md": "前提 第3节 增量验收 C4024",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/CLAIMS_PLAN_CF_BUILD.txt": "前提 第3节 增量验收 C4025",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/records/gate_PLAN_CF_FETCH.txt": "工具 计划和回执门原输出 C4013",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/records/gate_PLAN_CF_BUILD.txt": "工具 计划和回执门原输出 C4026",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/records/tools_py30e.txt": "前提 第1节 发行物、锚点、首拒和可用接口 C4007",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/records/get_meta.txt": "前提 第1节 发行物、锚点、首拒和可用接口 C4016",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/records/terminal_get_meta.txt": "前提 第1节 发行物、锚点、首拒和可用接口 C4017",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/records/conda_forge_3_10_22.json": "前提 第1节 发行物、锚点、首拒和可用接口 C4018",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/records/get_archive.txt": "前提 第1节 发行物、锚点、首拒和可用接口 C4019",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/records/terminal_get_archive.txt": "前提 第1节 发行物、锚点、首拒和可用接口 C4020",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/records/python-3.10.22-h267e890_0_cpython.conda": "前提 第1节 发行物、锚点、首拒和可用接口 C4021",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/records/cf_build.txt": "前提 第1节 发行物、锚点、首拒和可用接口 C4027",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/records/terminal_cf_build.txt": "前提 第1节 发行物、锚点、首拒和可用接口 C4028",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/records/cf_index.json": "前提 第1节 发行物、锚点、首拒和可用接口 C4031",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/records/cf_paths.json": "前提 第1节 发行物、锚点、首拒和可用接口 C4032",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/receive_id7.py": "前提 第1节 发行物、锚点、首拒和可用接口 C4810",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/build_contact7.py": "前提 第1节 发行物、锚点、首拒和可用接口 C4811",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/release_q4.py": "前提 第1节 发行物、锚点、首拒和可用接口 C9813",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/CURRENT_O_NUMPY.in.json": "前提 第1节 发行物、锚点、首拒和可用接口 C8928",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/review5/code/deps241.py": "前提 第1节 发行物、锚点、首拒和可用接口 C610",
  "T5/cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh": "前提 第1节 发行物、锚点、首拒和可用接口 C4416",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12875_10.4.42.241/stdout.txt": "前提 第1节 发行物、锚点、首拒和可用接口 C8223",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12875_10.4.42.241/meta.json": "前提 第1节 发行物、锚点、首拒和可用接口 C8224",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/HANDOFF_P06_LINK_29Q6.md": "前提 第1节 发行物、锚点、首拒和可用接口 C7930",
  "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/HANDOFF_N10_LINKS_29Q.md": "前提 第2节 N10 仅复用原稿 C9660",
  "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/CLAIMS_HANDOFF_N10_LINKS_29Q.txt": "前提 第2节 N10 仅复用原稿 C9661",
  "T5/cl958_reviewer_tools_v6/r3/gate_all.py": "工具 本机文证门及自身依赖",
  "C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl": "工具 仅本会话原事件源",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/scan_cf30.py": "工具 交接和扫描自指，截点后手工补列",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/records/scan_cf30.txt": "工具 交接和扫描自指，截点后手工补列",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/STOP_PYTHON_30E.md": "工具 交接和扫描自指，截点后手工补列",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/CLAIMS_STOP_PYTHON_30E.txt": "工具 交接和扫描自指，截点后手工补列",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/records/gate_STOP_PYTHON_30E.txt": "工具 交接和扫描自指，截点后手工补列"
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
    log('NETWORK manual: public publisher lookup via web tool; repository GETs in get_meta and get_archive. No new station request for DIRECT_30E.')
    log('SSH background: local stored #12875 stdout.txt line 1 and meta.json, original 10:50:28-10:50:30 +08:00, see HANDOFF_ID7.md. Earlier #12879 belongs to HANDOFF_P12_30E, separate scan.')
    log('TOOL supplement: local Python, local node.exe and built-in zlib. Static public inputs only. No package code invoked.')
    for sub in [W]:
        for g in [sub,sub/'records']:
            for name in sorted(g.iterdir()):
                if name.is_file():
                    k='T5/'+name.relative_to(T).as_posix()
                    if k not in manual:manual[k]='工具 自用脚本或交接记录'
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
