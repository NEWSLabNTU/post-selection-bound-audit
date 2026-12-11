"""Write the Codex cross-family review request for executor v8 (raw readback) and BINDINGS_V7 (binding review attempt 8).

Creates CODEX_BINDING_REVIEW_ATTEMPT8/ with REQUEST.md and REQUEST_RECORD.json (absolute path -> SHA-256 of every
reviewed file, the manifest format executor v8 checks). Codex writes only RESPONSE_TEXT.md there (and test-evidence/ when
rerunning tests). Executor v8 accepts the review only if its first non-empty line, with surrounding * and spaces removed,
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

OUT = HERE / "CODEX_BINDING_REVIEW_ATTEMPT8"
PLAN = [HERE / "BINDINGS_V7/READBACK_DESIGN_V1.md", HERE / "CODEX_BINDING_REVIEW_ATTEMPT7/RESPONSE_TEXT.md",
        HERE / "EXECUTION_V7/EXECUTION_SUMMARY_20261108.md", HERE / "BINDINGS_V6/BINDING_REVIEW6_FIXES.md",
        HERE / "DELEGATED_DEPLOY_DECISIONS_20261108_V1.md",
        HERE.parent / "POST_20261103_D0B08_LOCAL_PREP_V1/D0B08_VPN_CHECK_METHOD_USER_VERBATIM_V2.md",
        HERE / "BINDINGS_V7/RAW_READBACK_REQUEST.md", HERE / "BINDINGS_V7/UPLOAD_REQUEST.md",
        HERE / "BINDINGS_V7/RAW_LAUNCH_REQUEST.md",
        HERE / "USER_FIX4_DECISION_VERBATIM_20261108_V1.md"]
METHOD = [HERE / "CODEX_FIX4_VERIFICATION_V1.md", HERE / "CODEX_FIX4_REVIEW_RESPONSE_V1.md"]
IMPLEMENTATION = [
    HERE / "execute_delegated_action_v8.py", HERE / "execute_delegated_action_v7.py", HERE / "vpn_record_v2.py",
    HERE / "test_execute_delegated_action_v8.py", HERE / "probe_fixture_v8.py",
    HERE / "BINDINGS_V7/EXECUTOR_V8_TEST_RESULT.json.txt", HERE / "dry_walk_executor_v8.py",
    HERE / "BINDINGS_V7/DRY_WALK_EXECUTOR_V8_RESULT.json.txt",
    HERE / "build_bindings_v7.py", HERE / "BINDINGS_V7/FIELD_DIFF.json", HERE / "BINDINGS_V7/APPROVAL_TEXTS.json",
    HERE / "BINDINGS_V7/RAW_READBACK_FINAL.json", HERE / "BINDINGS_V7/UPLOAD_FINAL.json",
    HERE / "BINDINGS_V7/RAW_LAUNCH_FINAL.json", HERE / "DEPLOY_DRAFTS_V5/RAW_READBACK_DRAFT.json",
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
    request = f"""# 交给 Codex：raw readback 执行绑定复审（第八次，跨家族，只读）

- **合同：** `SF-OBS-BOUNDARY-20261026-v1`；预注册 `0fa06289…` 未改动；v20 链（Codex fix4 PASS）未改动。
- **对象：** 执行驱动 `execute_delegated_action_v8.py`（在你第七次复审 PASS 的 v7 基础上，只增加 raw readback）、绑定 `BINDINGS_V7/`（新增 `RAW_READBACK_FINAL.json`；upload 与 raw launch 计划字节不变）。
- **背景：** 第七次复审 PASS 之后，upload 为 PASS，raw launch 为 LAUNCHED，远端 RUNNING（`EXECUTION_V7/EXECUTION_SUMMARY_20261108.md`）。本轮只在本地准备 readback，不做任何服务器动作。设计与改动见 `BINDINGS_V7/READBACK_DESIGN_V1.md`，每条测试声明都写明了结果文件里的用例键名；v7 → v8 的差异可以直接比较两个文件。
- **用户决定（原话，2026-11-08 约 11:20 本地）：** "先准备 readback"。
- **实现者：** Claude Opus 5.5（Anthropic）。**复审者：** Codex（OpenAI / GPT 家族），属于已知跨家族复审。请写明你的身份，以及是否为 fresh 会话。
- **只读要求：** 不连接服务器，不运行任何网络命令（本轮的测试与干跑都不调用真实 rasdial，也不做提权调用），不修改 policy、预注册、合同或任何已交付文件。允许的写入只有本目录下的 `RESPONSE_TEXT.md`，以及重跑测试时自动新建的 `test-evidence/<随机目录>/`（只写在副本上，live policy 不变）。

## 回复格式（执行驱动据此机器判定）

把结论写入 `CODEX_BINDING_REVIEW_ATTEMPT8/RESPONSE_TEXT.md`（UTF-8）。规则（与执行驱动一致）：第一个非空行去掉两侧的 `*` 和空格之后，必须恰好等于 `VERDICT: PASS` 或 `VERDICT: BLOCK`；其余任何一行都不能写判定（即不要出现以 `verdict` 加冒号开头的行）。建议第一行就写成 `VERDICT: PASS` 或 `VERDICT: BLOCK`，后面不加任何字符。执行驱动只接受 PASS，并且要求本目录 `REQUEST_RECORD.json` 列出的执行驱动、请求文档、计划文件与 `APPROVAL_TEXTS.json` 的 SHA 与当前字节一致。

## 分级原则（用户本人采用）

> 如果问题只影响本地对可选失败证据的标签（原始字节已保存、可以离线重新判定），并且不涉及训练过程与产物、成功验收、已认证的终态、服务器端写入或授权范围，就记为 NON-BLOCKING；服务器端生产者、授权范围、成功验收与终态问题仍为 BLOCKING。

## 请特别判断

1. **readback 绑定：** `RAW_READBACK_FINAL.json` 相对已复审草案只改状态与目标 pin，目标 pin 取自 live policy 中已启动 raw 任务的登记值；批准文本逐字含 PROC_SCOPE、UNKNOWN_SCOPE、LOG_SCOPE。
2. **时钟输入：** 由现有时钟工具通过的条目经 policy 条目 → SUMMARY.json → clock_measurement.json 绑定；gate 仍校验时效。请判断这条绑定是否足够、是否需要别的做法。
3. **占用预检与 reconcile：** readback 时活动占用必须恰好是它自己的目标；READBACK_PASS 之后只执行一次 reconcile；最终检查要求目标已释放且 terminal_by_readback 指向本 readback、结局属于 RELEASE_OUTCOMES；FAILED 结局按终态释放（负结果保留），RUNNING_BY_READBACK 不算成功。
4. **只在训练结束后读取：** 依靠探针规则（任何允许名单外的同账户进程都会停下）防止训练未结束时用掉唯一的 readback 条目。请判断这是否充分，以及修复说明中每条测试声明是否都能在结果文件中找到对应用例。

## 可以本地重跑（Windows Python，无网络，不调用真实 rasdial，不提权）

```
"{PY}" -B test_execute_delegated_action_v8.py
"{PY}" -B dry_walk_executor_v8.py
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
