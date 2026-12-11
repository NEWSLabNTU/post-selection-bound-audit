# WALK_BLINDFIT_REAL_20261206：盲终拟合真实运行的逐步走查（冻结拟合入口 v5，241）

Tier 3 - 写错的代价是某一步在真值阶段之后失败、白花一次 dev 读取，或封存物不可用；恢复途径：真值阶段之前的失败都是 REFUSED、不花读取；之后的失败按 11-21 00:49 裁定重启并计数。
Action: none
写于 2026-12-06 01:01，会话「留出线7b」。走查对象是要真正运行的流程：启动包装 `blindfit_launch.sh` [C01]、`supervisor.py` [C02]、`worker.py` [C03]，冻结于 v5（部署包 52553eaa…，可执行清单 8bc12a07…）[C04][C05]；规格 v0.2 第 5、7、9 节 [C06]。我读了包装全文、supervisor 的说明与 239–363 行、worker 的 189–262、288–391 行、realbind 全文、receipt 说明与 build 开头、pdiff 的说明行；没有打开 `cl449/truth.py`（名字含 truth，按纪律不开）。[N01]

## 1 次序与进程布局

先做 W0–W3（一次），再按 20261006、20261007、20261008 的次序每个系统做一遍 W4–W15，上一个系统的回执与访问记录结果条写完才启动下一个；最后 W16。顺序串行与演练一致：CL449 演练与 CL965 R1 都是在一块 GPU 上顺序跑三个系统 [C07][C08]。并行没有演练过，不采用。[N02]

## 2 走查表

