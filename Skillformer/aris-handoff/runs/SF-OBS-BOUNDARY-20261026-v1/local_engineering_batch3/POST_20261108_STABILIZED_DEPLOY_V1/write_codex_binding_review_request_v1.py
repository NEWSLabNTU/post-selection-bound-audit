"""Write the Codex cross-family review request for executor v5 and BINDINGS_V4 (attempt 5 of the binding review).

Creates CODEX_BINDING_REVIEW_ATTEMPT5/ with REQUEST.md (instructions, the ARIS Phase 2.5 checklist and scope limits as
used for the API reviews, and the file list) and REQUEST_RECORD.json (the same manifest format the API sender writes:
absolute path -> SHA-256 of every reviewed file). Codex writes only RESPONSE_TEXT.md in that directory. Executor v5 accepts
a review only if that file's first non-empty line is VERDICT: PASS, no other verdict line appears, and this manifest lists
the executor and the action's request document with their current SHA-256.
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

OUT = HERE / "CODEX_BINDING_REVIEW_ATTEMPT5"
PLAN = [HERE / "BINDINGS_V4/BINDING_REVIEW4_FIXES.md", HERE / "API_BINDING_REVIEW_ATTEMPT4/RESPONSE_TEXT.md",
        HERE / "BINDINGS_V3/BINDING_REVIEW4_VERIFICATION.md", HERE / "BINDINGS_V3/BINDING_REVIEW3_FIXES.md",
        HERE / "API_BINDING_REVIEW_ATTEMPT3/RESPONSE_TEXT.md", HERE / "DELEGATED_DEPLOY_DECISIONS_20261108_V1.md",
        HERE / "BINDINGS_V4/UPLOAD_REQUEST.md", HERE / "BINDINGS_V4/RAW_LAUNCH_REQUEST.md",
        HERE / "USER_FIX4_DECISION_VERBATIM_20261108_V1.md"]
METHOD = [HERE / "CODEX_FIX4_VERIFICATION_V1.md", HERE / "CODEX_FIX4_REVIEW_RESPONSE_V1.md"]
IMPLEMENTATION = [
    HERE / "execute_delegated_action_v5.py", HERE / "test_execute_delegated_action_v5.py", HERE / "probe_fixture_v5.py",
    HERE / "BINDINGS_V4/EXECUTOR_V5_TEST_RESULT.json.txt", HERE / "dry_walk_executor_v5.py",
    HERE / "BINDINGS_V4/DRY_WALK_EXECUTOR_V5_RESULT.json.txt",
    HERE / "build_bindings_v4.py", HERE / "BINDINGS_V4/FIELD_DIFF.json", HERE / "BINDINGS_V4/APPROVAL_TEXTS.json",
    HERE / "BINDINGS_V4/UPLOAD_FINAL.json", HERE / "BINDINGS_V4/RAW_LAUNCH_FINAL.json",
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
        rows.append("- `%s` (`%s`)" % (path.relative_to(HERE.parents[3]) if HERE.parents[3] in path.parents
                                       else path, manifest[str(path)]))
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
    request = f"""# 交给 Codex：执行绑定第五次复审（跨家族，只读）

- **合同：** `SF-OBS-BOUNDARY-20261026-v1`；预注册 `0fa06289…` 未改动；v20 链（Codex fix4 PASS）未改动。
- **对象：** 两个一次性服务器动作的执行驱动 `execute_delegated_action_v5.py` 与绑定 `BINDINGS_V4/`（bundle upload；detached raw calibration launch）。
- **上一轮：** API 复审 ATTEMPT4（gpt-6-astra xhigh）为 BLOCK，2 项，Claude 核实均属实（`BINDINGS_V3/BINDING_REVIEW4_VERIFICATION.md`）；修复说明见 `BINDINGS_V4/BINDING_REVIEW4_FIXES.md`。
- **用户决定（原话，2026-11-08 约 10:15 本地）：** "继续修补，修补完之后交给codex复审"。
- **实现者：** Claude Opus 5.5（Anthropic）。**复审者：** Codex（OpenAI / GPT 家族），属于已知的跨家族复审。请在回复中写明你的身份。
- **只读要求：** 不连接服务器，不运行 rasdial 以外的网络命令，不修改 policy、预注册、合同或任何已交付文件。允许的写入只有本目录下的 `RESPONSE_TEXT.md`，以及重跑测试时自动新建的 `test-evidence/<随机目录>/`（只写在副本上，live policy 不变）。

## 回复格式（执行驱动据此判定，务必遵守）

把复审结论写入 `CODEX_BINDING_REVIEW_ATTEMPT5/RESPONSE_TEXT.md`（UTF-8）。**第一行必须单独一行、且恰好是** `VERDICT: PASS` 或 `VERDICT: BLOCK`（后面不加任何字符）；正文中不要再出现以 `VERDICT:` 开头的行。执行驱动只接受第一行为 `VERDICT: PASS`、全文只有这一行判定，并且本目录 `REQUEST_RECORD.json` 列出的执行驱动与请求文档 SHA 与当前字节一致的复审。

## 分级原则（用户本人采用）

> 如果问题只影响本地对可选失败证据的标签（原始字节已保存、可以离线重新判定），并且不涉及训练过程与产物、成功验收、已认证的终态、服务器端写入或授权范围，就记为 NON-BLOCKING；服务器端生产者、授权范围、成功验收与终态问题仍为 BLOCKING。

## 请特别判断

1. B1 修复（`main()` 对 BaseException 的处理、`Executor.step()` 的 INTERRUPTED 记录、收尾后再抛出）是否完整关闭"open 之后收尾被绕过"这一类。
2. B2 修复（`finish()` 先写最后一次 STEPS.json、再判定、再写方法记录；方法记录写入失败时打印值与退出码一致）。
3. **设计决定，请明确表态：** 中断恰好落在 close 子进程本身时，不重试 close，只记录 `gate_left_open: true` 并重新抛出中断（理由：重试会无视操作者的 Ctrl+C，并违反不重试原则）。如果你认为这里必须再尝试一次 close，请说明，这属于用户决定。
4. 修复说明中的每一条测试声明是否都能在结果文件中找到对应用例（上一轮曾有声明超出测试覆盖的问题）。

## 可以本地重跑（Windows Python，无网络；干跑的每个用例各调用一次本地无参数 rasdial，只读）

```
"{PY}" -B test_execute_delegated_action_v5.py
"{PY}" -B dry_walk_executor_v5.py
```
在 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_STABILIZED_DEPLOY_V1/` 下运行。时钟记录在本地 15:29 过期，之后 approval 预检会按设计拒绝。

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
                      "files": len(manifest)}, indent=1))


if __name__ == "__main__":
    main()
