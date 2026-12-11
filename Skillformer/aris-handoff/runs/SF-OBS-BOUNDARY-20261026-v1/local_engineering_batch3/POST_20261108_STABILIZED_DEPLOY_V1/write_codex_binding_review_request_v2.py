"""Write the Codex cross-family review request for executor v6, vpn_check_v1 and BINDINGS_V5 (binding review attempt 6).

Creates CODEX_BINDING_REVIEW_ATTEMPT6/ with REQUEST.md and REQUEST_RECORD.json (absolute path -> SHA-256 of every
reviewed file, the manifest format executor v6 checks). Codex writes only RESPONSE_TEXT.md there (and test-evidence/ when
rerunning tests). Executor v6 accepts the review only if its first non-empty line, with surrounding * and spaces removed,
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

OUT = HERE / "CODEX_BINDING_REVIEW_ATTEMPT6"
PLAN = [HERE / "BINDINGS_V5/BINDING_REVIEW5_FIXES.md", HERE / "CODEX_BINDING_REVIEW_ATTEMPT5/RESPONSE_TEXT.md",
        HERE / "CODEX_BINDING_REVIEW_ATTEMPT5/CLAUDE_VERIFICATION.md", HERE / "BINDINGS_V4/BINDING_REVIEW4_FIXES.md",
        HERE / "DELEGATED_DEPLOY_DECISIONS_20261108_V1.md",
        HERE.parent / "POST_20261103_D0B08_LOCAL_PREP_V1/D0B08_VPN_CHECK_METHOD_USER_VERBATIM_V2.md",
        HERE / "BINDINGS_V5/UPLOAD_REQUEST.md", HERE / "BINDINGS_V5/RAW_LAUNCH_REQUEST.md",
        HERE / "USER_FIX4_DECISION_VERBATIM_20261108_V1.md"]
METHOD = [HERE / "CODEX_FIX4_VERIFICATION_V1.md", HERE / "CODEX_FIX4_REVIEW_RESPONSE_V1.md"]
IMPLEMENTATION = [
    HERE / "execute_delegated_action_v6.py", HERE / "vpn_check_v1.py", HERE / "test_execute_delegated_action_v6.py",
    HERE / "probe_fixture_v6.py", HERE / "BINDINGS_V5/EXECUTOR_V6_TEST_RESULT.json.txt", HERE / "dry_walk_executor_v6.py",
    HERE / "BINDINGS_V5/DRY_WALK_EXECUTOR_V6_RESULT.json.txt",
    HERE / "build_bindings_v5.py", HERE / "BINDINGS_V5/FIELD_DIFF.json", HERE / "BINDINGS_V5/APPROVAL_TEXTS.json",
    HERE / "BINDINGS_V5/UPLOAD_FINAL.json", HERE / "BINDINGS_V5/RAW_LAUNCH_FINAL.json",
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
    request = f"""# 交给 Codex：执行绑定第六次复审（跨家族，只读）

- **合同：** `SF-OBS-BOUNDARY-20261026-v1`；预注册 `0fa06289…` 未改动；v20 链（Codex fix4 PASS）未改动。
- **对象：** 执行驱动 `execute_delegated_action_v6.py`、新的 VPN 检查工具 `vpn_check_v1.py`、绑定 `BINDINGS_V5/`（bundle upload；detached raw calibration launch；两个计划与 V3/V4 逐字节相同）。
- **上一轮：** Codex 第五次复审（`CODEX_BINDING_REVIEW_ATTEMPT5/RESPONSE_TEXT.md` `9113ff1e…`）BLOCK，3 项；Claude 核实均属实（同目录 `CLAUDE_VERIFICATION.md`）。修复说明：`BINDINGS_V5/BINDING_REVIEW5_FIXES.md`，其中每条测试声明都写明了结果文件里的用例键名。
- **用户决定（原话，2026-11-08 约 10:35 本地）：** "Fix, Codex reviews"。
- **实现者：** Claude Opus 5.5（Anthropic）。**复审者：** Codex（OpenAI / GPT 家族），属于已知跨家族复审。请写明你的身份，以及是否为 fresh 会话。
- **只读要求：** 不连接服务器，不运行任何网络命令（本轮的测试与干跑都不调用真实 rasdial），不修改 policy、预注册、合同或任何已交付文件。允许的写入只有本目录下的 `RESPONSE_TEXT.md`，以及重跑测试时自动新建的 `test-evidence/<随机目录>/`（只写在副本上，live policy 不变）。

## 回复格式（执行驱动据此机器判定）

把结论写入 `CODEX_BINDING_REVIEW_ATTEMPT6/RESPONSE_TEXT.md`（UTF-8）。规则（与执行驱动一致）：第一个非空行去掉两侧的 `*` 和空格之后，必须恰好等于 `VERDICT: PASS` 或 `VERDICT: BLOCK`；其余任何一行都不能写判定（即不要出现以 `verdict` 加冒号开头的行）。建议第一行就写成 `VERDICT: PASS` 或 `VERDICT: BLOCK`，后面不加任何字符。执行驱动只接受 PASS，并且要求本目录 `REQUEST_RECORD.json` 列出的执行驱动、请求文档、计划文件与 `APPROVAL_TEXTS.json` 的 SHA 与当前字节一致。

## 分级原则（用户本人采用）

> 如果问题只影响本地对可选失败证据的标签（原始字节已保存、可以离线重新判定），并且不涉及训练过程与产物、成功验收、已认证的终态、服务器端写入或授权范围，就记为 NON-BLOCKING；服务器端生产者、授权范围、成功验收与终态问题仍为 BLOCKING。

## 请特别判断

1. **B1：** 一旦尝试了 open，收尾由 `main()` 的 `finally` 保证（记录本身被中断时也会进入）。close 之前只做本地读取，读取期间的中断被推迟，读取最多重复 3 次，之后才调用 close 子进程，close 只调用一次。请判断这是否关闭了"首次 close 调用之前的中断"这一类。注意，在构造参数和启动子进程之间仍有几条字节码的窗口，按范围限制第 4 条，我们没有为它加机制；如果你认为这个窗口确实会发生，请说明。
2. **B2：** 复审校验现在绑定执行驱动、请求文档、计划文件和 `APPROVAL_TEXTS.json` 四项。批准文本只读一次，比对之后用同一份字节解析。
3. **B3：** VPN 检查按用户的方法，作为单独的提权调用（`vpn_check_v1.py`）。执行驱动不再自己运行 rasdial，只核对这次调用的方法记录与证据。限制如实写出：脚本无法观测沙箱，记录中保存的是操作者对提权调用的声明。请判断这种处理是否满足用户的方法和 gate 的语义；如果你认为需要别的做法，请说明，这属于用户决定。
4. 修复说明中每条测试声明是否都能在结果文件中找到对应用例。

## 可以本地重跑（Windows Python，无网络，不调用真实 rasdial）

```
"{PY}" -B test_execute_delegated_action_v6.py
"{PY}" -B dry_walk_executor_v6.py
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
                      "record_sha256": sha(OUT / "REQUEST_RECORD.json"), "files": len(manifest)}, indent=1))


if __name__ == "__main__":
    main()
