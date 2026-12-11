"""Write the local-only V0B01 request and Claude review package."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
ENGINEERING = HERE.parent
BATCHES = ENGINEERING / "SCALEOUT_BATCHES_20261031"
BATCH = BATCHES / "v0b01"
TOOLS = HERE.parents[3] / "tools"
REQUEST_SPEC = HERE / "V0B01_BATCH_REQUEST_SPEC_V1.json"
CANONICAL_SPEC = HERE / "V0B01_CANONICAL_BATCH_SPEC_V1.json"
VALIDATION_SPEC = HERE / "V0B01_BUNDLE_VALIDATION_SPEC_V1.json"
VALIDATION_RESULT = HERE / "V0B01_BUNDLE_VALIDATION_RESULT_V1.json"
STATIC_RESULT = HERE / "V0B01_STATIC_VALIDATION_RESULT_V1.json"
METRICS = HERE / "V0B01_PLANNING_METRICS_V1.json"
LEDGER = BATCHES / "ledgers" / "V0" / "ledger_revision_000006.json"
CLOCK = (ENGINEERING / "CLOCK_GENERIC_V1" / "scaleout_clock_remeasure_t8c1102b"
         / "CLOCK_MEASURE_ATTEMPT1" / "clock_measurement.json")
VPN = (ENGINEERING / "POST_20261103_D0B08_LOCAL_PREP_V1"
       / "D0B08_VPN_CHECK_METHOD_USER_VERBATIM_V2.md")
ACCEPTANCE = (ENGINEERING / "POST_20261102_D0B04_ACCEPTANCE_AND_NEXT_TOOLS_V1"
              / "validate_full_batch_acceptance_v4.py")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_new(path: Path, text: str) -> None:
    with path.open("x", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def fmt_int(value: int) -> str:
    return f"{value:,}"


def main() -> int:
    req = json.loads(REQUEST_SPEC.read_bytes())
    plan = json.loads((BATCH / "bundle" / "plan.json").read_bytes())
    metrics = json.loads(METRICS.read_bytes())
    validation = json.loads(VALIDATION_RESULT.read_bytes())
    static = json.loads(STATIC_RESULT.read_bytes())
    parents = req["parents"]
    total = metrics["totals"]
    city = metrics["city_totals"][0]
    parent_lines = "\n".join(
        f"{index}. `{parent}`（Las Vegas）" for index, parent in enumerate(parents, 1))

    role_audit = f"""# V0 与 D0 正式提取链路等价性核对 v1

状态：`PASS_LOCAL_CODE_AND_GENERATED_CONTROL_AUDIT / NO_SERVER / NOT_AUTHORIZED`。

## 1. 结论

在用户指定的 preparer v5、gate v10、runner v4、driver v13、worker v13，以及 targets、control policy roles 和正式验收器范围内，V0 与 D0 使用相同的正式提取和验收路径。核对未发现会改变工程语义的角色差异；差异仅为角色字符串、角色账本和父日志集合。因此本地准备可以继续，不需要临时修改实现。

## 2. 逐项证据

