# -*- coding: utf-8 -*-
"""Write the Codex cross-family review request for the review-11 fix (executor v12, BINDINGS_V11; attempt 12).

Creates CODEX_BINDING_REVIEW_ATTEMPT12/ with REQUEST.md and REQUEST_RECORD.json (absolute path -> SHA-256 of every
reviewed file, the manifest format executor v12 checks). Codex writes only RESPONSE_TEXT.md there (and test-evidence/ when
rerunning tests). Executor v12 accepts the review only if its first non-empty line, with surrounding * and spaces removed,
equals VERDICT: PASS, no other line states a verdict, and this manifest lists the executor, the action's request
document, the action's plan file, APPROVAL_TEXTS.json, the v21 files and the coexistence and quiet-confirmation files
with their current SHA-256.
"""
from __future__ import annotations

import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import send_binding_review_v4 as api  # noqa: E402  (same Phase 2.5 text and scope limits)

OUT = HERE / "CODEX_BINDING_REVIEW_ATTEMPT12"
PLAN = [HERE / "BINDINGS_V11/BINDING_REVIEW11_FIXES.md", HERE / "USER_QUIET_CONFIRMATION_VERBATIM_20261108_V1.md",
        HERE / "QUIET_CONFIRMATION_20261108_V1.json",
        HERE / "CODEX_BINDING_REVIEW_ATTEMPT11/RESPONSE_TEXT.md", HERE / "CODEX_BINDING_REVIEW_ATTEMPT11/CLAUDE_VERIFICATION.md",
        HERE / "BINDINGS_V10/V21_COEXISTENCE_DESIGN.md", HERE / "USER_CL107_COEXISTENCE_DECISION_VERBATIM_20261108_V1.md",
        HERE / "CODEX_BINDING_REVIEW_ATTEMPT10/RESPONSE_TEXT.md",
        HERE / "BINDINGS_V9/BINDING_REVIEW9_FIXES.md", HERE / "BINDINGS_V7/READBACK_DESIGN_V1.md",
        HERE / "SERVER_PROBES/clock_20261108T1730/stdout.txt", HERE / "SERVER_PROBES/clock_20261108T1730/INSPECTION.json",
        HERE.parent / "CLOCK_GENERIC_V1/scaleout_clock_remeasure_rb1108a/CLOCK_ACCEPTANCE_REPORT_V1.md",
        HERE.parent / "CLOCK_GENERIC_V1/scaleout_clock_remeasure_rb1108a/CLOCK_EXECUTION_METHOD_V1.json",
        HERE / "EXECUTION_V7/EXECUTION_SUMMARY_20261108.md", HERE / "BINDINGS_V6/BINDING_REVIEW6_FIXES.md",
        HERE / "DELEGATED_DEPLOY_DECISIONS_20261108_V1.md",
        HERE.parent / "POST_20261103_D0B08_LOCAL_PREP_V1/D0B08_VPN_CHECK_METHOD_USER_VERBATIM_V2.md",
        HERE / "BINDINGS_V11/RAW_READBACK_REQUEST.md", HERE / "BINDINGS_V11/UPLOAD_REQUEST.md",
        HERE / "BINDINGS_V11/RAW_LAUNCH_REQUEST.md",
        HERE / "USER_FIX4_DECISION_VERBATIM_20261108_V1.md"]
