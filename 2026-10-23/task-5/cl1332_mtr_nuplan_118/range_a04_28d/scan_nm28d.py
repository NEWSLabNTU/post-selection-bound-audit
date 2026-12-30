"""V4 Codex - only tool invocations of this dispatch in the current conversation."""
from pathlib import Path
import hashlib, sys, json, re, mmap
W=Path(__file__).resolve().parent
session=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
start=b'DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D'
manual={
 "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt": "前提 §0、§4",
 "cl_mainline_coord_resume_20261226/takeover/DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md": "前提 §0、§4",
 "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt": "前提 §0、§4",
 "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv": "前提 §0、§4",
 "cl_mainline_coord_resume_20261226/takeover/records/owner_aux_matrix28.json": "背景",
 "cl_mainline_coord_resume_20261226/takeover/ORDER_AUX_NUPLAN_DEV_INDEX_20261228.md": "前提 §0、§4",
 "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_AUX_NUPLAN_DEV_INDEX_20261228.txt": "前提 §0、§4",
 "cl_mainline_range_table_20261224/NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md": "前提 §0、§4",
 "cl_mainline_range_table_20261224/CLAIMS_NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.txt": "前提 §0、§4",
 "cl_mainline_coord_resume_20261226/takeover/records/owner_A04_diagnostic_28d.json": "前提 §0、§4",
 "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md": "前提 §0、§4",
 "C:/Users/12254/.codex/skills/research-core/SKILL.md": "工具 07",
 "C:/Users/12254/.codex/skills/research-analysis/SKILL.md": "工具 07",
 "cl635_skills_release_active/ENVIRONMENT.md": "工具 v6",
 "cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/tools/build_dev_inputs.py": "前提 §1、§2、§3",
 "cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/tools/check_all.py": "前提 §1",
 "cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/tools/make_package.py": "前提 §1",
 "cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/tools/extract_files.py": "背景 仅方法名与摘要索引",
 "cl829_mtr_formal_training_entry/exec/mtr_policy31_20261212/tools/build_policy31_mtr.py": "背景 方法对照，无实读依据",
 "cl829_mtr_formal_training_entry/exec/mtr_policy31_20261212/new/mtr_checks.py": "背景 仅方法名与摘要索引",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/tools/formal_model_118.py": "背景 仅方法名与摘要索引",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/tools/make_118_inputs.py": "背景 方法对照，无实读依据",
 "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/tools/ledger_4090_r2.py": "前提 §1",
 "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/tools/make_configs.py": "背景 方法对照，无实读依据",
 "cl1332_mtr_nuplan_118/exec/score_gates/prep_local.py": "背景 仅方法名与摘要索引",
 "cl1332_mtr_nuplan_118/exec/score_gates/gate_evidence_mtr.py": "前提 §1、§3",
 "cl1332_mtr_nuplan_118/exec/score_gates/writeback_mtr_r2.py": "背景 仅方法名与摘要索引",
 "cl1332_mtr_nuplan_118/exec/score_gates/order_cases.py": "背景 仅方法名与摘要索引",
 "cl1332_mtr_nuplan_118/exec/score_gates/t124_mtr.py": "背景 方法对照，无实读依据",
 "cl1332_mtr_nuplan_118/exec/score_gates/make_t3_list.py": "背景 方法对照，无实读依据",
 "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py": "背景 方法对照，无实读依据",
 "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/extract_schema.py": "背景 仅方法名与摘要索引",
 "cl1332_mtr_nuplan_118/run_dev08_118_pc01/entry_i01.py": "背景 方法对照，无实读依据",
 "cl1332_mtr_nuplan_118/run_dev08_118_pc01/entry_follow.py": "背景 仅方法名与摘要索引",
 "cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/package_r1/label_free_entry/work/entry.py": "前提 §2、§3",
 "cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/package_r1/label_free_entry/work/editor.py": "前提 §3",
 "cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/package_r1/label_free_entry/real_window/mtr_source_readback/run_raw_window.py": "前提 §1、§3",
 "cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212/bundle_s06_r2/candidate_01/wfledger/ledger.py": "背景 方法对照，无实读依据",
 "cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212/bundle_s06_r2/candidate_01/wfledger/history.py": "前提 §1",
 "cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212/bundle_s06_r2/candidate_01/index_mtr_ledger.py": "前提 §1、§3",
 "cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212/bundle_s06_r2/candidate_01/wfledger/radii.py": "背景 方法对照，无实读依据",
 "cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/package_r1/label_free_entry/real_window/mtr_source_readback/bound_source/unitraj/datasets/base_dataset.py": "前提 §2、§3",
 "cl829_mtr_formal_training_entry/exec/mtr_apply_20261212/r3/code/actions.py": "背景 方法对照，无实读依据",
 "cl829_mtr_formal_training_entry/exec/mtr_apply_20261212/r3/code/mtr_windows.py": "背景 方法对照，无实读依据",
 "cl829_mtr_formal_training_entry/exec/mtr_policy31_20261212/r1/runtime/policy31/features_v1.py": "前提 §1、§2、§3",
 "cl829_mtr_formal_training_entry/exec/mtr_apply_20261212/r3/code/cl162/features_v1.py": "背景 方法对照，无实读依据",
 "cl1332_mtr_nuplan_118/range_a04_28d/PLAN_NM28D.txt": "工具 计划或本机核对",
 "cl1332_mtr_nuplan_118/range_a04_28d/step0_nm28d.py": "工具 计划或本机核对",
 "cl1332_mtr_nuplan_118/range_a04_28d/source_names28d.py": "工具 计划或本机核对",
 "cl1332_mtr_nuplan_118/range_a04_28d/source_contract28d.py": "工具 计划或本机核对",
 "cl1332_mtr_nuplan_118/range_a04_28d/records/step0_nm28d.txt": "前提 §0、§4",
 "cl1332_mtr_nuplan_118/range_a04_28d/records/source_names28d.txt": "前提 §0、§4",
 "cl1332_mtr_nuplan_118/range_a04_28d/records/source_contract28d.txt": "前提 §0、§4",
 "cl1332_mtr_nuplan_118/range_a04_28d/scan_nm28d.py": "工具 计划或本机核对",
 "cl1332_mtr_nuplan_118/range_a04_28d/records/scan_nm28d.txt": "前提 §0、§4",
 "cl958_reviewer_tools_v6/r3/commit_gate.py": "工具 v6 文证门程序摘要",
 "cl958_reviewer_tools_v6/r3/review_rules.py": "工具 v6 文证门程序摘要",
 "cl958_reviewer_tools_v6/r3/gate_all.py": "工具 v6 文证门程序摘要"
}
def sha(b): return hashlib.sha256(b).hexdigest()
rx=re.compile(r'''(?i)(?:^|[\s"';&|])((?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|Remove-ItemProperty|rm|rmdir|mv|del|kill|sudo|wsl(?:\.exe)?|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b)|\.(unlink|rmdir|remove|rename|replace_file|kill|send_signal|rmtree)\s*\(|\*\*\* (Delete|Update) File:''')
with (W/'records/scan_nm28d.txt').open('x',encoding='utf-8') as out:
    def log(*a):print(*a,file=out,flush=True)
    def self_pin():
        h=sha(Path(__file__).read_bytes())
        log('self observed',h,'expected',sys.argv[1])
        if h!=sys.argv[1]: raise SystemExit('script changed')
    self_pin()
    log('Scope: active Codex thread only. From first 28D instruction to scanner entry; input commands, not pasted tool outputs. No prior dispatch parsed.')
    seen=hits=0
    with session.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
        off=m.find(start)
        log('current thread start offset', off, 'snapshot bytes',len(m))
        if off>=0:
            m.seek(m.rfind(b'\n',0,off)+1)
            while m.tell()<len(m):
                at=m.tell()
                line=m.readline()
                if not line.endswith(b'\n') or b'response_item' not in line[:200]:continue
                a=json.loads(line)
                u=a.get('payload',{})
                if u.get('type') not in ('function_call','custom_tool_call'):continue
                code=str(u.get('input',u.get('arguments','')))
                match=[x.group().strip() for x in rx.finditer(code)]
                seen+=1
                hits+=len(match)
                log('command',at,a.get('timestamp',''),u.get('name'),sha(code.encode()),'tokens',match,'literalRefs',','.join(Path(p).name for p in manual if p in code))
    log('calls observed',seen,'lexical flags observed',hits,'expected no destructive operations or server commands; inspect flags manually. Code creation may include search literals.')
    log('Tool paths use local JS state. Manual supplement from the same tool transcript and generated file lists, including methods inspected by scripts:')
    for p,kind in manual.items(): log(kind,p)
    log('工具 Active Codex thread record limited to 28D; helper directory names were nonrecursive public method listings only. No SSH evidence or time readings. No physical item was sought as missing.')
    log('Not covered after this snapshot: local readback of these own files, text preparation, document checker and digest readback. Amend by hand for any further action.')
    self_pin()
print('Current dispatch command count',seen,'lexical hits',hits)