- `formal_data_extract_v5.py`：只允许 D0/V0/A；target capability 明确要求 D0/V0 有 targets、A 无 targets。D0/V0 都实例化 `NuPlanTargets`，写 targets 目录及 manifest，往返检查 inputs/targets 的 record_id 一致，并报告同一 `D0_V0_INPUT_AND_TARGET_VALIDITY_FILTERED`。
- `formal_scaleout_batch_builder_v2.py`：支持 D0/V0/A；D0/V0 的 extraction request 都写 `targets=true`，control policy 的 `roles` 精确为当前单一角色。本批 40/40 request 的 role 均为 V0、targets 均为 true，40/40 policy 的 roles 均为 `[\"V0\"]`。
- `formal_scaleout_driver_v11.py`（由固定 SHA 的 v13 包装层加载）：D0/V0 的 `PER_RECORD_BYTES` 都是 171,208 B；同一 cutoff、硬门槛、预算公式、账本和串行 worker 路径适用于两者。本批 40/40 worker request 的 per-record 值均为 171,208 B。
- `formal_scaleout_remote_worker_v11.py`（由固定 SHA 的 v13 包装层加载）：接收 D0/V0/A，未对 D0 与 V0设置不同的 worker 分支；固定 extraction argv、门禁、supervisor 和 receipt 路径相同。
- `formal_parent_receipt_v3.py`（由 receipt v4 包装层固定加载）：D0/V0 都要求 summary 有 targets manifest，并同时核对 inputs 与 targets，future validity 采用同一 D0/V0 值。
- `validate_full_batch_acceptance_v4.py`：在 v3 的正式 D0/V0 批次验收基础上只修正父日志集合比较，不引入 D0/V0 分支差异；两者都要求逐父日志工程回执和 `records + formal_exclusions = extractor_grid`。
- gate v10 与 runner v4 只绑定 policy 里的 `approved_role`、plan、driver、账本和上传对象，不对 D0/V0 设不同授权路径。

## 3. 生成物交叉核对

- plan role 为 V0，账本为 revision 6；40 条 plan jobs 与请求父日志逐字一致、字典序且无重复。
- 40/40 extraction request：role=V0、targets=true。
- 40/40 control policy：roles=[V0]、同一 sampling rule 和工具 SHA。
- 40/40 worker request：role=V0、role output dir 为 `/V0`、target-capable extractor、同一 driver/worker/supervisor/receipt 链。
- verifier v2 与 static checker 均 exit 0；没有用 D0 特例来替代 V0 校验。

## 4. 边界

本核对只证明执行前代码路径和控制生成物在 D0/V0 间等价，不证明服务器运行成功、数据内容正确或科学结论。没有连接服务器、读取 DB/地图/mini/数组/排除内容、修改真实 policy 或使用 GPU。
"""
    role_audit_path = HERE / "V0B01_D0_V0_ROLE_EQUIVALENCE_AUDIT_V1.md"
    write_new(role_audit_path, role_audit)

    request = f"""# 第一批 V0：v0b01 执行请求 v1（未批准）

状态：`LOCAL_PREPARED / UNAPPROVED / PENDING_CLAUDE_LIMITED_REVIEW / DO_NOT_EXECUTE`。

本请求只固定未来可能执行的 `control-upload → 工程验收并 record-result PASS → batch-extract → 本地工程验收 → record-result → release`。此次本地准备没有连接服务器，没有初始化或修改真实 policy 条目，也没有读取 DB、地图、mini、数值数组、排除文件或另一主线文件。

## 1. 固定对象与角色等价性

- contract / batch / future policy entry / role：`SF-OBS-BOUNDARY-20261026-v1` / `v0b01` / `scaleout_batch_v0b01` / `V0`。
- V0 与 D0 链路等价核对：`V0B01_D0_V0_ROLE_EQUIVALENCE_AUDIT_V1.md`，SHA-256 `{digest(role_audit_path)}`，结论 PASS；未发现 targets、control roles、worker 或正式验收的语义差异。
- plan / canonical batch spec SHA-256：`{digest(BATCH / 'bundle' / 'plan.json')}` / `{digest(CANONICAL_SPEC)}`。
- control script / manifest SHA-256：`{digest(BATCH / 'control_upload.sh')}` / `{digest(BATCH / 'control_upload_manifest.json')}`。
- control script 大小：`{fmt_int((BATCH / 'control_upload.sh').stat().st_size)} B`，小于 `1,048,576 B`，余量 `{fmt_int(1048576 - (BATCH / 'control_upload.sh').stat().st_size)} B`；40 个父日志全部容纳，不需要缩减。1 MiB 只是 runner v4 的上传载荷上限，不是资源门槛。
- upload list SHA-256：`{digest(BATCH / 'bundle' / 'upload_list.json')}`；固定上传文件 120 个。
- batch_sources_v3 SHA-256：`{digest(BATCHES / 'batch_sources_v3.json')}`。
- V0 ledger revision 6 SHA-256：`{digest(LEDGER)}`；133 个条目中 130 个 `NOT_STARTED`，本批取字典序最前 40 个。
- t8c1102b 时钟记录 SHA-256：`{digest(CLOCK)}`；server offset `-242 s`、round trip `1.093 s`，约在 `2026-11-03 19:52+08:00` 满 24 小时，本批 policy expiry 早于该时刻。
- preparer v5 / verifier v2 / static checker v1 SHA-256：`{digest(TOOLS / 'prepare_scaleout_batch_v5.py')}` / `{digest(TOOLS / 'validate_scaleout_bundle_v2.py')}` / `{digest(TOOLS / 'validate_scaleout_batch_static_v1.py')}`。
- gate v10 / runner v4 / driver v13 / worker v13 SHA-256：`{digest(TOOLS / 'update_execution_policy_gate_v10.py')}` / `{digest(TOOLS / 'scaleout_batch_runner_v4.py')}` / `{digest(TOOLS / 'formal_scaleout_driver_v13.py')}` / `{digest(TOOLS / 'formal_scaleout_remote_worker_v13.py')}`。
- ledger v2 / full-batch acceptance v4 SHA-256：`{digest(TOOLS / 'formal_extraction_ledger_v2.py')}` / `{digest(ACCEPTANCE)}`。

