VERDICT: BLOCK（G3：1 个 blocking）｜G1 PASS（等待用户决定是否采纳）｜G2 PASS（本地准备）

预注册 K 写入批准包另行复审，结论 PASS，见 `PREREG_APPROVAL_V1/CLAUDE_K_WRITE_PACKAGE_REVIEW_RESPONSE_V1.md`。本回复不授权任何服务器动作。

## 实际复跑（Python 3.9.13，`-I -B`）

- manifest 中 50 个文件的 SHA 全部相符；真实预注册 `d54aee7d…` 和真实 policy `410f3886…` 前后不变。
- 五个测试套件都是 exit 0：v1 门禁 7 项、v2 分阶段 6 项、动作链 4 项、汇总（`SYNTHETIC_AGGREGATE_PASS`）、K 写入包。

## G1：PASS

- v2 从 v1 导入 `_validate_stage` 等函数，v1 文件不改。原有校验全部保留：只用 D0/V0，K 必须 FROZEN，U 规则（≥20，能被 20 整除，20 次验证），授权与执行边界常量，codec-1 必须 400 epochs。
- native 阶段必须满足：
  - 对第一阶段 plan、producer request、completion 都按 SHA 校验字节；
  - 用 `validate_plan` 重验前一阶段；
  - data_scope、k_freeze、u_rule、预注册四项继承后完全相等；
  - completion 的字段与 `formal_training_run_v4.accept_candidate` 实际产生的 receipt 逐项对得上，包括 schema、status、`parent_supervision`、`child_exit_code`、`attempt_id`、`request_sha256`、`checkpoint_sha256`、`provenance_sha256`；
  - 两个 native 任务的 `codec_reference_sha256` 都等于 checkpoint SHA。
- `a4_remote_stage_v3` 在 v2 基础上更严：模块闭包必须完全相等，`check_codec` 逐项核对 provenance（数据、代码、模型源、训练请求、seed 1、400 epochs、D0 归一化、V0 选模），并禁止复用历史 codec。原先显式的“codec-1 必须 400 epochs”检查，已由 v2 门禁加 `check_request` 覆盖。
- GPU：device 仅允许 `cpu` 或 `cuda:0`（`formal_training_boundary_v4:85`）。为 `cuda:0` 时，先调用原 `gpu_idle_check`，忙就 exit 3；worker 载入后的复查保留。
- 采纳 v2 会改变门禁语义，需要用户决定。

## G3：BLOCK

**B1. 超时层级反了：外层先于内层监督器杀进程，导致训练子进程变成孤儿。**

- 远端 `run_task` 调用 `transport_once(timeout=action_seconds + 5)`。但 `transport_once` 等待的时长是 `deadline − now − 5`（`a4_action_wire_v1.py`），所以外层实际在 `action_seconds` 到点时就 SIGKILL 掉 `a4_remote_stage_v3`。
- 内层 deadline 是 `stage 的 run() 开始时刻 + limits.seconds`，而 `limits.seconds == action_seconds`（`a4_action_common_v1.py:220`）。stage 的计时起点晚于外层（中间隔着 Python 启动、spec pin、import），所以**外层一定先触发**。
- 原 `bounded_call` 用 spawn 启动非 daemon 子进程，到 deadline 时先 terminate、再 kill。父进程一旦被外层 SIGKILL，这套清理就不会执行：训练 worker 失去监督，继续占用 GPU，要等到它自己下一次 `check()` 才退出；如果它正在写 candidate，还会在远端结果封套生成之后继续写入 `training/` 目录。
- 本地这一层也有同类问题：runner 的余量是固定的 `GATE_OVERHEAD_SECONDS=60`（实际 55 s），要覆盖 SSH 建连、远端门禁和最多 `return_bytes` 的 base64 回传。codec-1 产物上限建议 16 MiB，base64 后约 22 MB；通过 VPN 回传可能超过 55 s。超过后，一次已经成功的训练会被本地 kill，记为失败，而证据只留在服务器上。

**修复要求（只修一轮）：**
1. 严格递增：内层任务 deadline + `bounded_call` 清理余量 < 远端外层超时 < 本地超时。每层的余量写成显式常数或公式，并核对 `transport_once` 里减 5 的那一步。
2. 远端外层超时时杀掉整个进程组（`start_new_session=True` 加 `killpg`），覆盖 spawn 出来的孙进程。
3. 本地余量按 `return_bytes` 计算（base64 膨胀，乘以保守吞吐），或者由 plan 显式给出，并设下限校验。
4. 测试：
   - 断言三层超时的顺序；
   - 用合成的慢 worker 证明内层先超时，记录为内层的 time budget 失败，并且没有残留子进程；
   - 合成大回传时，本地不会提前 kill。

除 B1 外，G3 其余部分核对通过：
- 只在 `WORK=/mnt/disk1/thsxw/skillformer_obs_boundary_v1` 下、名为 `a4_*` 的唯一根内写入，不碰另一主线；
- 使用本线的 `sf_server_cu128` 环境；
- 写文件用 `xb` 独占创建，回读校验 SHA；
- 复用已 pin 的 SSH transport（`first_d0_server_request_runner_v3`），`shell=False`，只发起一次；
- 先写 `METHOD.json`，再按 close-first 流程处理；
- 不重试，不清理；
- runner 遇到真实 policy 时只用真实 `Popen`，遇到 policy 副本时只用注入的 `Popen`；
- task 动作要求 `output_dir == root/training`，并依赖 upload 和 aggregate 两个前驱都 PASS。

## G2：PASS（本地准备）

- D0：174 个父日志 / 60,830 条，V0：133 个 / 78,437 条，与账本一致；数组字节一个不复制，只建硬链接。
- 远端 `precheck_role_sources` 在建任何链接之前完成以下检查：投影后的账本链逐版本核对路径和 SHA；终态回执必须为 `ENGINEERING_ACCEPTED`；源目录必须在 `WORK/runs` 下且是本角色的目录；manifest 和排除文件的路径名固定；源与目标位于同一文件系统。
- 需要用户知道的一点：账本中前驱路径是 Windows 路径，所以 Codex 重写成 Linux 路径并重新计算了 SHA，finalizer 验证的是这条投影链。投影索引逐文件保存了原 SHA 和投影 SHA 的对应关系，证据文件本身按原字节携带。我认为这样可以追溯，但这是新增的一层信任，应在汇总批准文本中写明。

## Non-blocking

1. 空间和 inode 余量目前只是估算（D0 约 33.5 MB / 892 个 inode，V0 约 21.4 MB / 695 个），实际余量要在获批动作中确认。
2. G3 的 `MAX_TASK_SECONDS=24h` 只是编译上限，每个动作仍须由用户给出自己的时限。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family，会话不是 fresh。本次只读文件和复跑测试，没有连接服务器，没有修改任何真实文件。
