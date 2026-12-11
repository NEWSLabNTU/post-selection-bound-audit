# 派发 CL977：盲终拟合真实运行的 W0–W2（241 部署核对、真实时刻参数的替身演练与显存峰值、三份真实绑定与无标签预检）

Tier 2 - W1 在 241 的 GPU 0 上脱离终端跑一次替身拟合，约 3 小时后才出回执；写错的代价是占卡数小时或放行单填错绑定摘要，不碰真值；恢复途径：W0–W2 都可重做。本件不放行真实运行、任何真值读取、封存或访问日志追加。[N01]
Action: run
写于 2026-12-06 01:25，会话「留出线7b」。收件方：交付了 `T5\cl965_heldout7b_apply_entry\exec2\REPORT_CL965_STAGE2_CAP_CHECK.md` 的执行会话 [C01]。依据：负责人 01:21 的消息 [C19]；走查表 [C02]、放行单 [C03]、统筹复核 [C04]。交付发给「留出线7b」。[N01]

## 0 为什么做

放行单第 2 节的三个绑定摘要要由 W2 产生，负责人签填好的那一版 [C03]。W1 补的是已有演练只用 60 / 60 秒槽长这一处 [C05][C06]。统筹建议把 W5 的“等 GPU 空闲”改成显存门槛，门槛要以 W1 在绑定卡上的实测峰值为依据 [C04]；这一条待负责人定，本件只负责测。[N01]

## 1 步骤（次序：W0 → 启动 W1 → W1 等发布槽期间做 W2 → 收 W1 回执与显存记录 → 报告）

1. W0 部署：把冻结包 `deploy_cl449_v5.tar` [C07] 展开到 241 新目录 `/home/thsxw/cl131/cl449_blindfit/code_v5`，用冻结清单 `SHA256SUMS_deploy_v5.txt` [C08] 逐项核对 48 项，并在该目录上用 `cl449.codefiles.manifest` 算可执行清单摘要，与冻结记录第 6 行的值比 [C09]；期望值由脚本从这两份原件读出，不手抄。[C20][N02]
2. W1 替身演练（只跑 20261006 一个系统）：
   - 绑定用冻结包里的 `tests/make_binding.py` 的 standin 模式，族 A、种子 1，时刻参数 10800 1800 28800 [C10][C06]；运行根 `/home/thsxw/cl131/cl977_w1/s20261006`，不用规范根。[N02]
   - 用冻结的启动包装 `launch/blindfit_launch.sh` 启动 [C11]，参照你在 CL965 R1 的启动脚本 [C12]（它用的是 60 / 60 秒）。[N02]
   - 显存记录：另起一个低优先级采样脚本，从 worker 进程出现到退出，每 2 秒以内采一次 `nvidia-smi --query-compute-apps=pid,used_memory` 中该 worker 的值，写成 CSV；同时每次记 GPU 0 的 `memory.total`、`memory.used`，以及 worker 的 `/proc/<pid>/status` 中的 VmHWM。worker 在拟合完成后会睡到发布槽，这段也要采。[C21][N02]
   - 记录 241 上是否有 `nvidia-cuda-mps-server` 进程，以及它对应的卡；只看不碰。[N02]
3. W2 三份真实绑定与无标签预检：
   - 用冻结包里 `tests/make_binding.py` 的 real 模式为三个系统各写一份绑定 [C13]；放行文件路径填 `/home/thsxw/cl131/cl449_blindfit/release/s<系统>.json`，时刻参数 10800 1800 28800；绑定写到 `/home/thsxw/cl131/cl449_blindfit/bindings/`，并拷回本机交付目录。该工具在 real 模式下已核各输入摘要、解锁摘要与 `realbind` 固定身份 [C14]。[C22][N02]
   - 预检脚本（你自己写）再核三件：每份解锁文件所指的登记文件摘要等于 9bc95cf8…（期望值由脚本从规格第 112 行读出）[C15]；dev H5 只取 `os.stat`（大小、修改时刻），不打开、不算摘要；缓存头里记的 H5 摘要字段等于 `realbind` 的固定值 [C16]。[C23][N02]
   - 不写放行文件，不建规范根 `real_fit/s<系统>`。[N02]

## 2 验收性质（写进验收计划，摘要在第一次运行前记下）