## 2. 固定父日志与规划量

父日志来自 V0 revision 6 的 `NOT_STARTED`，按字典序取前 40 个，无重复：

{parent_lines}

这 40 个恰好都属于 Las Vegas。冻结 `grid_points={fmt_int(city['grid_points'])}`、`valid_anchors_provisional={fmt_int(city['valid_anchors_provisional'])}`、`{fmt_int(city['db_shards'])}` 个 DB 分片、分片总字节 `{fmt_int(city['shard_bytes'])} B`。冻结 grid 与 provisional anchors 只是规划字段，不是 extractor grid。

| 城市 | 父日志 | grid | provisional | read 硬上限 B | rchar 硬上限 B | output cap B |
|---|---:|---:|---:|---:|---:|---:|
| Las Vegas | 40 | {fmt_int(city['grid_points'])} | {fmt_int(city['valid_anchors_provisional'])} | {fmt_int(city['read_bytes_limit'])} | {fmt_int(city['rchar_limit'])} | {fmt_int(city['output_cap_bytes'])} |

逐父日志 `shard+map` 合计 `{fmt_int(total['shard_plus_map_bytes'])} B`；按既有六点 D0/V0 的中位比例 `1.35558785353449` 粗估物理读约 `{fmt_int(total['estimated_physical_read_bytes'])} B`。缓存和共享负载未覆盖，因此估算不是保证或门槛。

规划活动时间 `{fmt_int(total['active_extraction_planning_seconds'])} s`；加 40 次 30 秒最小双采样间隔和 40 次 60 秒冷却、且没有额外门禁等待时约 `{fmt_int(total['no_extra_gate_wait_seconds'])} s`（约 3 小时 22 分 56 秒）。逐父日志 `timeout+cooldown` 上界合计 `{fmt_int(total['timeout_plus_cooldown_upper_seconds'])} s`；再计每个父日志最多 1,800 秒门禁等待的完整上界为 `{fmt_int(total['full_gate_wait_timeout_cooldown_upper_seconds'])} s`。cutoff 会让未启动父日志保持 `NOT_STARTED`，因此不保证 40 个或任意更小数量全部完成。

## 3. 本地校验结果

- `validate_scaleout_bundle_v2` exit 0，状态 `{validation['status']}`。
- `validate_scaleout_batch_static_v1` exit 0，状态 `{static['status']}`。
- 校验器确认 40 个父日志字典序、revision 6、120 个上传文件、全部 ledger state 为 `NOT_STARTED`、每条 worker argv 与真实 driver 一致、`CUDA_VISIBLE_DEVICES=` 恰好一次且为空。
- 最长本机证据路径为 `{validation['longest_local_evidence_path']['length']}` 个字符，小于 240。
- 固定时间得到 cutoff `17:25+08:00`，policy expiry 比 `cutoff+3000 秒` 多 300 秒。