METHOD = [HERE / "CODEX_FIX4_VERIFICATION_V1.md", HERE / "CODEX_FIX4_REVIEW_RESPONSE_V1.md"]
IMPLEMENTATION = [
    HERE / "a4_action_coexist_v21.py", HERE / "a4_action_gate_v21.py", HERE / "a4_action_runner_v21.py",
    HERE / "execute_delegated_action_v12.py", HERE / "execute_delegated_action_v11.py", HERE / "vpn_record_v2.py",
    HERE / "test_execute_delegated_action_v12.py", HERE / "probe_fixture_v11.py", HERE / "test_launch_plan_v1.py",
    HERE / "BINDINGS_V11/EXECUTOR_V12_TEST_RESULT.json.txt", HERE / "dry_walk_executor_v12.py",
    HERE / "BINDINGS_V11/DRY_WALK_EXECUTOR_V12_RESULT.json.txt",
    HERE / "build_bindings_v11.py", HERE / "BINDINGS_V11/APPROVAL_TEXTS.json", HERE / "BINDINGS_V11/QUIET_CONFIRMATION.json",
    HERE / "BINDINGS_V11/COEXISTENCE_DECISION_V1.json", HERE / "BINDINGS_V11/OTHER_MAINLINE_REPLY_V1.md",
    HERE / "BINDINGS_V11/COEXISTENCE_PROCESSES.json", HERE / "BINDINGS_V11/RAW_READBACK_FINAL.json",
    HERE / "BINDINGS_V11/UPLOAD_FINAL.json", HERE / "BINDINGS_V11/RAW_LAUNCH_FINAL.json",
    HERE / "BINDINGS_V10/APPROVAL_TEXTS.json", HERE / "test_execute_delegated_action_v11.py",
    HERE.parents[3] / "tools/generic_coexistence_evidence_v1.py",
    HERE / "DEPLOY_DRAFTS_V5/RAW_READBACK_DRAFT.json",
    HERE / "a4_detached_supervisor_v13.py",
    HERE.parent / "CLOCK_GENERIC_V1/scaleout_clock_remeasure_raw1107b/CLOCK_MEASURE_ATTEMPT1/SUMMARY.json",
    HERE / "build_bindings_v3.py", HERE / "BINDINGS_V3/FIELD_DIFF.json",
    HERE / "BINDINGS_V3/raw_task_policy.json", HERE / "BINDINGS_V3/raw_task_spec.json",
    HERE / "DEPLOY_DRAFTS_V5/raw/training_request.json",
    HERE / "readonly_server_probe_v2.py", HERE / "SERVER_PROBES/pre_upload_20261108T0220/stdout.txt",
    HERE / "a4_action_gate_v20.py", HERE / "a4_action_runner_v20.py", HERE / "a4_action_common_v20.py",
    HERE.parents[3] / "tools/update_execution_policy_gate_v8.py",
]
PY = r"C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def listing(paths, manifest):
    rows = []
    for path in paths:
        path = path.resolve()
        manifest[str(path)] = sha(path)
        rows.append("- `%s` (`%s`)" % (path.relative_to(HERE.parents[3]), manifest[str(path)]))
    return "\n".join(rows)