- P1 部署字节与冻结包相同：48 项摘要全对，可执行清单摘要等于冻结记录。应失败的情形：在副本里改一个文件的一个字节 [C24]。[N03]
- P2 W1 回执合规：状态 SUCCESS，回执里的绑定摘要等于替身绑定文件的摘要，`h5_sha256` 为空，`receipt_utc` 落在启动时刻 + 10800 + k × 1800 的网格上。应失败的情形：回执副本里的绑定摘要改一位 [C25]。[N03]
- P3 槽长不改数值：W1 交接物的数值数组与你 CL965 R1 的 20261006 替身交接物（同代码、族 A、种子 1）逐字节相同；两份交接物摘要若不同，列出不同的字段，只许绑定身份与时刻类元数据不同。应失败的情形：比较器对一个改过一个数的数组副本 [C26]。只为这一项，可以打开这两份替身封存物。[N03]
- P4 显存记录可信：采样只计 worker 进程本身的占用。应失败的情形：对一个不在 GPU 上的进程号采样，必须报“无记录”而不是 0 或别人的占用 [C27]。[N03]
- P5 三份真实绑定合规：make_binding real 模式退出码 0 并打印摘要；`realbind.real_binding_ok` 为真。应失败的情形：把一份绑定副本的解锁摘要换成另一系统的，必须为假 [C28]。[N03]
- P6 预检不碰真值且能拒绝：预检对 H5 只调 `os.stat`；登记文件摘要不符时拒绝。应失败的情形：给预检一个登记摘要改过一位的期望值 [C29]。[N03]

## 3 约束

1. 不读真值：不打开、不读取、不哈希 dev H5；不调 `check_split`；不构造 `H5Truth` 或 `RealTruth`；不以 real 模式启动 supervisor；不写放行文件；不追加任何访问日志。[N04]
2. 冻结字节不改：部署包、`cl449` 代码、`make_binding.py`、启动包装。make_binding 把 GPU 固定为 0 [C17]，所以 W1 与真实绑定都在 GPU 0；不改这一点。[N04]
3. 只动自己的进程；不碰别人的进程与 MPS 服务；W1 走包装里已有的 nice 19 与 ionice [C11]；采样脚本也用 nice 19。[N04]
4. W1 若因显存不足等原因不是 SUCCESS：这是替身，不花读取；报出回执状态与采样记录，不重试改参数，停下报告。[N04]
5. SSH 经包装器 [C18]，只连 241，每次先执行 `nvidia-smi` 与 `free -g`。[N04]
6. 为了让某项性质通过去改判据或冻结文件，不允许；看不懂或两处原文相抵，停下问。工程问题在本节约束内自行解决，记进报告。[N04]