## 4. 时间与最晚结束证明

plan 固定：start `2026-11-03 17:30+08:00`、next-mainline `18:50+08:00`、local basis、expiry `18:20+08:00`。

driver 的真实启动 cutoff 为：

`min(17:30, 18:50 - 2880 s) - 300 s = 17:25:00+08:00`。

单父日志 worker SSH 本机上限为 3,000 秒。最后一个父日志若被启动，必严格早于 17:25，因此严格早于 18:15 返回；这早于 18:20 policy expiry，也早于 18:50 的另一主线时刻。时钟记录在 18:20 前仍未满 24 小时；未来每一步启动前仍须重新读取本机时间并由真实 `validate_plan` 复核。

## 5. 工程验收、deferred 投影、登记与释放顺序

- 四项硬门槛及放行条件不变：`load1 <= 24.0`、`MemAvailable >= 8 GiB`、I/O PSI `some avg60 <= 10.0`、`full avg60 <= 5.0`；真正放行要求连续两次 `some <= 2.0`、`full <= 1.0`。
- control-upload 与每个父日志在首次服务器写入或数据读取前最多等待 1,800 秒；一直不满足则 fail-closed。
- 每个父日志须满足 V0 正式工程验收，尤其必须有 targets，且 `records + formal_exclusions = extractor_grid`；extractor grid 从固定时间线按正式规则重算，不与冻结 `grid_points` 混用。
- 完整批次固定使用 `validate_full_batch_acceptance_v4.py`；验收 preparer 必须从固定 pre-run V0 ledger revision 6 直接投影 deferred 列表，不得从其他角色或旧 plan 继承。
- cutoff 前未启动的父日志保持 `NOT_STARTED`，下一批再跑；runner 非成功退出不得直接登记 batch-extract PASS 或 FAILED，须保留证据并由用户决定部分完成的登记方式。
- 已进入 `RUNNING` 的父日志若门禁或提取失败，则保留失败历史并转为 `FAILED_PRESERVED`，整批立即停止；不得静默重试或跳到下一父日志。
- 任一步失败、断线、超时、身份或 SHA 不符、状态不明均停止，保留证据和 hold；不重试、不清理、不自动重连、不放宽门槛。
- 成功收尾顺序固定为：本地验收 PASS → `record-result` → 确认条目和全部开关重新上锁 → 写 release record 并释放 hold。登记或上锁失败时不得释放 hold。

## 6. 占用、另一主线和 VPN 检查

未来 approval JSON 必须走没有另一主线运行的路径：`other_mainline_server_action_running_user_confirmed=false`，五项共存字段全部为 null。建议 occupancy window id 为 `v0b01-hold`。只有未来用户批准原文才能确认届时另一主线、窗口、VPN、本机唤醒和最短安静期事实；hold 不因时间到期自动释放。

VPN 检查方式与 d0b08 完全一致，固定引用 `D0B08_VPN_CHECK_METHOD_USER_VERBATIM_V2.md`（SHA-256 `{digest(VPN)}`）：每个动作 open 前对无参数 `rasdial` 单独申请 `require_escalated`；只有成功输出含 `NEWSLAB442` 才继续。失败时不 open、不启动 runner，等待用户手动连好并明确说“继续”后再检查。禁止自动重连、输入凭据、用 SSH/22 端口检查；运行中断线则 fail-closed，不续跑、不补跑、不重试。

本批只做 CPU 提取，不在 GPU 启动进程，不写另一主线部署目录、写域或数据根。不访问 B、mini、`data/h5`、`runtime`、GPU 或另一主线文件。

## 7. 固定 runner 命令（现在不得运行）

Control upload：

    & 'C:\\Users\\12254\\AppData\\Local\\Programs\\Python\\Python39\\python.exe' '-I' '-B' 'D:\\Codex\\Skillformer\\aris-handoff\\tools\\scaleout_batch_runner_v4.py' 'v0b01' 'control-upload'

