# -*- coding: utf-8 -*-
"""Write the Codex cross-family code review request for native v4 / trainer v6 / recorder v1 (attempt 2,
after the six review-1 fixes).

Creates CODEX_REVIEW_ATTEMPT2/ with REQUEST.md and REQUEST_RECORD.json (absolute path -> SHA-256 of every listed
file). Codex writes only RESPONSE_TEXT.md there (and test-evidence/ if it reruns tests elsewhere).
"""
from __future__ import annotations

import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
BATCH = HERE.parent
ROOT = HERE.parents[3]  # aris-handoff
DEPLOY = BATCH / "POST_20261108_STABILIZED_DEPLOY_V1"
sys.path.insert(0, str(DEPLOY))
import send_binding_review_v4 as api  # noqa: E402  (ARIS Phase 2.5 text)

OUT = HERE / "CODEX_REVIEW_ATTEMPT2"
CONSULT = BATCH / "POST_20261108_EXTERNAL_CONSULT_V2"
PLAN = [HERE / "REVIEW1_FIXES_V1.md", HERE / "CODEX_REVIEW_ATTEMPT1/RESPONSE_TEXT.md",
        ROOT / "AMENDMENT_REQUEST.md", HERE / "V6_DELIVERY_V2.md", HERE / "V6_DELIVERY_V1.md",
        BATCH / "POST_20261108_RAW_FAILURE_ANALYSIS_V1/RAW_FAILURE_ANALYSIS_V1.md",
        CONSULT / "CLAUDE_EXTERNAL_CONSULT_COMPARISON_V2.md", CONSULT / "API_CONSULT_ATTEMPT1/RESPONSE_TEXT.md",
        CONSULT / "API_CONSULT_FOLLOWUP_ATTEMPT1/RESPONSE_TEXT.md", ROOT / "config/preregistration.json"]
METHOD = [BATCH / "POST_20261107_STABILIZATION_V1/formal_native_model_v3.py",
          BATCH / "POST_20261107_STABILIZATION_V1/formal_s6_train_v5.py",
          ROOT / "tools/formal_s6_train_v2.py", ROOT / "tools/formal_native_model_v2.py",
          DEPLOY / "formal_prefix_artifacts_v3.py",
          BATCH / "POST_20261107_RAW_REPLAY_DIAG_V1/RAW_RERUN_V1/bundle/model_utils.py",
          BATCH / "POST_20261107_RAW_REPLAY_DIAG_V1/RAW_RERUN_V1/bundle/model_state.py",
          BATCH / "POST_20261107_RAW_REPLAY_DIAG_V1/RAW_RERUN_V1/bundle/model_fourier.py"]
IMPLEMENTATION = [HERE / "formal_native_model_v4.py", HERE / "formal_s6_train_v6.py",
                  HERE / "formal_s6_diag_record_v1.py", HERE / "test_raw_stab_diag_wsl_v1.py",
                  HERE / "TEST_RESULT_V2.txt", HERE / "TEST_RESULT_V2_RUN1_FAILED.txt",
                  HERE / "REVIEWED_ATTEMPT1_FILES/formal_native_model_v4.py",
                  HERE / "REVIEWED_ATTEMPT1_FILES/formal_s6_train_v6.py",
                  HERE / "REVIEWED_ATTEMPT1_FILES/formal_s6_diag_record_v1.py",
                  HERE / "REVIEWED_ATTEMPT1_FILES/test_raw_stab_diag_wsl_v1.py",
                  ROOT / "tools/formal_data_load_v5.py"]
PY = "/home/thsxw/skillformer_envs/sf_server_cu128/bin/python"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def listing(paths, manifest):
    rows = []
    for path in paths:
        path = path.resolve()
        manifest[str(path)] = sha(path)
        rows.append("- `%s` (`%s`)" % (path.relative_to(ROOT.parent), manifest[str(path)]))
    return "\n".join(rows)


