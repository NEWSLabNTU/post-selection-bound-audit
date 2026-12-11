# 通用共存时钟链本地交付 V1

2026-11-03；合同 SF-OBS-BOUNDARY-20261026-v1；第2级。状态：LOCAL_TEST_PASS / CLAUDE_REVIEW_PENDING。本报告不是服务器动作批准，也不是 Claude 已审 PASS。

## 交付与行为

新增三个入口，旧 gate v6 / runner v7 / preparer v4 及 evidence v1 原字节保留：

| 文件（aris-handoff/tools 下） | SHA-256 |
| --- | --- |
| update_scaleout_clock_gate_v7.py | 57d838a058f8da9c1601be32721778433779ae7f7b595acd2e54e856451ebee7 |
| scaleout_clock_runner_v8.py | 38c2c671e3b41dfab2fed7f470a9422dd46ff1cea993cc72b3346c7ea894c93a |
| prepare_reusable_clock_instance_v5.py | c64e5bb8d8e8d08cb436d7452847838ef19e5bee71b04559e8c5a0a48251dd91 |

审批使用与批次 gate v10 相同的五项：`coexistence_decision_path`、`coexistence_decision_sha256`、`coexistence_other_mainline_job_name`、`coexistence_user_decision_verbatim`、`coexistence_other_mainline_reply_sha256`。running=false 要求全部 null；running=true 交给固定 SHA `c51cd450bf5b1386b23bb060ef62d7f42a248addcd10a1c43615d5a25fee1d75` 的 evidence v1 `validate_approval_fields`。不绑定 T8、WK 或特定原文/回复 SHA。

实现说明：evidence v1 实际只读取决定 JSON，核对其 SHA、schema、任务名、用户原文和重复的回复 SHA；没有回复路径，不能自己打开回复文件。为完成本次“核验回复文件”的要求，preparer 把用户以后提供的决定 JSON 与回复原字节复制为实例目录的 `COEXISTENCE_DECISION_V1.json` / `OTHER_MAINLINE_REPLY_V1.md`，gate open 和 runner pre-SSH 在 v1 校验通过后再核验决定同目录固定回复文件的真实 SHA。没有增加第六个共存审批字段，也没有改 evidence v1。两个文件各限 1 MiB、普通文件且非符号链接。false 分支不读取这两个文件。

preparer 接受 `ENTRY`，可选的 `--coexistence-decision-json ABS_PATH --coexistence-decision-sha256 SHA --coexistence-reply-file ABS_PATH` 必须同时提供。未提供表示 false/null。生成 init 控制文件及 `CLOCK_APPROVAL_TEMPLATE_NOT_AUTHORIZED_V1.json`；模板仍是 NOT_REVIEWED、未填批准原文和 review SHA、hold/VPN/awake=false，不能直接 open。它不执行 init，也不修改 policy。WK 当前只有用户通知，本交付没有替用户创建 WK 共存授权或真实测时实例。

## 保持的执行约束

生产记录根仍为 `local_engineering_batch3/CLOCK_GENERIC_V1`。条目后缀仍限1–9字符；init/open/close/record-result 状态机和三项授权集合沿用固定 SHA 旧实现。runner v8 固定加载原通用 runner v6→v5→v4→v2；gate v7 固定加载原通用 gate v5→v4→v3→policy utility v8；仅重新绑定新入口/请求、共存校验及公开测试路由。

远端唯一命令仍 `/usr/bin/date -u +%s.%N`，transport / 时钟工具 / driver 公式原字节不变；单次 Popen、shell=false、原 SSH 参数、40秒本地超时、10秒 kill 等待、时钟工具10秒 RTT 上限、无重试/重连/清理均未改。时钟记录仍为7字段，派生公式仅在 SUMMARY。返回后先 close 再读证据，结果登记仍用原门禁。新请求为 `REUSABLE_SERVER_CLOCK_MEASUREMENT_REQUEST_V4_DRAFT.md`，SHA `e122ee072afc9ca4f80b59a70690647756462289678e2baf5fdae945446aefe0`，是未授权草案。

测试路由：三个入口新增 `--test-records-base`，只能在工作区 test-evidence 内且目录名为 CLOCK_GENERIC_V1；gate/runner 禁止配合真实 policy 路径使用。runner 新增公开 `--policy` 参数，默认仍原 policy。因此 harness 无须修改 POLICY/RECORD/argv/校验函数等内部对象；生产默认根不变。该路由没有改变服务器动作或授权开关。

## 已实际执行的测试

实际运行 `run_tests_v1.ps1`，Windows CPython 3.9.13 `-I -B`，exit 0。每例真实 preparer CLI 生成控制和模板，真实 gate CLI 在真实 policy 的只读快照副本上 init/open；真实 runner.main 使用公开 CLI 参数直到实际 SSH Popen。唯一替换是 SSH Popen。合成 date 输出为秒加9位纳秒、一个 LF 的 bytes；未替换时钟解析、公式、运行时校验或 policy 状态机。两份正例决定使用不同的任意任务名，证明无 T8/WK 硬编码。

| 用例 | gate / runner | SSH Popen |
| --- | --- | --- |
| false，五项全 null | open 成功 / exit0 | 1 |
| true，合成通用决定（两份不同任务名） | open 成功 / exit0，各1次 | 各1 |
| false，夹带字段 | 两处 exit2 | 0 |
| true，五项全 null | 两处 exit2 | 0 |
| 决定 JSON SHA 错误 | 两处 exit2 | 0 |
| 任务名与 JSON 不同 | 两处 exit2 | 0 |
| 实际回复文件篡改 | 两处 exit2 | 0 |
| 合成 SSH 超时 | runner exit2，close 后登记 FAILED | 1；communicate 为40/10秒 |

5组反例先验证 gate 拒绝且副本 policy 未变、attempt 不存在；然后在合法 open 副本的另一份副本中注入同样坏审批，验证 runner 拒绝且 Popen=0，最后对原 open 副本 close。正例和超时均先 close，再检查证据并经真实 gate record-result；再次 open 已消耗条目均 exit2。测试中的验收及 review 文件明示 SYNTHETIC，不代表 Claude 或独立复审。

证据全部原样保留在 `D:\Codex\Skillformer\test-evidence\CG1_b95354f9cb_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`。`TEST_RESULT.json` SHA `ad155c2e6cd9ebdeb45bc35cf896fb7678c249729fd1b696914a19a676be769d`；`COMMANDS.json` SHA `066d071fc51de80756e2857a439a00de34b9240c122c63f7733bb192017d489f`。测试根109字符，生产根108字符；实际最长记录路径186<240。9组全部符合预期，旧版本 SHA 核对不变。

没有对真实 policy 全局 SHA 作前后不变断言，避免另一主线合法写入引发误报；证据记录本次只读快照 SHA，所有 gate 命令均显式指定副本，runner 仅接受测试副本参数。本轮不连接服务器、不运行 rasdial/SSH，不读真实数据、数组、排除文件或 DB、不用 GPU、不写真实 policy、不 init/open 真实条目，也不改合同/预注册/AMENDMENT/K规则。生产 CLOCK_GENERIC_V1 未用于测试，证据没有移动或清理。

## 复审状态

已生成同目录 `CLAUDE_DELIVERY_REVIEW_REQUEST_V1.md` 和逐文件大小/SHA manifest。待 Claude 检查原件并复跑真实入口。请求要求回复记录审查者身份、实际模型/家族、是否 fresh、blocking/non-blocking。当前没有新 Claude 回复；本地通过不构成复审通过或测时授权。未来实际共存决定、回复、执行批准和占用安排仍须单独明确。