| 步 | 在哪个进程、哪一行 | 输入（是否冻结） | 留给下一步的状态 | 这里会失败的情形 | 失败的代价与处置 | 演练对应 |
|---|---|---|---|---|---|---|
| W0 前提与部署 | 执行方，241 shell | P1 的证据（Wayformer 06 那条线最新交付或把关记录写明打分结束、访问日志的最后一条已写）；统筹确认没有别的线在写 dev 访问日志；部署包 52553eaa…（冻结）| 新目录 `/home/thsxw/cl131/cl449_blindfit/code_v5`，38 个可执行文件摘要等于冻结清单 | 摘要不符；前提不满足 | 不启动，未花任何东西 | CL965 R1 在 241 新目录部署，48 项实测摘要符合冻结清单 [C08] |
| W1 替身时刻演练 | 执行方经包装启动，一个系统，替身绑定，丢弃根 | 真实无标签输入、合成标签、真实时刻参数 10,800 / 1,800 / 28,800 秒 [C09] | 一张替身回执；丢弃根里的封存物不打开 | 回执不是 SUCCESS，或发布槽、封存步骤与期望不同 | 停下报告；没有真值 | 本步就是补演练：已有演练用 60 / 60 秒 [C07] |
| W2 三份真实绑定与无标签预检 | 执行方脚本，241 | 规范根按系统 [C10]；`realbind` 固定身份 [C11]；运行环境取 CL965 R1 所用环境；放行文件路径写进绑定 | 三份绑定文件及其摘要；预检记录 | 预检复现 supervisor 的校验（`realbind.real_binding_ok`、代码清单、六个输入文件摘要），另核解锁文件摘要、登记文件 9bc95cf8… 存在且摘要相符、H5 只看大小与时间不读字节、torch/CUDA/numpy 版本与 GPU 名称 | 不符即改绑定后重做；未花任何东西 | 新增的执行方工具；预检不启动 worker、不打开 H5 |
| W3 放行 | 负责人签放行单；执行方按签署文本写三个放行文件 | 三个绑定摘要（放行单上的占位由 W2 填） | 放行文件，字段与 worker 核对的一致 [C12] | 放行字段写错 | worker 在构造任何读取器之前拒绝，记 REFUSED [C12][C13]；改正后重写放行文件，绑定不变则无须重签 | 放行缺失时拒绝且读取器、check_split、H5Truth 都未被调用，有单元测试 [C14] |
| W4 访问记录意向条 | 执行方，PC 上的访问日志（受保护文件，归日志权限方追加）| 规格第 7 节的记账规则 [C15][C16] | 追加前的摘要与末条编号、追加后的摘要 | 另一条线同时在写 | P1 与统筹确认排除；仍撞号则停下，不启动 | CL286、CL259/CL290 先例 [C15] |
| W5 机器检查 | 执行方，241 | `nvidia-smi`、`free -g`、`df -h /home` | 记录 | 绑定里的 GPU 上有别的计算进程 | 等到空闲再启动；未花 | — |
| W6 启动 | 包装，`blindfit_launch.sh:12–16` [C01] | 代码根、绑定、规范根、启动号、系统号 | supervisor 脱离终端，nice 19、ionice c2 n7，三路流指向 /dev/null | 参数或环境不符 | 包装只打印 refused，supervisor 没起，未花 | CL449 演练经包装 [C17]；CL965 R1 [C08] |
| W7 尝试标记 | supervisor 第 1 步 [C18] | 规范根 | `public/LAUNCH_ID` 目录（每次启动都留下，供计数） | 启动号重复 | 退出，什么也不写 | 演练 |
| W8–W9 校验、代码身份、锁、恢复、输入摘要 | supervisor 第 2–6 步 [C02] | 绑定只读一次 | 系统锁由 worker 继承；残留被不读删除 | 绑定、代码、输入不符；已有 SUCCESS；回执不可判读；删残留失败 | REFUSED，立即发布，未构造读取器 [C13]；修好后新启动号重启 | 演练与夹具 |
| W10 起 worker | supervisor 第 7 步，`supervisor.py:301–302` [C19] | 干净环境：HOME、TMPDIR 在私有区，CUDA 设备、线程数、PYTHONHASHSEED=0 取自绑定 [C20] | 子进程只继承记录管道、绑定描述符、锁 | — | — | 演练 |
| W11 worker 准备阶段 | `worker.py:201–246` [C03] | 无标签输入、运行环境 | 无标签数据在内存 | 绑定摘要、代码表、放行、无标签输入、版本或 GPU 名称不符 | 退出码 2，REFUSED，未花 [C21] | 演练（放行检查除外，见 W3） |
| W12 真值阶段 | `worker.py:247–261`：读解锁并核摘要，check_split，核 H5 字节摘要，构造读取器 [C22][C23][C24] | 解锁 [C25]、登记 9bc95cf8…、H5 ab698b23… | 读取器打开；每窗一次 get，共 2,915 个 [C26] | 解锁或登记摘要不符、H5 摘要不符、读取或数值停止 | 从这一行起任何停止都记 FAILED [C22]，按一次读取记账；重启按第 3 节 | 真实读取器在 241 上用合成 H5 跑过单元测试 [C27]；生产次序里没走过（须读真值），见第 4 节 |
| W13 拟合、P_diff、写交接物 | `worker.py:288–352`：P_diff 单次拟合 [C28]，3,000 次更新 [C29]；交接物写进无名文件，到发布槽才链接成 `HANDOFF.bin` [C30] | 内存中的 E、J | 私有 pending 目录里的交接物；一条定长记录 | 数值停止、被杀 | FAILED，pending 被不读删除 | 演练（60 秒槽，W1 补真实槽长） |
| W14 supervisor 提交 | `supervisor.py:310–363`：超时只杀自己的子进程 [C31]；FAILED 先不读删除 pending [C32]；SUCCESS 写 SEAL.json、链接回执、pending 改名为 sealed 并改 000 [C33][C34][C35] | worker 的记录 | `public/LAUNCH_ID/RECEIPT.json`；`sealed/s<系统>` | 提交前或改名前被杀 | 回执已提交的 SUCCESS 是定案，封存物若留在 private，在锁下改名、不读内容 [C36]；回执未提交则下次启动不读删除残留，按第 3 节计数 | 夹具 |
| W15 读回执、写结果条 | 执行方只读公开回执 | 回执 | 访问记录结果条（状态、发布槽时刻、交接物摘要） | — | — | — |
| W16 推送 | 执行方，按既有推送流程 | 三张回执、三份 SEAL 与交接物摘要、三份放行文件、三份绑定 | 外部时间戳 | 推送失败 | 重推；封存物不动 | 已有推送流程 |

## 3 失败与中断（照引，不另立规则）

- 读取标签之前停止（REFUSED，或包装拒绝）：规格 O4 情形 (a)，重试即第一次真实拟合 [C37]；入口在真值阶段之前的停止都是 REFUSED [C21]。[N02]
- 读过标签、封存之前停止（FAILED，或回执未提交）：负责人 11-21 00:49 第 2 条，允许重启、不设上限，五个条件照原文 [C38]。P_diff 训练中断：同种子从第 0 步重来，论文须附披露 [C39]。由于入口对外不分阶段，FAILED 一律按读过标签处理。[N02]
- 封存成功之后：O4 情形 (d)，重用该封存物，不为核对而重跑 [C40]。[N02]
- 前一个系统已封存时，后一个系统任何停止都不影响前者：三个系统的规范根与锁各自独立 [C10][C18]。[N02]

## 4 没有在生产次序里走过的一段

W12 的“放行通过 → 解锁 → check_split → H5 摘要 → 真实读取器”这一段只能在真值阶段走，生产次序里没有走过；各函数分别有单元测试 [C14][C27]。我的决定：不因此挡启动。理由是这一段失败的代价是一次 FAILED、按 00:49 裁定重启并计数，不会结束登记的读取；能在无标签条件下核的前提（解锁摘要、登记摘要、H5 大小与时间、放行字段）都放进 W2 预检。这一行请跨家族终审重点看。[N02]

