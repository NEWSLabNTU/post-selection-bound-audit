# 执行任务 CL v0.94：账本方向 A 适配 + 训练入口修订（本地）——部分草稿

状态：**DRAFT_PARTIAL v2，不得派发。** v1（`PROMPT_CL_v0_94_ledger_a_entrypoint_revision_PARTIAL.md`，6d690dfdd1b60a21f0373fb00ab897ffba3b947dee3696bec4fee79ce2d201c6）保留；v2 只按 CL92 P3 结果与用户 10/31 13:20 裁定更新 §1、§3.7，并新增 §3.9–§3.10。 已确定部分按用户 10/30 23:14 / 23:20 / 23:24 / 23:36 与 10/31 01:41 裁定写出；标「[空位：CL92]」的接口等 `cl92_server_env_read\CL92_ENV_REPORT.md` 回填，标「[空位：用户]」的值等用户裁定。闭合后另出完整版并给启动粘贴行。本提示不批准任何服务器操作、冻结、GPU 试跑或训练。

## 0. 边界

- 仅本地；不安装、不 GPU、不 CUDA；不改 CL89 原件（`cl89_training_entrypoint\` 下代码复制到 `cl94_ledger_a_entrypoint_rev\src\` 后修改，交 diff）；不改账本服务代码的任何部署副本——本任务只交「账本适配计划」与入口侧实现，账本改动的部署另批。
- 沿用 CL v0.89 提示（968bf26f…）与附言（6a8b4b26…）的全部边界与六条约束；冲突时以本提示引用的后续裁定为准。
- 夹具允许合成值（标明），不得回填到运行配置模板、缺省值或正式运行。

## 1. 依据（先核全 SHA）

CL89 交付：`REPORT.md` 8aee559f…、`ENTRYPOINT_SPEC.md`、`LEDGER_FIT_REVIEW.md`、`RESUME_STATE_PLAN.md`、`SERVER_TEST_PLAN.md` 6700fa56…、`RUN_CONFIG_TEMPLATE.json`、`ENTRYPOINT_DEVIATION_REGISTER_v1_DRAFT.md`、七个 `.py` 与 `tests\`（SHA 实算登记）。裁定：`RULINGS_2026-10-30_2314…` d610008a…、`_2320…` 43422bb4…、`_2324…` e11d734b…、`_2336…` 95d738e0…、`cl91_pretraining_plan\RULINGS_2026-10-31_0141…` c58fd5d2…。账本绑定副本 81af7620…（CL89 报告所引；第 219–220 行阶段上限）。CL93 交付的依赖表 v2 与记录 v2（[空位：CL93 交付后填 SHA]）。CL92：`cl92_server_env_read\CL92_ENV_REPORT.md` ce47ea8a489905b67c3410b2380039594ccaad4a52590ff076674cd18864f9f3、`evidence\server_env_read\metadata\attempt_01\stdout.jsonl` 6614a79efc7fca22d0ae4ca8e1149f001aae7ab3e6a6827457d0d6279a98ba99、用户裁定 `RULINGS_2026-10-31_1320_p3_four_items.md` 3ba6d47941ceade42d48ce20b7aa292f6c245156e51c7179be13137d9268f6a0；源码闭合清单 `SOURCE_CLOSURE_LIST_DRAFT.md`（[空位：批准后填 SHA]）。

## 2. P1：账本方向 A 适配计划（`LEDGER_ADAPTATION_PLAN_A.md`；只写计划与入口侧接口，不改账本）

已定规则（23:14）：
- 新阶段 [空位：用户定阶段名]，**不借 autobot_h5**，不放宽任何既有阶段上限与 4 TB 底线；阶段上限与预算值 [空位：用户]。
- 每个被批准的训练运行与其输出根**一次预占**；运行期间授权写入；结束时整目录结算；checkpoint 各自带 SHA / epoch / 谱系，不逐 epoch 提交。
- 计划必须写明：(a) 每个输出（运行记录、样本清单、日志、曝光表、谱系、核验记录、临时文件、失败残留）在首次写入前已在预占之内；(b) 中断后如何证明退出并结算残留；(c) 恢复运行用**新身份、新根、新预占**，绝不复用旧 ACTIVE，绝不重开 CLOSED_RESIDUAL 或 COMMITTED 目录写入，旧文件保留并计费。
- 运行中的预算检查同时看任务剩余预占与全局实时空间 / 底线（预占不是物理独占）。
- checkpoint 临时写入、替换、恢复与计费是否与现有账本语义相容：逐项核对账本绑定副本的相应行，**不得从 H5 用法类推**；需要新语义的地方列为「需账本改动，另批」。

## 3. P2：入口修订（`src\`；逐条对应裁定，交 ruling→mechanism→test 表）

**3.1 写入路径全部纳入预算守卫（23:14）**：运行记录、样本清单在 BudgetGuard 建立之后才写；日志、曝光表、谱系、核验记录走受控写路径；segment 模式的 `initial_model_state.pt` 加保存前后预算检查与写入中全局空间复查；`entry_checkpoint.py` 第 207 行 `checkpoint_complete` 只在第 211 行 `after_save`（发布、SHA 回读、预算后检）全部通过**之后**追加；预算 / 发布检查未过的 checkpoint 即使已有完成行也不进正式候选集（机制 + 反例测试）；谱系与预算日志自身的空间计入预算。保存峰值如何有界：写明（两份副本峰值计入），不得把单次实测大小当硬上限。

**3.2 跨根恢复（23:20）**：旧根 CLOSED_RESIDUAL 不自动作废其 checkpoint，也不授予任何验收；逐个 checkpoint 核实际文件 SHA、完成记录、训练身份与配置绑定、所需恢复状态、发布与预算检查是否闭合；临时、未登记、记录不完整或不匹配的文件不自动纳入；合格旧分支 1–30 可与新分支 31–100 组成主链，被放弃的旧分支文件留在链外并计费。谱系检查器支持跨根父引用但只读显式绑定的根：父引用绑定运行 / 分支身份、epoch、checkpoint SHA 与根身份，不按同名路径或目录搜索；仍查无环、链接一致、epoch 连续唯一，并记录每个最终候选来自哪个根。

**3.3 核验记录（23:24）与唯一有效记录（23:36）**：核验记录只追加，存放在该任务批准的新写域、计入其预占与实际用量，绝不写回旧根；每条绑定旧根身份、checkpoint SHA、核验规则版本、结果、证据来源；更正 / 撤销只能以追加记录显式引用旧记录（记录身份 + 内容 SHA，同旧根身份与 checkpoint SHA），绝不覆盖；主链检查不得只凭一次历史「通过」而不查撤销或取代；引用图必须确定**唯一**当前有效结果——分叉、多个未被取代的末端或结果冲突即阻塞，不按最新时间或最后一行取；跨对象、缺失或循环引用拒绝；唯一末端为撤销 = 无可用通过；规则版本须与批准的核验规则精确一致，旧版本的通过不带入；记录读取根显式绑定。每条规则配反例测试。训练批准前的核验需要自己的写域与预算，不得先写后计入训练。

**3.4 调度器里程碑（23:14）**：保留「实际状态与入口预期不符即停并查原因」的措辞（不写「触发即说明该版本丢了调度器步」）；里程碑测试比较每次实际 optimizer step 的学习率与完整调度器状态，不比 epoch 摘要；不预批任何额外 step 或保存时点改动。服务器版本下的钩子顺序 [空位：CL92 源码 SHA 对应行]。

**3.5 自定义 checkpoint 发布器**：保留为候选，理由收窄为「为把这些步骤放在同一受控流程内而选用自定义发布器」；真实 Trainer 回调检查（无意外 ModelCheckpoint、无绕过预算 / 发布 / 谱系的其他保存路径、`enable_checkpointing=True` 在绑定版本下的行为）[空位：CL92 → 服务器测试组]。

**3.6 H5 读取映射**：不采用占位映射；设计「实际打开的 `h5_path` ↔ 产物身份、验收依据、SHA 绑定」的检查，输入为冻结记录中的根清单与 SHA；真实布局 [空位：CL92 根清单]；不新增布局、不额外 SSH。

**3.7 环境绑定接口**（CL92 P3 回填；读数均为元数据或文件观测，不等于实际导入版本）：

| 项 | 状态 | 依据 / 缺口 |
|---|---|---|
| 解释器 | 已回填观测值：`/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python`，3.10.22 | CL92 L5；实际启动方式见 §3.9 |
| Lightning | 元数据 pytorch-lightning 2.6.6；`lightning` 包未见；`fit_loop` abdd453b… / `training_epoch_loop` a423e932… | 钩子顺序可引本机同 SHA 副本行号（CL92 报告 §8）；里程碑测试仍须比较实际状态（§3.4） |
| 保存 / 恢复接口 | 部分 | `trainer.py`、`checkpoint_plugin.py`、`torch_plugin.py` 有同 SHA 副本；`checkpoint_connector.py`、`torch_io.py`、`serialization.py` 待源码闭合 |
| torch / CUDA 常量 | 元数据 2.11.0+cu128；`version.py` 文本 cuda `'12.8'` | 未 import；运行时读数见 §3.10 |
| cuDNN / cuBLAS | 包元数据 9.19.0.56 / 12.8.4.1 | 实际加载版本未证；`CUBLAS_WORKSPACE_CONFIG` 核定规则本身未读 |
| `precision` | 参数缺省 `None`（同 SHA `trainer.py` 第 98 行） | **最终解析未闭合**：解析链文件无服务器绑定，实际配置可能覆盖；由服务器测试组登记 |
| `MultiStepLR(verbose=True)`、Adam 缺省 | 只有 SHA | 待源码闭合（清单 §1 #10、#11） |
| DataLoader / sampler | 部分：`dataloader.py`、`data_connector.py` 有同 SHA 副本 | `sampler.py`、`distributed.py`、两份 `data.py` 待闭合；单卡 `auto` 下实际行为须实测 |
| h5py | 元数据 3.16.0 | HDF5 库版本未读 |
| numpy / scipy | **未取得**：解析未获唯一有效 Name，非权限拒绝；2.2.6 / 1.15.3 只是候选线索 | 用户 13:20 第 2 点；同 SHA 官方文件或测试组闭合 |
| 环境变量白名单取值 | 未取得 | 按 §3.9 约束、§3.10 登记 |
| GPU | 读到 RTX 5090、驱动 580.105.08、已用 7,251 / 32,607 MiB，占用者未查 | 任何 GPU 任务前重跑 `nvidia-smi` 并查 compute-apps |

**3.8 测试批大小**：短段双跑所用批大小 = [空位：用户批准值]；入口对该值只做读取与登记，不提供缺省。


**3.9 启动顺序与环境约束（用户 13:20 第 4 点）**：「记录」与「约束」分开。影响启动与导入的冻结环境要求（点名变量、解释器参数、site / .pth 处理）在启动器中、解释器启动前落实；进程内只登记实际值，不把导入后的检查当事前约束。现有候选入口先 import numpy / torch / Lightning 后才检查 required env——须改为启动器先行约束、入口首行登记，或如实列为未满足。只记录点名变量，不导出整个环境，不擅自清空或修改其他变量。purelib 的四个 .pth 均含条件性或直接执行代码（两个 editable finder、`_cuda_bindings_redirector`、distutils 条件性 shim）；CL92 在 `-S` 下未执行它们，这不等于已批准训练时执行，也不说明副作用安全。须明确采用正常 site 还是受控加载方案及其验证范围（[空位：用户]），本提示不预选。

**3.10 实际导入信息登记（用户 13:20 第 1 点）**：不启用变体 B。实际导入信息先由另批的服务器测试组验证，正式运行再次登记；不等正式训练才首次验证。登记须结合：解释器与启动方式、模块实际路径（`__file__`）、版本属性、关键文件 SHA / 已有绑定；cuDNN 等另记运行时 API 读数。版本字符串不作唯一凭据；字段缺失或互相冲突如实报告，不挑一个字符串作最终答案。本提示不授权 import 或 GPU 测试。

## 4. P3：本地测试与交付

纯逻辑 + 桩集成 + 变异检查（覆盖 3.1–3.3 的每条反例）；`REPORT.md`、`LEDGER_ADAPTATION_PLAN_A.md`、`DIFF_cl89_to_cl94.diff`、修订后的 `ENTRYPOINT_DEVIATION_REGISTER_v2_DRAFT.md`、`SERVER_TEST_PLAN_v2.md`（按 01:41 第 5 点改为「固定输入、预算、顺序、停止规则明确的测试组」，供打包审批；批大小先批），`DELIVERY_MANIFEST.sha256`；交付后停。真实 Lightning / H5 / GPU 不在本任务内。