交付放在 `T5\cl977_heldout7b_blindfit_w0_w2\exec\`：报告（中文，最前面写三个绑定摘要、W1 回执状态与 `receipt_utc`、GPU 0 上 worker 的显存峰值及其时刻、睡到发布槽期间的占用、卡的总显存、MPS 情况）、三份绑定文件、预检与采样脚本及输出、验收计划及其摘要、前提清单。报告带声明块并过提交检查，交付后停下。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同 CL965 派发
```access
READ   | pc  | T5\cl977_heldout7b_blindfit_w0_w2\*
READ   | pc  | T5\cl972_heldout7b_blindfit_prelaunch\*
READ   | pc  | T5\cl973_keyan3_check_cl972_blindfit\*
READ   | pc  | T5\cl449_heldout_blind_fit_entry\deploy\*
READ   | pc  | T5\cl449_heldout_blind_fit_entry\code\launch\*
READ   | pc  | T5\cl449_heldout_blind_fit_entry\code\tests\make_binding.py
READ   | pc  | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md
READ   | pc  | T5\cl468_cl449_v5_freeze\GATE_CL449_V5_CODE_FREEZE.md
READ   | pc  | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md
READ   | pc  | T5\cl965_heldout7b_apply_entry\exec\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl977_heldout7b_blindfit_w0_w2\exec\*
READ   | 241 | /home/thsxw
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env
WRITE  | 241 | /home/thsxw/cl131/cl449_blindfit/code_v5
WRITE  | 241 | /home/thsxw/cl131/cl449_blindfit/bindings
WRITE  | 241 | /home/thsxw/cl131/cl977_w1
```

```claims
C01 | sha | T5\cl965_heldout7b_apply_entry\exec2\REPORT_CL965_STAGE2_CAP_CHECK.md | 28cf153db5b5b92887ec62e9c2761bcd82453e520ae7f08320d5f2418c7bcac2
C02 | sha | T5\cl972_heldout7b_blindfit_prelaunch\WALK_BLINDFIT_REAL_20261206.md | 200112f106447da9cd97dbf7010fd5d0c13fbc1ff752a3fea62bbc1eb87b31f6
C03 | sha | T5\cl972_heldout7b_blindfit_prelaunch\RELEASE_SHEET_BLINDFIT_REAL_UNSIGNED.md | 2be68458a108569f45f66610d9dfcc573b8ab7b9c1b38f5872676cdd3ac34e01
C04 | sha | T5\cl973_keyan3_check_cl972_blindfit\CHECK_CL973_CL972_BLINDFIT.md | dd7b433eddf527db2d3329b1c24e6c957a500aade1c087427f5416d24e867b89
C05 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 53 | contains "三个系统各两次，真实无标签输入 + 替身标签，时刻 60 s / 60 s"
C06 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 70 | contains "`publish_delay_s` 10,800、`publish_period_s` 1,800、`max_runtime_s` 28,800"
C07 | sha | T5\cl449_heldout_blind_fit_entry\deploy\deploy_cl449_v5.tar | 52553eaa91a64e4eb1689e73c222f79c93073ec626e86b4ae7c00e9927d1630b
C08 | sha | T5\cl449_heldout_blind_fit_entry\deploy\SHA256SUMS_deploy_v5.txt | 31888eb570594bf376841b730183bf4846e6bf98f2c1b1770fcd5a822e9e6565
C09 | line | T5\cl468_cl449_v5_freeze\GATE_CL449_V5_CODE_FREEZE.md | 6 | contains "8bc12a071cfb9083279758c8e36c1e683a6b35cdc5700e327380e37dc65ec1b2"
C10 | line | T5\cl449_heldout_blind_fit_entry\code\tests\make_binding.py | 3 | contains "standin FAMILY LABEL_SEED DELAY_S PERIOD_S MAX_RUNTIME_S"
C11 | sha | T5\cl449_heldout_blind_fit_entry\code\launch\blindfit_launch.sh | e0107b32b508696d4bbf84fa35b68c45d9548a0900c0a6ca5288a3f9ffda7ed1
C12 | sha | T5\cl965_heldout7b_apply_entry\exec\launch_r1.sh | ea52c5e1a386853f649f9c02acbcd31e74d591b3e4aeefa810343f5bf4a58e86
C13 | line | T5\cl449_heldout_blind_fit_entry\code\tests\make_binding.py | 4 | contains "real RELEASE_PATH DELAY_S PERIOD_S MAX_RUNTIME_S"
C14 | line | T5\cl449_heldout_blind_fit_entry\code\tests\make_binding.py | 106 | contains "need(realbind.real_binding_ok(b, b['run_root']), 'real binding against cl449.realbind')"
C15 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 112 | contains "9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd"
C16 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 18 | contains "ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa"
C17 | line | T5\cl449_heldout_blind_fit_entry\code\tests\make_binding.py | 86 | contains "'device': 'cuda:0'"
C18 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C19 | sha | T5\cl977_heldout7b_blindfit_w0_w2\OWNER_MESSAGE_2026-12-06_0121.txt | 0990d58fc547c2abbcd1748adfee8d257e86693b68338ca034085df7ae1f5c8a
C20 | plan | CL977.P1
C21 | plan | CL977.P4
C22 | plan | CL977.P5
C23 | plan | CL977.P6
C24 | plan | CL977.P1-fail
C25 | plan | CL977.P2-fail
C26 | plan | CL977.P3-fail
C27 | plan | CL977.P4-fail
C28 | plan | CL977.P5-fail
C29 | plan | CL977.P6-fail
N01 | nocode | 派发的范围、依据与交付要求
N02 | nocode | 步骤安排；期望值由执行方脚本从所绑原件读出
N03 | nocode | 验收性质与应失败情形，由执行方写进验收计划
N04 | nocode | 约束
```