```claims
C01 | sha | T5\cl449_heldout_blind_fit_entry\code\launch\blindfit_launch.sh | e0107b32b508696d4bbf84fa35b68c45d9548a0900c0a6ca5288a3f9ffda7ed1
C02 | sha | T5\cl449_heldout_blind_fit_entry\code\cl449\supervisor.py | a5378a53e65a32209589e6c06780ee39b1816bc81e1f167cf59dd3ebd8caf8d8
C03 | sha | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 303d534dd38a5407ccb8ccbfbb82c4d471b78e76dbb42bdb6644acd356205522
C04 | line | T5\cl468_cl449_v5_freeze\GATE_CL449_V5_CODE_FREEZE.md | 5 | contains "52553eaa91a64e4eb1689e73c222f79c93073ec626e86b4ae7c00e9927d1630b"
C05 | line | T5\cl468_cl449_v5_freeze\GATE_CL449_V5_CODE_FREEZE.md | 6 | contains "8bc12a071cfb9083279758c8e36c1e683a6b35cdc5700e327380e37dc65ec1b2"
C06 | sha | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 032201e7e82d70e27cc6e5dc94ecb1335199d2fc0821520760307448984eb252
C07 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 53 | contains "三个系统各两次，真实无标签输入 + 替身标签，时刻 60 s / 60 s"
C08 | line | T5\cl965_heldout7b_apply_entry\exec\REPORT_CL965.md | 12 | contains "48 项实测摘要全部符合冻结清单"
C09 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 70 | contains "`max_runtime_s` 28,800"
C10 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 44 | contains "run_root != CANONICAL_ROOT % s"
C11 | sha | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | f1a19dae52fc1de39ba1ae9d789bf1ed446cb6590cfb5148fbc5938c8812b9d9
C12 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 197 | contains "rel.get('phrase') == 'RELEASE-CL449-BLIND-FIT:%d:%s' % (system, bsha)"
C13 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\supervisor.py | 22 | contains "REFUSED (no truth reader was"
C14 | line | T5\cl449_heldout_blind_fit_entry\code\tests\test_cl449_supp02.py | 316 | contains "def test_release_gate_before_truth"
C15 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 116 | contains "Account for each actual truth access, including interrupted accesses"
C16 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 118 | contains "Snapshot SHA and last number at start and immediately before an append"
C17 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 51 | contains "入口（经包装）"
C18 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\supervisor.py | 6 | contains "Create RUN_ROOT/public/LAUNCH_ID (the attempt marker"
C19 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\supervisor.py | 302 | contains "pass_fds=(w, bfd, lock), close_fds=True"
C20 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\supervisor.py | 184 | contains "'PYTHONHASHSEED': '0'"
C21 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\receipt.py | 10 | contains "status REFUSED / exit 2 : the entry stopped before constructing any truth reader"
C22 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 247 | contains "truth phase (from here every stop is FAILED)"
C23 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 257 | contains "CM.check_split('dev', 'scoring', unlock)"
C24 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 261 | contains "tr = TR.RealTruth(SC, lab['h5_path'], b['inputs']['cache_dir'], unlock)"
C25 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 112 | contains "Seed-order unlock SHA values are"
C26 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 110 | contains "2,915 unique dev gets per successful full pass"
C27 | line | T5\cl449_heldout_blind_fit_entry\code\tests\test_cl449_supp02.py | 248 | contains "def test_real_reader_positive_and_nan"
C28 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 290 | contains "pd = pdiff.fit(PC, X20, J0[r_idx], p, system"
C29 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\pdiff.py | 12 | contains "N_UPDATES = 3000"
C30 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 346 | contains "os.link('/proc/self/fd/%d' % fd, 'HANDOFF.bin'"
C31 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\supervisor.py | 310 | contains "own child only, after the bound maximum runtime"
C32 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\supervisor.py | 337 | contains "if not _remove_unread(pending):"
C33 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\supervisor.py | 349 | contains "_link_unnamed(pending, 'SEAL.json', seal_rec, 0)"
C34 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\supervisor.py | 361 | contains "os.rename(pending, sealed)"
C35 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\supervisor.py | 362 | contains "os.chmod(sealed, 0)"
C36 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 68 | contains "SUCCESS 已提交、封存物仍在 private"
C37 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 171 | contains "(a) Before any label is read"
C38 | line | T5\cl448_rulings_o4_reader_supplement_blind_fit\RULINGS_2026-11-21_0049_o4_and_womd_module.md | 18 | contains "读过标签之后、封存之前失败：允许重启，不设次数上限，附五个条件"
C39 | line | T5\cl448_rulings_o4_reader_supplement_blind_fit\RULINGS_2026-11-21_0049_o4_and_womd_module.md | 17 | contains "P_diff 训练中断：同种子从第 0 步重来"
C40 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 174 | contains "(d) After P_diff has a valid matching seal"
N01 | nocode | 走查范围与读了什么
N02 | nocode | 次序、处置与我的决定；依据在句中所绑原件
```