def main():
    OUT.mkdir()
    manifest = {}
    plan, method, implementation = (listing(PLAN, manifest), listing(METHOD, manifest),
                                    listing(IMPLEMENTATION, manifest))
    checklist = api.PHASE_25.split("Context added by the requester")[0].format(
        plan="(files listed under 'Experiment Plan' above; read them from the repository)",
        method="(files listed under 'Method Description' above)",
        implementation="(files listed under 'Implementation' above)")
    request = f"""# 交给 Codex：静默窗口字段修复复审（第十二次，跨家族，只读）

- **合同：** `SF-OBS-BOUNDARY-20261026-v1`；预注册 `0fa06289…` 未改动；v20 链（Codex fix4 PASS）未改动。
- **对象：** 执行驱动 `execute_delegated_action_v12.py`（= 你第十一次复审的 v11 加上 B1 的修复；可直接与 `execute_delegated_action_v11.py` 比较），绑定 `BINDINGS_V11/`（计划、共存决定、回复与 CL107 允许名单与 V10 逐字节相同；新增用户静默确认 `QUIET_CONFIRMATION.json`；文本写明 v12 并新增静默窗口句）。v21 包装与 v20 链文件均未改动。
- **上一轮：** Codex 第十一次复审（`CODEX_BINDING_REVIEW_ATTEMPT11/RESPONSE_TEXT.md` `b8c78cc5…`）BLOCK，1 项：执行驱动自动填入“另一主线未来至少 N 分钟无新增 preflight 或 launch”的用户确认字段。Claude 核实属实（同目录 `CLAUDE_VERIFICATION.md`）。修复说明：`BINDINGS_V11/BINDING_REVIEW11_FIXES.md`，每条测试声明都写明了结果文件里的用例键名。
- **用户确认（原话，2026-11-08 约 18:15 本地，见 `USER_QUIET_CONFIRMATION_VERBATIM_20261108_V1.md`）：** Claude 问"请你确认一句：另一主线（CL107 继续运行不算）在接下来多长时间内不会启动新的 preflight 或 launch？……"，用户答 "至少4天"。记录为 5,760 分钟，窗口起点 2026-11-08T10:15:00Z（早于收到回答的约 10:17Z，只会少算剩余时间）。
- **自查中的一处调整：** 第一次生成的 V11 静默句没有写明“不以 R1 为依据”；自查后加强该句并重建，第一次生成的目录原样保留为 `BINDINGS_V11_SUPERSEDED_DRAFT_20261108/`（未使用、未送审）。
- **实现者：** Claude Opus 5.5（Anthropic）。**复审者：** Codex（OpenAI / GPT 家族），属于已知跨家族复审。请写明你的身份，以及是否为 fresh 会话。
- **只读要求：** 不连接服务器，不运行任何网络命令（本轮的测试与干跑都不调用真实 rasdial，也不做提权调用），不修改 policy、预注册、合同或任何已交付文件。允许的写入只有本目录下的 `RESPONSE_TEXT.md`，以及重跑测试时自动新建的 `test-evidence/<随机目录>/`（只写在副本上，live policy 不变）。

## 回复格式（执行驱动据此机器判定）

把结论写入 `CODEX_BINDING_REVIEW_ATTEMPT12/RESPONSE_TEXT.md`（UTF-8）。
规则（与执行驱动一致）：第一个非空行去掉两侧的 `*` 和空格之后，必须恰好等于 `VERDICT: PASS` 或 `VERDICT: BLOCK`；其余任何一行都不能写判定（即不要出现以 `verdict` 加冒号开头的行）。建议第一行就写成 `VERDICT: PASS` 或 `VERDICT: BLOCK`，后面不加任何字符。执行驱动只接受 PASS，并且要求本目录 `REQUEST_RECORD.json` 列出的执行驱动、请求文档、计划文件、`APPROVAL_TEXTS.json`、v21 文件、共存文件与 `QUIET_CONFIRMATION.json` 的 SHA 与当前字节一致。

## 分级原则（用户本人采用）

> 如果问题只影响本地对可选失败证据的标签（原始字节已保存、可以离线重新判定），并且不涉及训练过程与产物、成功验收、已认证的终态、服务器端写入或授权范围，就记为 NON-BLOCKING；服务器端生产者、授权范围、成功验收与终态问题仍为 BLOCKING。

## 请特别判断

1. **上一轮 B1：** 静默窗口字段现在只来自评审绑定的用户确认记录：在审查步骤（任何输入认领之前）校验记录字节与字段；读时钟之后计算 `needed = max(60, ceil((action_seconds + margin)/60))`（与 v20 要求相同）和剩余窗口 `floor((minutes·60 − elapsed)/60)`；起点在未来或剩余不足时在 INIT_CLAIM 与 init 之前停止；字段写为剩余分钟数，批准文本加入含记录 SHA、用户原话、窗口与剩余的句子；之后每个新鲜度检查点（init 前、open 前、runner 前）都复核窗口仍覆盖 `needed`。请判断这是否关闭了这一类问题。
2. **证据的分工与措辞：** 探针（当前进程）、CL107 共存决定（与现有 CL107 并行）、静默确认（不新增 preflight 或 launch）各自支撑各自的条件；静默句明确写出该确认是此字段的唯一依据、R1 不用于此字段、CL107 继续运行不在其内。批准文本里仍保留原有的委托原话与 R1 原话引文。请判断这些措辞是否如实、是否足够。
3. **窗口的读法：** 用户回答"至少4天"记为 5,760 分钟，起点取 10:15Z（早于收到回答），用本机 UTC 时钟计算已过时间。请判断这一读法是否保守、是否可接受。
4. **其余不变与证据对应：** 除上述修改外，执行驱动与 v11 相同，v21 包装与 v20 链一字未改；修复说明中每条测试声明是否都能在结果文件中找到对应用例。

## 可以本地重跑（Windows Python，无网络，不调用真实 rasdial，不提权）

```
"{PY}" -B test_execute_delegated_action_v12.py
"{PY}" -B dry_walk_executor_v12.py
```
在 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_STABILIZED_DEPLOY_V1/` 下运行。本轮测试与干跑使用合成的新鲜时钟条目，不受真实时钟记录 15:29 过期的影响。

## Experiment Plan
{plan}

## Method Description
{method}

## Implementation
{implementation}

## ARIS Phase 2.5 检查项与范围限制（与 API 复审相同的原文）

{checklist}
"""
    (OUT / "REQUEST.md").write_bytes(request.encode("utf-8"))
    record = {"reviewer": "Codex (OpenAI GPT family), cross-family to the implementer Claude Opus 5.5 (Anthropic)",
              "prompt": "ARIS experiment-bridge Phase 2.5 checklist and scope limits, request in REQUEST.md",
              "request_sha256": sha(OUT / "REQUEST.md"), "files": manifest,
              "created_at_utc": datetime.now(timezone.utc).isoformat()}
    (OUT / "REQUEST_RECORD.json").write_bytes((json.dumps(record, indent=1, sort_keys=True) + "\n").encode("utf-8"))
    print(json.dumps({"request": str(OUT / "REQUEST.md"), "request_sha256": record["request_sha256"],
                      "record_sha256": sha(OUT / "REQUEST_RECORD.json"), "files": len(manifest)}, indent=1))


if __name__ == "__main__":
    main()
