# -*- coding: utf-8 -*-
"""Write the Codex cross-family review request for the v21 readback coexistence (executor v11, BINDINGS_V10; attempt 11).

Creates CODEX_BINDING_REVIEW_ATTEMPT11/ with REQUEST.md and REQUEST_RECORD.json (absolute path -> SHA-256 of every
reviewed file, the manifest format executor v11 checks). Codex writes only RESPONSE_TEXT.md there (and test-evidence/ when
rerunning tests). Executor v11 accepts the review only if its first non-empty line, with surrounding * and spaces removed,
equals VERDICT: PASS, no other line states a verdict, and this manifest lists the executor, the action's request
document, the action's plan file and APPROVAL_TEXTS.json with their current SHA-256.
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

OUT = HERE / "CODEX_BINDING_REVIEW_ATTEMPT11"
PLAN = [HERE / "BINDINGS_V10/V21_COEXISTENCE_DESIGN.md", HERE / "USER_CL107_COEXISTENCE_DECISION_VERBATIM_20261108_V1.md",
        HERE / "CODEX_BINDING_REVIEW_ATTEMPT10/RESPONSE_TEXT.md", HERE / "CODEX_BINDING_REVIEW_ATTEMPT10/CLAUDE_VERIFICATION.md",
        HERE / "BINDINGS_V9/BINDING_REVIEW9_FIXES.md", HERE / "BINDINGS_V7/READBACK_DESIGN_V1.md",
        HERE / "SERVER_PROBES/clock_20261108T1730/stdout.txt", HERE / "SERVER_PROBES/clock_20261108T1730/INSPECTION.json",
        HERE.parent / "CLOCK_GENERIC_V1/scaleout_clock_remeasure_rb1108a/CLOCK_ACCEPTANCE_REPORT_V1.md",
        HERE.parent / "CLOCK_GENERIC_V1/scaleout_clock_remeasure_rb1108a/CLOCK_EXECUTION_METHOD_V1.json",
        HERE / "EXECUTION_V7/EXECUTION_SUMMARY_20261108.md", HERE / "BINDINGS_V6/BINDING_REVIEW6_FIXES.md",
        HERE / "DELEGATED_DEPLOY_DECISIONS_20261108_V1.md",
        HERE.parent / "POST_20261103_D0B08_LOCAL_PREP_V1/D0B08_VPN_CHECK_METHOD_USER_VERBATIM_V2.md",
        HERE / "BINDINGS_V10/RAW_READBACK_REQUEST.md", HERE / "BINDINGS_V10/UPLOAD_REQUEST.md",
        HERE / "BINDINGS_V10/RAW_LAUNCH_REQUEST.md",
        HERE / "USER_FIX4_DECISION_VERBATIM_20261108_V1.md"]
METHOD = [HERE / "CODEX_FIX4_VERIFICATION_V1.md", HERE / "CODEX_FIX4_REVIEW_RESPONSE_V1.md"]
IMPLEMENTATION = [
    HERE / "a4_action_coexist_v21.py", HERE / "a4_action_gate_v21.py", HERE / "a4_action_runner_v21.py",
    HERE / "execute_delegated_action_v11.py", HERE / "execute_delegated_action_v10.py", HERE / "vpn_record_v2.py",
    HERE / "test_execute_delegated_action_v11.py", HERE / "probe_fixture_v11.py", HERE / "test_launch_plan_v1.py",
    HERE / "BINDINGS_V10/EXECUTOR_V11_TEST_RESULT.json.txt", HERE / "dry_walk_executor_v11.py",
    HERE / "BINDINGS_V10/DRY_WALK_EXECUTOR_V11_RESULT.json.txt",
    HERE / "build_bindings_v10.py", HERE / "BINDINGS_V10/APPROVAL_TEXTS.json",
    HERE / "BINDINGS_V10/COEXISTENCE_DECISION_V1.json", HERE / "BINDINGS_V10/OTHER_MAINLINE_REPLY_V1.md",
    HERE / "BINDINGS_V10/COEXISTENCE_PROCESSES.json", HERE / "BINDINGS_V10/RAW_READBACK_FINAL.json",
    HERE / "BINDINGS_V10/UPLOAD_FINAL.json", HERE / "BINDINGS_V10/RAW_LAUNCH_FINAL.json",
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
    request = f"""# 交给 Codex：v21 readback 共存修订复审（第十一次，跨家族，只读）