Batch extract：

    & 'C:\\Users\\12254\\AppData\\Local\\Programs\\Python\\Python39\\python.exe' '-I' '-B' 'D:\\Codex\\Skillformer\\aris-handoff\\tools\\scaleout_batch_runner_v4.py' 'v0b01' 'batch-extract'

未来每个动作必须有单独 approval JSON；VPN 检查和 runner 命令分别提权并各写方法记录。runner 返回或提权被拒后先 close，再读证据。control-upload 工程验收并 `record-result PASS` 后才可进入 batch-extract。

Claude 对本批有限核对 PASS、真实条目另行全锁初始化且用户明确批准前，上述命令不得运行。本请求不授权任何 policy 写入、服务器连接、真实数据读取、GPU、K、A4、训练或其他父日志。
"""
    request_path = HERE / "V0B01_FULL_BATCH_EXECUTION_REQUEST_V1.md"
    write_new(request_path, request)

    init = {
        "schema": "skillformer_scaleout_batch_init_v1",
        "batch_id": "v0b01",
        "approved_role": "V0",
        "approved_plan_sha256": digest(BATCH / "bundle" / "plan.json"),
        "approved_upload_manifest_sha256": digest(BATCH / "control_upload_manifest.json"),
        "approved_runner_sha256": digest(TOOLS / "scaleout_batch_runner_v4.py"),
        "approved_driver_sha256": digest(TOOLS / "formal_scaleout_driver_v13.py"),
        "approved_ledger_v2_sha256": digest(TOOLS / "formal_extraction_ledger_v2.py"),
        "approved_gate_sha256": digest(TOOLS / "update_execution_policy_gate_v10.py"),
        "request_document_sha256": digest(request_path),
    }
    init_path = HERE / "V0B01_RUNTIME_POLICY_INIT_DRAFT_V1.json"
    with init_path.open("xb") as handle:
        handle.write((json.dumps(init, sort_keys=True, ensure_ascii=True,
                                 separators=(",", ":")) + "\n").encode("utf-8"))

    report = f"""# v0b01 本地准备报告 v1

日期：2026-11-03（Asia/Shanghai）  
合同：`SF-OBS-BOUNDARY-20261026-v1`  
结论：`LOCAL_BUNDLE_VALIDATED / D0_V0_ROLE_EQUIVALENCE_PASS / PENDING_CLAUDE_LIMITED_REVIEW / NOT_INITIALIZED / NOT_AUTHORIZED`。

## 1. full read1 PASS 登记

Claude 工程证据核对回复完整 SHA-256 为 `25987b4963f06b30afdeaf22c4328e743dc63dd931c80ceac08707b1e452f60e`，已归档为 trace188。结论 PASS；审查者 Claude Opus 5.5、Anthropic、cross-family，会话不是 fresh。该结论只覆盖 full read1 工程证据，不是科学结论，也不授权读取二、K、A4 或训练。唯一 non-blocking 是低负载下约17分钟的速度不代表未来。

## 2. V0 角色链路核对与范围

- 这是首个未使用的 V0 批次号：`v0b01`。
- D0/V0 正式路径等价核对 PASS，报告 SHA-256 `{digest(role_audit_path)}`；targets、control policy roles、per-record 预算、worker、receipt 和正式验收均采用同一路径。
- 最新 V0 ledger 为 revision6，SHA-256 `{digest(LEDGER)}`；从130个 `NOT_STARTED` 中取字典序前40个，全部位于 Las Vegas。
- control script `{fmt_int((BATCH / 'control_upload.sh').stat().st_size)} B < 1 MiB`，40个全部容纳；120个上传文件。

## 3. 规划量

