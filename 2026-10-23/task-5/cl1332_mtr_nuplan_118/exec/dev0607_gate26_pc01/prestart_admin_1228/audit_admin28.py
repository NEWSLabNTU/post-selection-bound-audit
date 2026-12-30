"""Bound to this Codex session only. No references in the session are followed."""
from pathlib import Path
import json,hashlib,re
W=Path(__file__).resolve().parent
session=Path(r'C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
refs={
 "C13": "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
 "C1800": "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
 "C2310": "cl_mainline_coord_resume_20261226/takeover/RECEIPT_CARD27_BYTE27_20261227.md",
 "C2591": "cl_mainline_coord_resume_20261226/takeover/RESOURCE_RULE_PARALLEL_20261228.md",
 "C2592": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt",
 "C27": "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
 "C2703": "cl_mainline_coord_resume_20261226/takeover/RECEIVED_MTR_SCG_12749_20261227.md",
 "C3000": "cl_mainline_coord_resume_20261226/takeover/records/authorize_evidence_28.json",
 "C3034": "cl_mainline_coord_resume_20261226/takeover/RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.md",
 "C3035": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.txt",
 "C3036": "cl_mainline_coord_resume_20261226/takeover/REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md",
 "C3037": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.txt",
 "C3050": "cl_mainline_mtr_nuplan_dev_20261226/GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md",
 "C3051": "cl_mainline_mtr_nuplan_dev_20261226/CLAIMS_GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.txt",
 "C3052": "cl_mainline_coord_resume_20261226/takeover/RECEIPT_NUPLAN_DEV_START_PC_20261226.md",
 "C3053": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_NUPLAN_DEV_START_PC_20261226.txt",
 "C3126": "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
 "C3127": "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py",
 "C3129": "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/PACK.sha256",
 "C3146": "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md",
 "C3147": "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/CLAIMS_HANDOFF_DEV0607_PC26.txt",
 "C3201": "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
 "C3202": "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/compose.py",
 "C3205": "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/outer.in",
 "C3206": "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
 "C3207": "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/02_s06_score.in",
 "C3208": "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/03_s07_f3.in",
 "C3209": "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/04_s07_score.in",
 "C3220": "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/HANDOFF_START_RECORD_PC26.md",
 "C3221": "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/CLAIMS_HANDOFF_START_RECORD_PC26.txt",
 "C3066": "cl_mainline_coord_resume_20261226/takeover/PREP_DEV0607_LAST_MILE_PC_20261228.md",
 "C3067": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PREP_DEV0607_LAST_MILE_PC_20261228.txt",
 "C3320": "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/step0_admin.py",
 "C3321": "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/records/step0_admin.txt",
 "C3322": "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json",
 "C3323": "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json",
 "C3324": "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
 "C3325": "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/single_admin.py",
 "C3326": "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PLAN_ADMIN_LINK.txt",
 "C3327": "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/records/single_admin.txt",
 "C3328": "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/DELTA_ADMIN_28.txt",
 "C3329": "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/audit_admin28.py",
 "C3330": "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/records/audit_admin28.txt"
}
rx=r'(?i)(?:^|[;&| "\x27])(?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|wsl(?:\.exe)?|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b'
with (W/'records/audit_admin28.txt').open('x',encoding='utf-8') as out:
    def emit(*a):print(*a,file=out)
    emit('Source',session,'complete Codex tool-call records for this prestart handoff, not whole history. Lexical only. No transitive reads.')
    active=False
    n=0
    with session.open('rb') as f:
        for i,raw in enumerate(f,1):
            if b'"response_item"' not in raw[:180] or not raw.endswith(b'\n'):continue
            item=json.loads(raw)
            a=item['payload']
            if a.get('type') not in ('function_call','custom_tool_call'):continue
            s=str(a.get('input',a.get('arguments','')))
            if not active:active='PREP_DEV0607_LAST_MILE_PC_20261228.md' in s and 'dfile' in s
            if not active:continue
            if 'PREP_APPROVED_08_DIAGNOSTIC_20261228.md' in s and 'efile' in s:break
            n+=1
            emit(i,item.get('timestamp'),a.get('name'),hashlib.sha256(s.encode()).hexdigest(),repr(s[:96]),'matched',re.findall(rx,s))
    emit('Calls',n,'from dispatch through independent 08 transition or end of complete session lines. The 08 channel is accounted for separately.')
    emit('人工补足首轮调用、工具缓存、交接及截止后事项。仅本单，无 241 命令或新增 SSH 行。本岗独立的 08 环境口不在本单内。')
    emit('工具 本机 Get-Content -LiteralPath 和 Get-FileHash、核存在性、建立本批目录和 records、apply_patch 新件、V8 缓存节引。')
    emit('工具 C:/Users/12254/.codex/skills/research-core/SKILL.md 与 C:/Users/12254/.codex/skills/research-analysis/SKILL.md 沿已读规则。')
    for n in ('step0_admin.py','single_admin.py','audit_admin28.py'):emit('工具 python -IB -X utf8',W/n)
    emit('工具 截止后仅本机 HANDOFF_ADMIN28.md 文证、cl958_reviewer_tools_v6/r3/gate_all.py、相邻 CLAIMS_HANDOFF_ADMIN28.txt、核摘要和回读。')
    groups={'前提 §0':[13,27,1800,2591,2592,3000,3034,3035,3036,3037,3050,3051,3052,3053,3066,3067,3321],
            '前提 §1':[3034,3036,3052,3126,3127,3129,3146,3147,3201,3202,3205,3206,3207,3208,3209,3220,3221,3322,3323,3324,3328],
            '前提 §2':[2310,2703,3034,3036,3050,3052,3127,3146,3201,3220,3322,3323,3324,3328],
            '前提 §3':[1800,3066,3324,3325,3326,3327,3328,3330],'工具':[3320,3325,3329]}
    for k,p in refs.items():emit(k,','.join(s for s,ids in groups.items() if int(k[1:]) in ids) or '背景',p)
    emit('上表覆盖摘要核对及仅据已有清单沿用的前提，不表示执行所列程序。未具证者为本轮未提供，未声称站点或日志文件不存在，无须列目录。')
