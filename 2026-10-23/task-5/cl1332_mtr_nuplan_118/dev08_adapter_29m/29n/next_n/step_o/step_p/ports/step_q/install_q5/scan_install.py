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
    first=32056
    manual={
     "T5/cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md": "前提 第0节 授权与独立归档 C7012",
     "T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv": "前提 第0节 授权与独立归档 C7013",
     "T5/cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt": "前提 第0节 授权与独立归档 C7014",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/combined_29p.sh": "前提 第0节 授权与独立归档 C7106",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log.py": "前提 第0节 授权与独立归档 C7189",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/receive.py": "背景 前号P12同会话收尾及其本机文证 C7107",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/records/first.txt": "背景 前号P12同会话收尾及其本机文证 C7108",
     "T5/cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json": "前提 第0节 授权与独立归档 C7015",
     "T5/cl_mainline_coord_resume_20261226/takeover/P12_HOME_OBSERVE_29O_r2.md": "背景 前号P12同会话收尾及其本机文证 C7190",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_HOME_OBSERVE_29O_r2.txt": "背景 前号P12同会话收尾及其本机文证 C7191",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/HANDOFF_PORT_118.md": "背景 前号P12同会话收尾及其本机文证 C7179",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/CLAIMS_HANDOFF_PORT_118.txt": "背景 前号P12同会话收尾及其本机文证 C7180",
     "T5/cl_mainline_coord_resume_20261226/takeover/PRIMARY_RUNWAY_29Q.md": "背景 前号P12同会话收尾及其本机文证 C7193",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_RUNWAY_29Q.txt": "背景 前号P12同会话收尾及其本机文证 C7194",
     "T5/cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md": "背景 前号P12同会话收尾及其本机文证 C7096",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_BUDGET_29N.txt": "背景 前号P12同会话收尾及其本机文证 C7097",
     "T5/cl_mainline_coord_resume_20261226/takeover/OBSERVE_P12_ND_DT_29Q5.md": "背景 前号P12同会话收尾及其本机文证 C9900",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_OBSERVE_P12_ND_DT_29Q5.txt": "背景 前号P12同会话收尾及其本机文证 C9901",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/records/zero_q5.txt": "背景 前号P12同会话收尾及其本机文证 C9903",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/records/before_q5.txt": "背景 前号P12同会话收尾及其本机文证 C9905",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/records/issued_q5.json": "背景 前号P12同会话收尾及其本机文证 C9906",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/records/receive_q5.txt": "背景 前号P12同会话收尾及其本机文证 C9908",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12866_10.4.42.241/meta.json": "前提 第0节 授权与独立归档 C7700",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12866_10.4.42.241/request.txt": "背景 前号P12同会话收尾及其本机文证 C9910",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12866_10.4.42.241/stdout.txt": "前提 第0节 授权与独立归档 C7701",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12866_10.4.42.241/stderr.txt": "背景 前号P12同会话收尾及其本机文证 C9912",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py": "背景 前号P12同会话收尾及其本机文证 C6443",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/zero_q5.py": "背景 前号P12同会话收尾及其本机文证 C9902",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/before_q5.py": "背景 前号P12同会话收尾及其本机文证 C9904",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/receive_q5.py": "背景 前号P12同会话收尾及其本机文证 C9907",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/scan_q5.py": "背景 前号P12同会话收尾及其本机文证 C9913",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/records/scan_q5.txt": "背景 前号P12同会话收尾及其本机文证 C9914",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/lex_q5.py": "背景 前号P12同会话收尾及其本机文证 C9915",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/records/lex_q5.txt": "背景 前号P12同会话收尾及其本机文证 C9916",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/HANDOFF_P12_29Q5.md": "背景 前号P12同会话收尾及其本机文证 C9960",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/CLAIMS_HANDOFF_P12_29Q5.txt": "背景 前号P12同会话收尾及其本机文证 C9961",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/records/gate_HANDOFF_P12_29Q5.txt": "背景 前号P12同会话收尾及其本机文证 C9962",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/PLAN.txt": "背景 前号P12同会话收尾及其本机文证 C7105",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/test.py": "背景 前号P12同会话收尾及其本机文证 C7111",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/finite_29q.py": "背景 前号P12同会话收尾及其本机文证 C9207",
     "T5/cl_mainline_coord_resume_20261226/takeover/P06_RELEASE_ISOLATED_29Q4.md": "前提 第0节 授权与独立归档 C7668",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_RELEASE_ISOLATED_29Q4.txt": "前提 第0节 授权与独立归档 C7669",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12862_10.4.42.241/stdout.txt": "前提 第0节 授权与独立归档 C7654",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12862_10.4.42.241/stderr.txt": "前提 第0节 授权与独立归档 C7655",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12862_10.4.42.241/meta.json": "前提 第0节 授权与独立归档 C7656",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/PACK_READY_4.md": "前提 第0节 授权与独立归档 C7708",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/CLAIMS_PACK_READY_4.txt": "前提 第0节 授权与独立归档 C7709",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/INSTALL_CL131_29Q4.sh": "前提 第0节 授权与独立归档 C7695",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/CL131_A_8.zip": "前提 第0节 授权与独立归档 C7720",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/RELEASE_4.json": "前提 第0节 授权与独立归档 C7696",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/THREE_4.txt": "前提 第0节 授权与独立归档 C7697",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/readback_4.py": "前提 第0节 授权与独立归档 C7721",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/CONTACT_4.json": "前提 第0节 授权与独立归档 C7719",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/EXPECTED_4.txt": "前提 第0节 授权与独立归档 C7722",
     "T5/cl_mainline_coord_resume_20261226/takeover/P06_8_INSTALL_29Q5_r3.md": "前提 第0节 授权与独立归档 C8100",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_8_INSTALL_29Q5_r3.txt": "前提 第0节 授权与独立归档 C8101",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/records/zero_install.txt": "前提 第0节 授权与独立归档 C8103",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/records/before_install.txt": "前提 第0节 授权与独立归档 C8105",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/records/final_install.txt": "前提 第0节 授权与独立归档 C8111",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/release_sources.txt": "前提 第0节 授权与独立归档 C9809",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/records/issued_install.json": "前提 第1节 实收 C8112",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/records/receive_install.txt": "前提 第1节 实收 C8114",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12867_10.4.42.241/meta.json": "前提 第1节 实收 C8115",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12867_10.4.42.241/request.txt": "前提 第1节 实收 C8116",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12867_10.4.42.241/stdout.txt": "前提 第1节 实收 C8117",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12867_10.4.42.241/stderr.txt": "前提 第1节 实收 C8118",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/PLAN_PACK4.md": "前提 第2节 预验收 C8106",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/CLAIMS_PLAN_PACK4.txt": "前提 第2节 预验收 C8107",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/verify_4.py": "前提 第2节 预验收 C8108",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/records/verify4.txt": "前提 第2节 预验收 C8109",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/zero_install.py": "工具 本机核对 C8102",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/before_install.py": "工具 本机核对 C8104",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/final_install.py": "工具 本机核对 C8110",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/receive_install.py": "工具 本机核对 C8113",
     "C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl": "工具 本会话",
     "T5/cl958_reviewer_tools_v6/r3/gate_all.py": "工具 文证自动核查",
     "T5/cl958_reviewer_tools_v6/r3/commit_gate.py": "工具 文证自动核查",
     "T5/cl836_reviewer_superseded_check/superseded_check.py": "工具 文证自动核查",
     "T5/cl834_reviewer_dispatch_conflict_check/handover_digest.py": "工具 文证自动核查",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/HANDOFF_INSTALL_118_29Q5.md": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/CLAIMS_HANDOFF_INSTALL_118_29Q5.txt": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/HANDOFF_INSTALL_118_29Q5.md.nowfill": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/records/gate_HANDOFF_INSTALL_118_29Q5.txt": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/lex_install.py": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/records/lex_install.txt": "工具 本机交接及截止后手补",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/index.jsonl": "工具 包装器追加",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log": "工具 取号列名",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/HANDOFF_P12_29Q5.md.nowfill": "背景 另件填时副本"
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
    log("SSH MANUAL 1 in-scope P06 29Q5r3 command issued_install.json. Submitted LF INSTALL_CL131_29Q4.sh L1-898, local request.txt CRLF L1-898, meta.json L1-10, stdout.txt L1-11, stderr.txt 0 bytes. Wrapper #12867 2026-12-29T23:14:03 to 23:14:07 +08:00. Only two new directories, eight new regular files in the assigned isolated target. Index append by wrapper only. No index read.")
    for sub in [W]:
        for g in [sub,sub/'records']:
            for name in sorted(g.iterdir()):
                if name.is_file():
                    k='T5/'+name.relative_to(T).as_posix()
                    if k not in manual:manual[k]='工具 自用脚本或交接记录'
    for p,v in sorted(manual.items()): log(v,p,'mention',known.get(p,'manual'))
    log('SCOPE end',end,'session only. One authorized wrapper call. Prior local handoff gate checks its own citations. Reviewer gate engine follows its declared bindings. Post-snapshot final gate, report, adjacent receipt and SHA readback are manual additions.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