- **合同：** `SF-OBS-BOUNDARY-20261026-v1`；预注册 `0fa06289…` 未改动；v20 链（Codex fix4 PASS）未改动。
- **对象：** v21 外层包装 `a4_action_coexist_v21.py`、`a4_action_gate_v21.py`、`a4_action_runner_v21.py`（v20 链文件一字不改、按 SHA 固定），执行驱动 `execute_delegated_action_v11.py`（= 你第十次复审 PASS 的 v10 加上 readback 共存；可直接与 v10 比较），绑定 `BINDINGS_V10/`（计划字节不变，新增共存决定、回复与 CL107 进程允许名单）。
- **背景：** 17:29 的只读探针发现另一主线 CL107 在 GPU 上训练（约 13:57 起，约 10 GB），我们的 raw 任务进程已全部结束。v20 链要求“另一主线没有 GPU 任务”，无法如实批准 readback；改动 v20 文件又会使已启动计划的链指纹失效。设计与理由见 `BINDINGS_V10/V21_COEXISTENCE_DESIGN.md`，每条测试声明都写明了结果文件里的用例键名。
- **用户决定（原话，2026-11-08）：** 约 17:35 共存决定（见 `USER_CL107_COEXISTENCE_DECISION_VERBATIM_20261108_V1.md`）；约 17:40 用户转达的 CL107 回复 "CL107接受共卡，为launch发布，不依赖ssh，你方的ssh不会影响本进程"；约 17:50 "107要训练很多天，我们等不了，如果目前的链条读不了，那就只能修订了"。
- **实现者：** Claude Opus 5.5（Anthropic）。**复审者：** Codex（OpenAI / GPT 家族），属于已知跨家族复审。请写明你的身份，以及是否为 fresh 会话。
- **只读要求：** 不连接服务器，不运行任何网络命令（本轮的测试与干跑都不调用真实 rasdial，也不做提权调用），不修改 policy、预注册、合同或任何已交付文件。允许的写入只有本目录下的 `RESPONSE_TEXT.md`，以及重跑测试时自动新建的 `test-evidence/<随机目录>/`（只写在副本上，live policy 不变）。

## 回复格式（执行驱动据此机器判定）

把结论写入 `CODEX_BINDING_REVIEW_ATTEMPT11/RESPONSE_TEXT.md`（UTF-8）。
规则（与执行驱动一致）：第一个非空行去掉两侧的 `*` 和空格之后，必须恰好等于 `VERDICT: PASS` 或 `VERDICT: BLOCK`；其余任何一行都不能写判定（即不要出现以 `verdict` 加冒号开头的行）。建议第一行就写成 `VERDICT: PASS` 或 `VERDICT: BLOCK`，后面不加任何字符。执行驱动只接受 PASS，并且要求本目录 `REQUEST_RECORD.json` 列出的执行驱动、请求文档、计划文件与 `APPROVAL_TEXTS.json` 的 SHA 与当前字节一致。

## 分级原则（用户本人采用）

> 如果问题只影响本地对可选失败证据的标签（原始字节已保存、可以离线重新判定），并且不涉及训练过程与产物、成功验收、已认证的终态、服务器端写入或授权范围，就记为 NON-BLOCKING；服务器端生产者、授权范围、成功验收与终态问题仍为 BLOCKING。

## 请特别判断

1. **v21 包装的正确性与范围：** 只替换 `validate_approval` 一个函数；GPU 任务字段为 true 时仅对 readback 放开，且须 running=true、证据 v1 校验通过、回复文件 SHA 吻合，然后在把该字段设为 false 的副本上运行完整的 v20 校验；launch / upload 维持 v20 规则；v20 文件在导入前按 SHA 核对。请判断这一包装是否保持了 v20 的其余全部检查、是否没有为 launch 打开口子、以及“链指纹不变”的做法是否可接受。
2. **共存证据的真实性：** 批准字段按探针实际所见填写（有 CL107 才为 true 并绑定决定，否则走 v20 路径）；回复文件如实写明由用户转达。请判断这是否满足字段语义与已有共存证据规则。
3. **探针允许名单：** 只放行 `COEXISTENCE_PROCESSES.json` 中逐行取自真实探针的 CL107 进程（精确 comm 与 args、数量上限），这些进程可以占 GPU；其他同账户 GPU 进程仍拒绝；upload / launch 不放行。请判断是否足够保守、是否会误放行。
4. **测试用的 launch 计划与证据对应：** 已执行 launch 的授权已不足 36,575 s 窗口，测试与干跑改用 `test_launch_plan_v1.py` 生成的仅测试计划（与真实计划只差 expires_at）。请判断这是否合适，以及设计说明中每条测试声明是否都能在结果文件中找到对应用例。

## 可以本地重跑（Windows Python，无网络，不调用真实 rasdial，不提权）

```
"{PY}" -B test_execute_delegated_action_v11.py
"{PY}" -B dry_walk_executor_v11.py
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