- 冻结 grid/provisional=`{fmt_int(total['grid_points'])}/{fmt_int(total['valid_anchors_provisional'])}`；`{fmt_int(total['db_shards'])}` 分片。
- 分片总字节 `{fmt_int(total['shard_bytes'])} B`；逐父日志 shard+map 合计 `{fmt_int(total['shard_plus_map_bytes'])} B`。
- 物理读粗估 `{fmt_int(total['estimated_physical_read_bytes'])} B`；read/rchar/output 固定上限合计 `{fmt_int(total['read_bytes_limit'])}/{fmt_int(total['rchar_limit'])}/{fmt_int(total['output_cap_bytes'])} B`。
- 无额外门禁等待约 `{fmt_int(total['no_extra_gate_wait_seconds'])} s`。这些都是规划值，不保证40个完成，也不替代真实门禁和逐父日志上限。

## 4. 时间与校验

- plan：start `17:30+08:00`、next-mainline `18:50+08:00`、local basis、expiry `18:20+08:00`。
- driver cutoff `17:25+08:00`；最后实际启动 worker 在3,000秒本机上限下严格早于18:15返回，早于18:20 expiry和18:50下一主线时刻。
- t8c1102b SHA-256 `{digest(CLOCK)}`，本批 expiry 前未满24小时。
- verifier v2 / static checker 均 exit0；结果 SHA-256 `{digest(VALIDATION_RESULT)}` / `{digest(STATIC_RESULT)}`。
- 40条 worker/CUDA空值链、最新V0账本、字典序、120个上传文件、固定工具/公式和最长证据路径 `{validation['longest_local_evidence_path']['length']}<240` 均通过。

## 5. 请求、init 与边界

- plan/control/manifest SHA-256：`{digest(BATCH / 'bundle' / 'plan.json')}` / `{digest(BATCH / 'control_upload.sh')}` / `{digest(BATCH / 'control_upload_manifest.json')}`。
- 执行请求 SHA-256：`{digest(request_path)}`。
- 全锁 init 草案 SHA-256：`{digest(init_path)}`。
- 未来 approval 固定 running=false、五项共存字段为 null；VPN 沿用 d0b08 的无参数 `rasdial` fail-closed 规则。
- deferred 必须从 pre-run V0 revision6 投影；成功收尾必须先 record-result、确认全锁，再释放 `v0b01-hold`。
- 本轮没有初始化 `scaleout_batch_v0b01`、修改真实 policy、连接服务器、读取真实数据或使用 GPU。

本报告是本地工程准备记录，不是执行授权、数据验收或科学结论。Claude 有限核对 PASS 后，真实 init 和每个服务器动作仍须用户明确批准。
"""
    report_path = HERE / "V0B01_LOCAL_PREPARATION_REPORT_V1.md"
    write_new(report_path, report)

    manifest_files = [
        REQUEST_SPEC, CANONICAL_SPEC, BATCH / "bundle" / "plan.json",
        BATCH / "bundle" / "upload_list.json", BATCH / "control_upload_manifest.json",
        BATCH / "control_upload.sh", BATCHES / "batch_sources_v3.json",
        VALIDATION_SPEC, VALIDATION_RESULT, STATIC_RESULT, METRICS, role_audit_path,
        request_path, init_path, report_path, VPN, CLOCK, LEDGER,
        TOOLS / "prepare_scaleout_batch_v5.py", TOOLS / "validate_scaleout_bundle_v2.py",
        TOOLS / "validate_scaleout_batch_static_v1.py",
        TOOLS / "update_execution_policy_gate_v10.py", TOOLS / "scaleout_batch_runner_v4.py",
        TOOLS / "formal_scaleout_driver_v13.py", TOOLS / "formal_scaleout_remote_worker_v13.py",
        TOOLS / "formal_extraction_ledger_v2.py", ACCEPTANCE,
        HERE / "prepare_v0b01_local_artifacts_v1.py", Path(__file__).resolve(),
    ]
    manifest = {
        "schema": "skillformer_local_batch_review_input_manifest_v1",
        "batch_id": "v0b01",
        "status": "LOCAL_ONLY_UNAPPROVED_PENDING_CLAUDE_LIMITED_REVIEW",
        "files": [{"path": str(path.relative_to(HERE)) if path.is_relative_to(HERE)
                   else str(path), "sha256": digest(path)} for path in manifest_files],
        "required_checks": [
            "V0 and D0 use identical target-capable extraction, control and acceptance semantics",
            "parents are exactly the first 40 lexicographic NOT_STARTED entries in pinned V0 revision 6",
            "deferred parents are projected from the pinned pre-run V0 ledger",
            "successful closeout records result and verifies all switches locked before hold release",
            "running=false requires all five coexistence fields null",
            "the d0b08 no-argument rasdial fail-closed VPN method is preserved",
        ],
        "limitations": [
            "No real policy entry was initialized and no action was authorized.",
            "No VPN check, server connection, real-data read, GPU use or other-mainline access occurred.",
            "Planning estimates are not guarantees or thresholds; fixed hard limits remain unchanged.",
        ],
    }
    manifest_path = HERE / "V0B01_REVIEW_INPUT_MANIFEST_V1.json"
    with manifest_path.open("xb") as handle:
        handle.write((json.dumps(manifest, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))

    review = f"""# Claude cross-family limited review request：v0b01 第一批 V0 bundle