def main():
    OUT.mkdir()
    manifest = {}
    plan, method, implementation = listing(PLAN, manifest), listing(METHOD, manifest), listing(IMPLEMENTATION, manifest)
    checklist = api.PHASE_25.split("Context added by the requester")[0].format(
        plan="(files listed under 'Experiment Plan' above; read them from the repository)",
        method="(files listed under 'Method Description' above)",
        implementation="(files listed under 'Implementation' above)")
    request = f"""# 交给 Codex：训练器 v6 / native 模型 v4 代码复审（第二次，跨家族，只读）

- **合同：** `SF-OBS-BOUNDARY-20261026-v1`；预注册 `0fa06289…` 未改动；正式训练定义未改动。
- **对象：** 修复你第一次复审 6 项阻断之后的 `formal_native_model_v4.py`、`formal_s6_train_v6.py`、`formal_s6_diag_record_v1.py`。
  - 第一次被审的原文件保存在 `REVIEWED_ATTEMPT1_FILES/`，可以直接比较。
  - 逐项修复与按类自查表见 `REVIEW1_FIXES_V1.md`，交付说明见 `V6_DELIVERY_V2.md`。
  - 修复过程中有一次失败的测试运行，原因是测试的注入写法，已修好，原样保留在 `TEST_RESULT_V2_RUN1_FAILED.txt`。
- **背景与用户决定：**
  - raw 已失败三次；外部咨询（gpt-6-astra）建议用对照 B 和两个单独测试的候选 L（峰值 1e-4）、Q（主 encoder 加 QK 归一化）做诊断，并先补齐故障现场记录。
  - 用户的决定和修订草案见 `AMENDMENT_REQUEST.md` 末尾的 2026-11-08 条目，用户原话："起草修订申请"、"S2 分阶段"、"开始实现 v6"。
  - 本轮只复审本地实现；部署链改造和服务器动作不在本轮范围内。
- **实现者：** Claude Opus 5.5（Anthropic）。**复审者：** Codex（OpenAI / GPT 家族），属于已知跨家族复审。请写明你的身份，以及是否为 fresh 会话。
- **只读要求：**
  - 不连接服务器，不运行网络命令；
  - 不修改 policy、预注册、合同或任何已交付文件；
  - 允许写入的只有本目录下的 `RESPONSE_TEXT.md`。如需重跑测试，请把输出写到本目录下新建的 `test-evidence/<随机目录>/`。测试本身只用临时目录。

## 回复格式

把结论写入 `CODEX_REVIEW_ATTEMPT2/RESPONSE_TEXT.md`（UTF-8）：
- 第一行恰好写 `VERDICT: PASS` 或 `VERDICT: BLOCK`，后面不加任何字符，其余任何一行都不要写判定；
- 阻断项逐条给出文件、行号、失败情形和修复要求；
- 非阻断项单独列出。

## 请特别判断

0. **上一轮 B1–B6 是否都已关闭，修复是否按类覆盖了同类路径。** 请对照 `REVIEW1_FIXES_V1.md` 的自查表，以及测试里真实文件记录器的故障组合、阶段标记、第 0 步路径、有效行口径、裁剪前梯度、门槛输入校验和峰值上限，判断是否还有同类的遗漏。
1. **v6 是否只增加了观测、不改变训练定义。** 不开诊断时，额外执行的只剩更新后的有限性检查。测试 `v6_bitwise_v5_and_recorder_changes_nothing` 显示，在 CPU 上 v6 与 v5 的结果逐位一致，打开诊断后也逐位一致。请判断：
   - GPU 上是否还有哪条路径会改变训练轨迹：注意力统计那次前向（eval 模式、no_grad、临时关闭快速路径、fork 随机流）、每步的随机状态复制、更新后的有限性检查、第 0 步 V0；
   - 关闭快速路径的全局开关是否在所有情况下都能恢复。
2. **QK-RMS 层的语义。** 请对照 PyTorch 2.7 的 `TransformerEncoderLayer` 和 `MultiheadAttention` 判断：
   - mask 的形状与加法顺序；
   - dropout 的位置与概率；
   - pre-norm 结构；
   - 推理快速路径能否绕过它；
   - eps 1e-6 与 √d_head 缩放；
   - 类替换（`__class__`）是否安全，对 `state_dict` 和保存/加载是否有影响。
3. **故障现场记录是否足以定位首个故障。** 包括：
   - 非有限参数的名字和计数；
   - 失败那一步的 batch 和 loss；
   - 失败快照的"更新前/更新后"标记，以及随机状态与 sampler 的可复现性；
   - 更新后对参数和 AdamW 状态的有限性检查。
4. **诊断统计的口径。** Q/K/V 拆分、AdamW 的 √v̂ 与 eps 比例、相对更新、注意力的有效行、mask、entropy 与被遮蔽质量、确定性子采样：是否正确，是否有误导。
5. **记录器和门槛函数。** 字节上限不会抛异常但会跳过写入，这种做法是否合适；门槛实现是否与修订条目第 3.4 节一致，尤其是警报"第 3,840 步之后连续两个点都超过此前最佳的 3 倍"的边界。
6. **测试声明与结果。** `V6_DELIVERY_V2.md` 和 `REVIEW1_FIXES_V1.md` 中的每条测试声明是否都能在 `TEST_RESULT_V2.txt` 中找到对应结果；有没有该测而没测的路径。

## 可以本地重跑

在 WSL 中、本目录下运行（大约需要 32 分钟 CPU）：

```
{PY} -I -B test_raw_stab_diag_wsl_v1.py
```

## Experiment Plan
{plan}

## Method Description
{method}

## Implementation
{implementation}

## ARIS Phase 2.5 检查项与范围限制（原文）

{checklist}
"""
    (OUT / "REQUEST.md").write_bytes(request.encode("utf-8"))
    record = {"reviewer": "Codex (OpenAI GPT family), cross-family to the implementer Claude Opus 5.5 (Anthropic)",
              "prompt": "ARIS experiment-bridge Phase 2.5 checklist and scope limits, request in REQUEST.md",
              "request_sha256": sha(OUT / "REQUEST.md"), "files": manifest,
              "created_at_utc": datetime.now(timezone.utc).isoformat()}
    (OUT / "REQUEST_RECORD.json").write_bytes((json.dumps(record, indent=1, sort_keys=True) + "\n").encode("utf-8"))
    print(json.dumps({"request_sha256": record["request_sha256"], "record_sha256": sha(OUT / "REQUEST_RECORD.json"),
                      "files": len(manifest)}, indent=1))


if __name__ == "__main__":
    main()