请只读复审 v0b01 的40-parent V0本地 bundle、D0/V0角色等价核对、执行请求和完全上锁的init草案。

- 输入清单：`V0B01_REVIEW_INPUT_MANIFEST_V1.json`
- 输入清单 SHA-256：`{digest(manifest_path)}`

请先逐项核对清单中 {len(manifest_files)} 个原件的 SHA，再给出 `PASS` 或 `BLOCK`，并分开 blocking/non-blocking。请记录审查者身份、模型家族和会话是否 fresh。

## 重点

1. 代码和40组生成物是否证明 V0 与 D0 在 targets、control roles、预算、worker、receipt 和 full-batch acceptance 上语义一致；任何差异均应 BLOCK，不得临时修改。
2. 批次号是否为首个未使用的 `v0b01`；父日志是否精确来自最新V0 ledger revision6 的 `NOT_STARTED` 字典序前40个，全部 Las Vegas、无重复。
3. 996,004B脚本是否小于1MiB并完整容纳40个父日志；request/canonical spec/plan/120个上传文件/manifest是否一致绑定。
4. 时间是否正确：start17:30、next18:50、local basis、cutoff17:25、expiry18:20；最后实际启动 worker 的3,000秒上限是否严格早于18:15返回，且时钟记录在运行上界内未满24小时。
5. verifier v2/static checker是否支持最新账本、字典序、全部NOT_STARTED、worker/extraction argv、公式/工具SHA、`CUDA_VISIBLE_DEVICES=`单一空值和最长路径232<240。
6. init是否精确绑定gate v10、runner v4、driver v13、ledger v2、plan、manifest和请求SHA，并保持完全上锁且尚未初始化。
7. deferred是否从pre-run V0 revision6投影；成功顺序是否为验收→record-result→确认全锁→release。
8. running=false五项共存字段null，以及d0b08无参数rasdial独立提权/fail-closed流程是否完整。
9. cutoff、FAILED_PRESERVED、部分完成和无重试/清理/门槛放宽的规则是否保持。

## 边界

这是本地生成物和执行前绑定的有限核对，不要求重审既有工具全部代码；但若生成物会让真实入口拒绝，必须 BLOCK。允许只读原件和重跑两个本地校验器；不得连接服务器、执行rasdial、读取DB/地图/mini/数组/排除文件/另一主线文件、使用GPU或修改真实policy。PASS仅覆盖local bundle/pre-execution binding，不是policy初始化、服务器动作、数据验收或科学结论。
"""
    review_path = HERE / "CLAUDE_V0B01_LIMITED_REVIEW_REQUEST_V1.md"
    write_new(review_path, review)
    print(json.dumps({
        "status": "LOCAL_REVIEW_PACKAGE_WRITTEN_NOT_AUTHORIZED",
        "request_sha256": digest(request_path),
        "init_sha256": digest(init_path),
        "report_sha256": digest(report_path),
        "manifest_sha256": digest(manifest_path),
        "review_request_sha256": digest(review_path),
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
