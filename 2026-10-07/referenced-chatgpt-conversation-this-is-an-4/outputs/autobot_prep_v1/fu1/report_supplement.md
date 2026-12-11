
## 补充：训练语义核对、简单模型损失按有效位计算与冒烟重跑（2026-10-13 下午）

依据：补充提示词 `P:PROMPT_FOLLOWUP1.txt`（SHA256 `c630c8f8122ec1d81614c96897a81f20a0576e353bf40212d8170dceea9df963`，逐字节副本）。本节只报告事实。本补充没有启动正式训练，没有改动 autobot_data_check_v1 使用的目录，没有覆盖此前已完成并核对过的任何文件。

**补充的状态一览**

| 项 | 状态 |
|---|---|
| 补充第 1 项 (1)–(3) 原生 sampler 的核对与复现 | 通过：读代码与实测一致，原生为每个 epoch 重新打乱；封装在单卡下精确复现，单元测试通过 |
| 补充第 1 项 (4)(5) 有限的更新与调度核对 | 通过，判定 (5)a：在所测子集与 epoch 范围内，显式循环与原生 Trainer 逐位等价 |
| 补充第 2 项 简单模型损失按未来有效位计算 | 通过：已实现，单元测试 (3)a–d 全部通过；评估断言已加 |
| 补充第 3 项 命令与环境 | 通过：`PYTHONHASHSEED=20261013` 写入全部命令模板并在封装启动时断言；正式训练模板已更新 |
| 补充第 4 项 冒烟重跑 | 通过：三类模型 A 对 C、A 对 B 全部逐位相同；两项次序核对成立 |
| 原第 8 项的新状态 | **通过**（三个条件全部满足，见本节末） |
| 原第 10 项的新状态 | **通过**（以本次冒烟重跑为正式结果；原第三次冒烟标为“被取代”） |

**先说明一件与目录有关的事。** 本补充的全部代码改动都放在新目录里，旧目录一个字节未动：

| 新目录 | 内容 | 对应的旧目录（保持不动） |
|---|---|---|
| `P:impl_v2/` | 修订后的封装与简单模型（正式训练应使用这一版） | `P:impl/`（原第三次冒烟所用版本） |
| `P:tests_v2/` | 修订后的单元测试与结果 | `P:tests/` |
| `P:smoke_v2/` | 冒烟重跑的驱动、比较脚本、运行目录与比较结果 | `P:smoke/`（三次旧冒烟的存档；规格文件与子集名单仍从这里只读取用） |
| `P:fu1/` | 原生 sampler 实测、12 个 epoch 的对照、生成 v2 代码的脚本、差异文件、收尾核对 | — |

这样做的原因：autobot_data_check_v1 正在并行进行，它的目录里有 `impl/` 的副本并按 SHA256 与 48329 上的版本核对；就地改写 `P:impl/` 会让那边的核对对象中途变化。由此产生一件需要知情的事：**autobot_data_check_v1 手里的封装副本是 `impl/` 的旧版**。两版之间，数据集构造、配置组装与基础次序（`order_sha`）的代码逐字相同（差异见 `P:fu1/diffs/train_wrapper.v1_to_v2.diff`），变化在 sampler、损失、断言与记录。

### 一、人工决定（原文）

以下为补充提示词第二节的原文，已追加到 `PROMPT_ADDENDA.md` 第 8 条（追加前的版本保留为 `P:fu1/PROMPT_ADDENDA.before_fu1.md`）。

> 1. 样本次序以原生训练为准。原生训练指 UniTraj train.py 在非 debug 配置下、经 Lightning 2.6.0 实际生效的行为。
>    报告第 8 项写的"DataLoader 没有 shuffle，所以每个 epoch 的 batch 相同"，没有考虑 DDP 下 Lightning 对 sampler 的替换，结论作废，以本补充第三节第 1 项的核对结果为准。此前提出的"全局一次打乱"方案撤回。
> 2. 显式训练循环：按第三节第 1 项 (4)(5) 的有限核对结果决定是否接受。
> 3. 简单模型的回归损失与最佳模态选择改为按未来有效位计算，首选方案与修订方案共用这一实现。
>    首选方案中 ego 的未来 30 帧全部有效，此时结果应与原实现一致。
> 4. PYTHONHASHSEED=20261013 在每个进程启动前设置，转换、再生成、建缓存、训练、评估一律如此。
> 5. 验证窗口用 anchor_token 作键：在数据核查中通过唯一性与窗口映射核验后使用。
> 6. MultiStepLR 的 verbose 局部适配：维持现状。
> 7. 第 4 项比较脚本的两处改动、字段分类表第一版被替换：认可。
> 8. 用 scp 代替 rsync：如实记录。git status 刷新了 .git/index：如实记录；以后核对仓库状态，一律用 git --no-optional-locks status。
> 9. 110 个 pip 包缺 SHA256：如实记录，不补记。把生产环境打包副本的路径与 SHA256 写入依赖清单。
> 10. 唯一修订的监督规则，由人工另行登记，本补充不实现。本补充只需保证简单模型的损失按有效位计算（第 3 条），使修订一旦触发，可以直接沿用。

各条在本补充中的落实：第 1、2、3、4 条见下文第二至五节；第 5、6、7、10 条无需本补充动作；第 8 条——本补充核对仓库状态只用了 `git --no-optional-locks`；第 9 条的后半句（把生产环境打包副本的路径与 SHA256 写入依赖清单）——写成了依赖清单的一份**附加文件**，没有改动已核对过的清单本身，见第七节第 1 条。

### 二、补充第 1 项：原生 sampler 语义的核对与复现 —— 通过

原报告第 8 项中“train.py 的 DataLoader 没有 shuffle，所以每个 epoch 的 batch 相同”的结论**作废**。它只读了 `train.py` 构造 DataLoader 的那一行，没有读 Lightning 在 DDP 下对 sampler 的替换。

**(1) 读代码**（`U:` = `C:repos/UniTraj/unitraj/`；`PL:` = `/root/miniconda3/envs/autobot_v1/lib/python3.9/site-packages/pytorch_lightning/`；`LF:` = 同目录下 `lightning_fabric/`；`T:` = 同目录下 `torch/`）

| 问 | 结论 | 出处 |
|---|---|---|
| a. 非 debug 配置下的 strategy、devices、use_distributed_sampler | `strategy="ddp"`；`devices=cfg.devices`，配置默认值为 `[0]`；`train.py` 没有传 `use_distributed_sampler`，取 Trainer 的默认值 True | `U:train.py:58`、`:53`；`U:configs/config.yaml:6`；`PL:trainer/trainer.py:125` |
| b. 什么条件下替换 sampler，shuffle 如何取值 | 条件：`use_distributed_sampler` 为真、策略属于分布式策略、原 sampler 不是 `DistributedSampler`、数据集不是可迭代式。`DDPStrategy` 无论几张卡都算分布式策略。训练阶段固定以 `shuffle=True` 调用；原 sampler 为 `SequentialSampler` 时，换成 `DistributedSampler(dataset, shuffle=True, seed=…, num_replicas=…, rank=…)`，再用它重建 DataLoader，其余参数保留 | 条件 `PL:trainer/connectors/data_connector.py:169-175`；分布式判定 `PL:trainer/connectors/accelerator_connector.py:554-564`；训练阶段 `is_shuffled = True` 在 `data_connector.py:491`，传入 `:494`；`shuffle` 赋值 `:238`；构造 `:242-243`；调用点 `PL:loops/fit_loop.py:254` |
| c. seed、drop_last、num_replicas 的来源 | seed = 环境变量 `PL_GLOBAL_SEED`，由 `seed_everything` 写入，UniTraj 的 `set_seed` 调用了它，所以等于 `cfg.seed`。`num_replicas = num_nodes × 进程数`，`rank = global_rank`。Lightning 没有传 `drop_last`，取 torch 的默认值 False；DataLoader 自己的 `drop_last=False` 来自 `train.py` | seed：`data_connector.py:239`、`LF:utilities/seed.py:59`、`U:utils/utils.py:42`、`U:train.py:18`；num_replicas 与 rank：`PL:strategies/ddp.py:137-138`；drop_last：`T:utils/data/distributed.py:73`、`U:train.py:43` |
| 次序规则 | 第 e 个 epoch 的次序 = `torch.randperm(n, generator=以 seed + e 播种的独立生成器)`；单卡时不补齐、不抽取 | `T:utils/data/distributed.py:108-112`、`:116-131` |
| d. 何时调用 set_epoch | 每个 epoch 开始前，在 fit 循环的 `on_advance_start` 中，以“已完成的 epoch 数”为参数 | `PL:loops/fit_loop.py:431-441`（调用在 `:441`）；`LF:utilities/data.py:415` |
| e. 单卡与配置默认 devices 是否不同 | 配置默认的 `devices` 就是 `[0]`，即单卡，两种情形是同一种，以上各项没有差别。（若 devices 为 N 张卡：每卡批大小为 `128 // N`，`num_replicas = N`，各 rank 在同一个排列中按 `rank::N` 取样——读代码，`U:train.py:27`、`distributed.py:131`，未实测。） | 同上 |

**(2) 实测**（`P:fu1/probe/native_sampler_probe.json`；脚本 `P:fu1/native_ref.py probe`；48329 单卡；训练步数 0）

按 `train.py` 非 debug 的方式构造 Trainer（`strategy="ddp"`、`accelerator="gpu"`、`devices=[0]`、`gradient_clip_val=5`、`profiler="simple"`），训练集为冒烟训练子集（256 个）。在 Trainer 完成 setup、即将开始训练时取出它实际使用的 DataLoader，然后终止，不训练。

| 量 | 实测值 |
|---|---|
| `train.py` 那一行构造出的 DataLoader（交给 Trainer 之前） | `SequentialSampler`，批大小 128，`drop_last=False` |
| Trainer 实际使用的 sampler 类型 | `torch.utils.data.distributed.DistributedSampler` |
| shuffle / seed / num_replicas / rank / drop_last | True / 20261013 / 1 / 0 / False |
| 样本数 / 每 epoch 步数 / 批大小 / DataLoader 的 drop_last | 256 / 2 / 128 / False |
| 策略、进程组、模型包装 | `DDPStrategy`，world_size 1，`torch.distributed` 已初始化，模型被包进 `DistributedDataParallel` |
| `set_epoch(0)` 的索引序列（前 10 个；SHA256 前 16 位） | 190, 144, 111, 36, 44, 198, 226, 236, 135, 106；`4e8dbc7ed1699b5c` |
| `set_epoch(1)` | 56, 2, 216, 177, 42, 26, 227, 233, 35, 117；`17656dd4f6eaa8db` |
| `set_epoch(2)` | 91, 121, 89, 7, 78, 69, 194, 11, 161, 142；`5ee295c1b3895e19` |
| 三个 epoch 的序列互不相同；每个都是 0…255 的一个排列；epoch 0 不是原次序 | 是 |

完整的三条序列在 JSON 文件中。读代码与实测一致，没有矛盾。

实测所用构造与 `train.py` 的差别（逐条，均不改任何仓库文件）：种子与数值设置用封装的；用认证的 stub 绕过包初始化；训练集是冒烟子集；`logger=False` 代替 WandbLogger；不加 ModelCheckpoint；关闭验证与 sanity check；关闭进度条与模型摘要；加一个记录用的回调；模型类是只用于测试的子类（见 (4)c）。

**(3) 判定与复现**

- 判定：属于 a——**原生为每个 epoch 重新打乱**。不属于 c，没有停下。
- 复现（`P:impl_v2/train_wrapper.py` 的 `make_sampler`、`make_loader`、`epoch_order`）：`DistributedSampler(dataset, num_replicas=1, rank=0, shuffle=True, seed=20261013, drop_last=False)`，取值与 (2) 实测相同；不初始化进程组；每个 epoch 开始前调用 `set_epoch(已完成的 epoch 数)`。数据集构造时各路径的加载打乱保持原样，没有动。
- 这个 sampler 的全部状态就是 epoch 序号：它用自己的生成器，不消耗任何全局随机数（单元测试 t13 实测）。checkpoint 中新增一项 `sampler`，记录 sampler 的固定设置与下一次 `set_epoch` 的参数，恢复时断言。
- 封装每个 epoch 另外断言：实际读到的样本标识序列等于 sampler 给出的次序；并把每个 epoch 的索引序列写入 `order.jsonl`。
- 单元测试（`P:tests_v2/test_followup1.py`，CPU）：
  - t12：封装的 sampler 设置等于实测记录；epoch 0、1、2 的索引序列与 (2) 实测的原生序列**逐位相同**，DataLoader 实际吐出的批次也按这个次序；另与下文 12 个 epoch 原生运行的 12 条序列逐条相同；全程 `torch.distributed` 未初始化。通过。
  - t13：从 epoch 边界恢复——在 epoch 1、7、12 之后各保存一次 checkpoint，另起一个**新的 Python 进程**、新建 DataLoader、只凭 checkpoint 中的 epoch 序号继续，后续各 epoch 的序列与不中断时相同；sampler 取序列前后全局随机数状态逐位不变。通过。
  - 往返测试 `test_checkpoint_roundtrip.py`（三类模型）按新的 sampler 改写：恢复一侧用新建的 DataLoader，恢复后下一个 epoch 的读取次序、再训练一个 epoch 后的全部状态与不中断时逐位相同。通过。

**(4) 有限的更新与调度核对**（AutoBot；`P:fu1/cmp12/`；驱动 `P:fu1/run_native.sh cmp12`；比较脚本 `compare_native.py`，结果 `native_vs_wrapper.json`）

在冒烟训练子集（256 个样本，每 epoch 2 步）上各训练 12 个 epoch，越过 epoch 10 的学习率衰减。两边的种子、数值设置、sampler、优化器设置、批大小相同（比较脚本先核对这些前提，全部相同）。

- a. 原生方式（`native_ref.py train`）：`pl.Trainer(strategy="ddp", devices=[0], accelerator="gpu", gradient_clip_val=5, profiler="simple")`，epoch 级调度器由 Lightning 自己步进；关闭验证与 sanity check，`logger=False`，没有 checkpoint 回调。
- b. 封装：`impl_v2/train_wrapper.py` 的显式循环，原样运行（包括它在 epoch 5、10 的评估），另加只用于测试的开关 `--keep-epoch-states`，把每个 epoch 末的状态多存一份。
- c. 版本兼容适配：原生一侧用只用于测试的子类 `AutoBotEgoCompatForTest`，它的 `configure_optimizers` 以适配方式调用原 `AutoBotEgo.configure_optimizers`，适配只作用于这一次调用（记录：触发 1 次构造，收到 `verbose=True`，调用后绑定已恢复）。fit 期间没有替换任何绑定，没有修改任何仓库源码。
- d. 比较结果（实测）：

| 比较项 | 结果 |
|---|---|
| 每一步的损失（24 步） | **逐位相同**，差异 0 步 |
| 每个 epoch 的学习率（进入 epoch 时与调度器步进后；调度器计数） | **相同**：epoch 1–10 为 0.00075，epoch 10 结束步进后为 0.000375，epoch 11–12 为 0.000375 |
| 每个 epoch 末的参数（12 个 epoch，123 个张量） | **逐位相同**，最大差 0 |
| 每个 epoch 末的优化器状态 | **逐位相同**，最大差 0 |
| 每个 epoch 末的调度器状态 | 相同 |
| 每个 epoch 的读取次序；Lightning 传给 `set_epoch` 的值 | 12 个 epoch 全部相同；原生一侧实测为 0, 1, …, 11，12 条序列互不相同 |
| 每一步裁剪后的梯度范数（附带） | 逐位相同 |
| 两边启动时记录的封装代码 SHA256 | 相同，且等于后来冻结的版本 |

**(5) 判定：a —— 逐位相同，接受显式循环，记为“在所测子集与 epoch 范围内，与原生 Trainer 逐位等价”。**

所测范围，如实写明：只测了 AutoBot；256 个样本；12 个 epoch、24 步；单卡；`num_workers=0`；原生一侧不带验证、不带 logger 与 checkpoint 回调（按补充提示词的要求）。超出这个范围的等价性没有测。

两条附带的事实，不改变上面的判定：

- **CPU 侧的随机数状态两边不同。** 每个 epoch 末，Python 与 CUDA 的生成器状态两边逐位相同，NumPy 与 torch CPU 的生成器状态两边不同。来源（读代码）：Lightning 的 DDP 策略在建立进程组时调用 `reset_seed()`（`PL:strategies/ddp.py:200`；`LF:utilities/seed.py:72-82`），把各生成器重新播种为 `PL_GLOBAL_SEED`；这发生在模型初始化与数据集加载之后，而这两步分别消耗了 torch CPU 与 NumPy 的随机数。封装没有这一步。在所测配置中，训练中用到的随机数（dropout）来自 CUDA 生成器，两边相同，所以结果逐位相同。若训练过程中有任何环节从 NumPy 或 torch CPU 的全局生成器取数，两边就会不同；所测范围内没有出现。
- 为便于人工核对，列出原生路径上的钩子与回调（读代码）：`BaseModel` 覆盖 `training_step`（`U:models/base_model/base_model.py:51-54`，其中调用 `log_info`，`:232-325`，只做日志）、`validation_step`（`:56-60`）、`on_validation_epoch_end`（`:67-83`）；`AutoBotEgo` 覆盖 `forward`（`U:models/autobot/autobot.py:352`）与 `configure_optimizers`（`:386-390`）。`train.py` 传给 Trainer 的回调只有 `ModelCheckpoint`（`U:train.py:32-40`）。对照运行中 `log_info` 在原生一侧照常执行、封装一侧不执行，结果仍逐位相同。

### 三、补充第 2 项：简单模型的损失按未来有效位计算 —— 通过

实现：`P:impl_v2/simple_models.py` 的 `simple_loss`（SHA256 `2838649e984b19422f83dc7edcd547b257ccddb1da19e36883223ba4e63df8b4`；与旧版的差异 `P:fu1/diffs/simple_models.v1_to_v2.diff`）。门槛简单模型与无 agent 参照共用。有效位取 `center_gt_trajs_mask`。

- (1)a 各模态的 ADE = 该样本有效未来步上的欧氏距离之和 ÷ 有效步数；最佳模态按这个 ADE 取最小，完全并列取编号最小者。
- (1)b 回归项 = 最佳模态的这个 ADE；交叉熵不变（以最佳模态为标签）；总损失 = 回归项 + 1.0 × 交叉熵。
- (1)c 一个 batch 内各样本先各自计算，再对样本求均值。
- (2) 没有任何有效未来步的样本，在一切计算之前剔除，不参与损失与最佳模态选择；数量由损失函数返回，封装逐步写入 `steps.jsonl` 的 `excluded_no_valid_future`。整个 batch 都没有有效步时抛出 `RuntimeError`，训练停止。
- 无效步上的真值在任何运算之前先换成 0，所以它取什么值都进不了计算。

单元测试（`P:tests_v2/test_followup1.py`，CPU，合成数据；结果 `test_followup1_results.json`）：

| 要求 | 测试 | 结果 |
|---|---|---|
| (3)a 全部有效时与原实现逐位相同 | t14：原实现取自冻结的 `P:impl/simple_models.py`（断言其 SHA256）。两种模型 × 批大小 1、4、16、128，共 8 个算例 | 损失、对模型输出的梯度、全部参数的梯度**逐位相同**，最大差 0。**在 CPU 上测得**；GPU 上没有做新旧实现的对比（见下方说明） |
| (3)b 任意改动无效步上的真值，损失与梯度逐位不变 | t15：两种模型 × 批大小 4、32 × 5 种改法（乘 1e6 的随机数、+Inf、−Inf、NaN、三者混合），共 20 个算例；改动覆盖真值的全部 4 个通道，并断言只动了无效步 | 损失、最佳模态、对输出的梯度、全部参数的梯度**逐位不变**，且全部有限 |
| (3)c 部分样本没有有效步时，结果等于剔除后的结果 | t16：两种模型 × 4 种组合（8 取 1、8 取 2、32 取 5、5 取 4 个样本没有有效步），共 8 个算例 | 报告的剔除数正确；损失与“从模型输出中去掉这些样本后再算”**逐位相同**；被剔除样本得到的梯度恰为 0；保留样本对输出的梯度按数值相等（见下方说明；`P:fu1/zero_sign_check.json`）。整批都没有有效步时抛出异常（已测） |
| (3)d 有效步截断在第 5、10、15、29 步时与手算值相同 | t17：构造距离为整数倍的预测，使手算值在 float32 下可精确表示；并使“按 30 步平均”与“按有效步平均”选出不同的最佳模态 | 各模态 ADE 与手算值**逐位相同**；最佳模态为手算的模态 0（原实现在同一输入上选模态 1）；回归项恰为 5.0；交叉熵与 float64 手算值之差在 float32 精度内；总损失 = 回归项 + 交叉熵 |

两点说明，如实写出：

- (3)a 只在 CPU 上测。原实现用 `mean`，新实现用“求和再除以有效步数”；两者在 CPU 上逐位相同是实测结果。GPU 上两种写法是否逐位相同，本补充没有测（GPU 只用于第 1 项的核对与冒烟），**无法判定**。这不影响冒烟重跑的结论：冒烟比较的是新实现自身的 A、B、C。
- (3)c 中有两处不是逐位相同，来源都已查明，都不在损失的数值上：一是保留样本对输出的梯度，数值相等，但值为 0 的元素符号位不同（+0 与 −0；单独实测一例：位模式不同的 1,132 个元素两边都是 0，一边全为 +0、另一边全为 −0）——剔除样本时经过一次索引，反向时是“0 加上梯度”，−0 变成了 +0；二是把整个模型放在缩小后的 batch 上重算时，参数梯度的最大差为 3.0e−8（梯度量级 0.1–0.8）——批大小不同，线性层的运算次序不同。损失本身在这两种比较中都逐位相同。

**(4) 评估**：评估指标（第 7 项）没有改。评估代码中加了 `check_eval_future_valid`：每个窗口在前向之前检查，未来有效位不是 30 步全真就抛出 `RuntimeError` 停止（替换了原来的一条裸 `assert`）。单元测试 t18 通过（末步无效、全部无效、形状不对、浮点型掩码四种情形都停止；源码中该检查位于前向之前）。

### 四、补充第 3 项：命令与环境 —— 通过

- (1) 本补充的全部驱动脚本（原生核对、单元测试、冒烟）都在进程启动前导出 `PYTHONHASHSEED=20261013`。封装在导入时断言该环境变量等于 `20261013` 且解释器的哈希随机化标志为 1，不满足即退出；训练开始时再断言一次，并把变量值、标志与一个固定字符串的哈希值写入运行元数据（冒烟全部 12 个训练进程中这三项相同）。单元测试 t19：不设、设为 0、设为 42 时封装在导入处退出；设对时两次启动得到的字符串哈希相同。通过。
- (2) 正式训练命令模板（本轮不执行；epoch 数为 100）。`<SPEC>` 为正式规格文件，`<RUN>` 为尚不存在的输出目录。

```
cd /root/autodl-tmp/autobot_prep_v1/impl_v2
ENV="PYTHONHASHSEED=20261013 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1 WANDB_MODE=disabled"
PY=/root/miniconda3/envs/autobot_v1/bin/python
# AutoBot，1 次（学习率用原默认值，不接受 --lr）
env $ENV $PY -B train_wrapper.py --model autobot --spec <SPEC> --run-dir <RUN>/autobot --epochs 100
# 门槛简单模型，2 个学习率候选
env $ENV $PY -B train_wrapper.py --model gate    --spec <SPEC> --run-dir <RUN>/gate_lr1e-3    --epochs 100 --lr 0.001
env $ENV $PY -B train_wrapper.py --model gate    --spec <SPEC> --run-dir <RUN>/gate_lr3e-4    --epochs 100 --lr 0.0003
# 无 agent 参照，2 个学习率候选
env $ENV $PY -B train_wrapper.py --model noagent --spec <SPEC> --run-dir <RUN>/noagent_lr1e-3 --epochs 100 --lr 0.001
env $ENV $PY -B train_wrapper.py --model noagent --spec <SPEC> --run-dir <RUN>/noagent_lr3e-4 --epochs 100 --lr 0.0003
# 中断后在 epoch 边界恢复：同一条命令加 --resume
# 训练结束后选择 checkpoint：
env $ENV $PY -B metrics.py <RUN>/<name>/eval_history.jsonl <RUN>/<name>/selection.json
```

与旧模板的差别：目录由 `impl` 改为 `impl_v2`；环境变量多了 `PYTHONHASHSEED=20261013`；选择脚本也带上同一组环境变量。第二个学习率候选 3e−4 沿用旧模板，本补充没有重新对照注册核实这个数值。

### 五、补充第 4 项：冒烟重跑 —— 通过

**各次冒烟的标注（更新）**

| 次 | 目录 | 标注 |
|---|---|---|
| 第一次 | `P:smoke/runs_attempt1/` | 作废：恢复失败 |
| 第二次 | `P:smoke/runs_attempt2/` | 被取代：运行后代码有改动，结果仅供排查 |
| 第三次 | `P:smoke/runs/`、`compare/` | **被取代：sampler 改为与原生训练一致，简单模型损失改为按有效位计算，结果仅供参照** |
| 本次（重跑） | `P:smoke_v2/runs/`、`logs/`、`compare/` | **正式结果** |

**(1) 冻结**：第 1 至第 3 项的代码改动全部完成、21 个单元测试全部通过（`test_all.py` 10 个、往返测试 3 个、`test_followup1.py` 8 个）之后冻结，记录在 `P:smoke_v2/frozen_code_sha256.txt`（冻结时刻 `frozen_at_utc.txt`；冻结脚本先核对三份测试结果全部通过、且测试与 12 个 epoch 对照所用的封装代码就是被冻结的版本）。驱动在启动前核对代码与冻结记录相同，在第一个进程启动前与最后一个进程结束后各记一次 SHA256，两者相同（`CODE_UNCHANGED_DURING_RUNS`）；每个训练进程启动时把所用文件的 SHA256 写入运行元数据，比较脚本核对 A、B（两个进程）、C 全部相同。

| 文件 | SHA256 |
|---|---|
| `impl_v2/train_wrapper.py` | `94e929464fbe0698f2a772747525bf8d13a01633045581299c56cd77a78ae486` |
| `impl_v2/simple_models.py` | `2838649e984b19422f83dc7edcd547b257ccddb1da19e36883223ba4e63df8b4` |
| `impl_v2/metrics.py`（与旧版逐字节相同） | `e622c84aea17e08a38c57cc2bc7edbcd1a0e0b0b1bdccb641a91474b4b546753` |
| `impl_v2/autobot_optim_compat.py`（与旧版逐字节相同） | `0dbfa2861a057878b097964facc650c741138bd1b0ba0a889b3d9977c3ca9136` |
| `item1/adapter/config_used.yaml` | `508ba509ccff1483d88146be06fc0465a812590d54a4b35fd15dddc4027b5d9e` |
| `smoke/smoke_spec.json`（未改） | `20fb146a0bc01a87141d9c332e480f7b5292c0a9aef52722e895796d211f449b` |
| `smoke_v2/compare_runs.py` | `c49f86a5db4867e57d7f511fa049438d419b7c10ff6c7fb7588950ffc5e3d612` |
| `smoke_v2/run_smoke.sh` | `ed74a4f56d1282aa78b7f1bcc980c9e3bae0ba20f397134065322345362f2673` |
| `tests_v2/test_all.py` / `test_checkpoint_roundtrip.py` / `test_followup1.py` | `bdefe192…f8e7659a` / `5cdc5507…f7b48465` / `71c8605f…6b55dc1f` |

**(2) 运行**：按 PROMPT.txt 第 10 项与 PROMPT_ADDENDA.md 的规则，从头重跑 AutoBot（默认学习率 0.00075）、门槛简单模型（1e−3）、无 agent 参照（1e−3）的 A、B、C，共 12 个训练进程，全部返回码 0（2026-10-13 07:21–07:28 UTC，驱动 PID 18616）。冒烟数据、训练子集（256 个）与验证子集（16 个）的选法不变，规格文件就是原来那一份。每组 16 个 epoch、32 步；epoch 5、10、15 评估；B 组训练到 epoch 7 末退出，新进程恢复后训练到 epoch 16。训练子集按第 1 项确定的 sampler 语义读取。

**(3) 比较**（`P:smoke_v2/compare/<model>_A_vs_{C,B}.json`）

先查有限性：每步损失、裁剪前后梯度范数、各 checkpoint 的参数与优化器状态、每次评估的预测与模态概率、评估指标——六组比较全部为有限值。没有出现确定性算法报错。

| 模型 | A 对 C（训练是否逐位确定） | A 对 B（恢复是否完整） |
|---|---|---|
| AutoBot | 逐位相同，差异 0 处 | 逐位相同，差异 0 处 |
| 门槛简单模型 | 逐位相同，差异 0 处 | 逐位相同，差异 0 处 |
| 无 agent 参照 | 逐位相同，差异 0 处 | 逐位相同，差异 0 处 |

比较内容在原有各项之上增加：每个 epoch 的读取次序（`order.jsonl`）、`epochs.jsonl` 中新增的次序哈希与 epoch 末参数、优化器状态哈希、checkpoint 中的 `sampler` 项。例外清单与原来相同。按约束，本报告不给出任何验证指标的数值。

另加的两项核对（每份比较结果的 `order_checks`，六组全部成立）：

| 核对 | 结果 |
|---|---|
| 各 epoch 的读取次序与第 1 项 (2) 的原生序列规则一致 | 封装记录的 sampler 设置等于原生实测记录；传给 `set_epoch` 的值等于已完成的 epoch 数；epoch 0、1、2 的序列等于原生 Trainer 上实测的三条序列；前 12 个 epoch 等于 12 个 epoch 原生运行的 12 条序列；全部 16 个 epoch 等于比较脚本内独立写出的规则 `torch.randperm(n, 以 seed + epoch 播种)`；16 个 epoch 的次序互不相同；每个都是 0…255 的排列 |
| B 组恢复后各 epoch 的读取次序与 A 组相同 | 相同（epoch 8–16，以及全部 16 个 epoch）；恢复所用 checkpoint 的 `sampler` 项与设置一致 |

附带一项（`P:fu1/smokeA_first12_vs_native.json`）：AutoBot 的 A 组前 12 个 epoch，每步损失与每个 epoch 末的参数、优化器状态哈希，与第 1 项 (4) 的原生 Trainer 运行相同。

**训练路径功能检查**（各模型 A 组）

| 检查 | 结果 |
|---|---|
| 每步之后参数确有更新 | 32 步全部有更新（三类模型） |
| 梯度裁剪，阈值 5 | 裁剪后范数均不超过 5；被裁剪步数：AutoBot 32 / 32、门槛简单模型 29 / 32、无 agent 参照 27 / 32；被裁剪的步裁剪后等于 5，未被裁剪的步范数不变 |
| 学习率日程 | epoch 1–10 为初值，epoch 10 结束步进后减半，epoch 11–16 用减半后的值；每个 epoch 内唯一 |
| 评估 | eval 模式、批大小 1、每次 16 个窗口；评估后回到 train 模式；评估不改参数 |
| 选择脚本 | 各模型选中 epoch 15，A、B、C 相同 |
| 恢复后的状态（B 组，epoch 7） | 学习率、调度器计数、参数组与不中断运行在 epoch 7 末相同；四类随机数状态恢复后与 checkpoint 逐位相同；优化器状态张量的设备与不中断运行相同 |
| 没有有效未来步而被剔除的样本数（两个简单模型） | 每一步都是 0 |
| 数值设置与 `PYTHONHASHSEED` | 12 个进程全部相同：`PYTHONHASHSEED=20261013`、`CUBLAS_WORKSPACE_CONFIG=:4096:8`、float32 matmul 精度 `highest`、确定性算法开启且非 warn_only、TF32 关闭 |

**缓存只读**：18 个冒烟缓存文件在重跑前后的 SHA256、大小、mtime 逐字节相同（`P:smoke_v2/cache_sha256_size_mtime_{before,after}.txt`），运行前的 SHA256 与大小等于传输记录。说明：autobot_data_check_v1 此时正在向同一个缓存根目录传入其他单元的文件，所以这次只核对这 18 个文件，没有像上次那样比对整个目录的清单。

**显存与耗时**（实测）：AutoBot 显存峰值 5,929 MiB，不含评估的 epoch 中位数约 1.65 s，单进程约 31 s；门槛简单模型 1,363 MiB、约 1.29 s、约 25 s；无 agent 参照 1,360 MiB、约 1.29 s、约 25 s。与第三次冒烟在同一水平，原报告的正式训练耗时估算（合计约 7.4 小时，外推）不变。

**(4) 失败处理**：本次没有失败，没有修复后重跑的情况。

### 六、原第 8 项与第 10 项的新状态

**第 8 项：通过。** 补充提示词规定的条件逐条如下：

| 条件 | 情况 |
|---|---|
| 补充第 1 项 (3) 判定为接受 | 是：属于 a，封装精确复现，单元测试通过 |
| 补充第 1 项 (5) 判定为接受 | 是：a，逐位相同 |
| 补充第 2、3 项已完成 | 是 |
| 本次冒烟通过 | 是 |

原报告第 8 项“需要人工确认的差异”两条的现状：第 1 条（显式循环代替 `pl.Trainer`）——按人工决定第 2 条，以有限核对的结果接受，记为“在所测子集与 epoch 范围内，与原生 Trainer 逐位等价”；第 2 条（样本次序语义）——原结论作废，封装已改为与原生一致的每 epoch 重新打乱。

修订后封装与 `train.py` 的差异表中，原第 11 行（“DataLoader 不带 shuffle……相同”）更正为：`train.py` 的 DataLoader 经 Lightning 替换后实际使用 `DistributedSampler(shuffle=True, seed=PL_GLOBAL_SEED)`；封装直接构造同样的 sampler（单卡，不建进程组），语义相同。原第 6 行（`strategy="ddp"` 对单 GPU）仍是差异：封装不建进程组、不包 `DistributedDataParallel`，在所测范围内结果逐位相同。

**第 10 项：通过**，以本次冒烟重跑为正式结果。

### 七、未完成或需要人工决定的事项（本补充新增）

1. **人工决定第 9 条后半句的落实方式**：“把生产环境打包副本的路径与 SHA256 写入依赖清单”。本补充把它写成了一份新的附加文件 `P:item1/dependency_manifest_addendum_fu1.json`，没有改写已核对过的 `dependency_manifest.csv` 与摘要（两者 SHA256 未变）。内容：52950 上 `/root/autodl-tmp/autobot_prepare_v1/archive/certified_environment_direct.tar.gz`，SHA256 `7840fd421c83436f1067689f5ba164e00a7fc083152d54b111b224efeed48a02`，3,956,779,664 字节。出处：已导出的 `ENV_EXPECTED.json`；生产启动器在解包前断言了大小与 SHA256（读代码，`server_bootstrap.py:14-29`）；本次只读查看了 52950 上的 `ENVIRONMENT_RECEIPT.json`（内容相同）与该文件的大小（相同）。**这个 SHA256 本次没有重算**，取的是核验记录。是否要并入清单正文，由人工决定。
2. **autobot_data_check_v1 所用的封装副本是旧版**（见本节开头）。它是否需要改用 `impl_v2/`，由人工决定；数据集构造与基础次序的代码两版相同。
3. **原生与封装在 CPU 侧随机数状态上的差别**（Lightning 的 `reset_seed()`，见第二节 (5)）。所测范围内不影响结果；是否需要让封装也在相同时点重新播种，由人工决定，本补充没有改。
4. 新旧损失实现在 GPU 上是否逐位相同：没有测，无法判定（第三节）。
5. 有限核对的范围：只有 AutoBot、256 个样本、12 个 epoch、单卡、不带验证。两个简单模型没有原生 Trainer 可对照（它们不是 Lightning 模块），其显式循环与 AutoBot 用的是同一段代码。

### 八、约束执行情况（本补充）

| 约束 | 情况 |
|---|---|
| 写入位置 | 48329 上只写了 `P:` 下的新目录 `fu1/`、`impl_v2/`、`tests_v2/`、`smoke_v2/`，新文件 `PROMPT_FOLLOWUP1.txt`、`item1/dependency_manifest_addendum_fu1.json` 与 `snapshots/*fu1*`，并追加了 `PROMPT_ADDENDA.md`、`logs/pids.csv`、`logs/commands.log`，更新了 `report.md`、`PROGRESS.md`。52950 没有写入任何东西：只连接了一次，只读查看一个 105 字节的记录文件与一个文件的大小（`nice -n 19`）。本机只写了 `L:` |
| 不覆盖已完成的结果 | `P:` 下 `impl`、`tests`、`smoke`（不含运行目录）、`compat`、`item1`、`item2`、`item3`、`item5` 共 184 个文件，补充前后 SHA256 逐个相同（快照之后在 `item1/` 下新增了上述一份附加文件）；三次旧冒烟的运行目录与 `item4` 共 522 个文件，清单、大小、mtime 相同（`P:snapshots/prep_own_*_fu1_{pre,post}.*`） |
| 不修改现有文件 | 本轮读取的 48329 现有目录清单 2,995 条、`autobot_v1` 环境清单 6,847 条，补充前后逐字节相同（`P:snapshots/host48329_*fu1_{pre,post}.tsv`）。说明：补充开始前的快照与上一次收尾快照相比，三个仓库的 `.git` 目录 mtime 已经不同，这发生在本补充开始之前 |
| 仓库状态 | 只用 `git --no-optional-locks`：三个仓库 HEAD 未变，工作区无改动、无未跟踪文件 |
| conda 环境 | 未改动，未安装任何包；环境与仓库目录、本补充的代码目录下没有生成 `__pycache__` |
| 进程 | 本补充在 48329 上启动并登记了 27 个进程（`P:logs/pids.csv` 中以 `fu1` 或 `smoke_v2` 标注：原生实测 1、12 个 epoch 对照 3、单元测试 3、冒烟驱动 1、训练 12、比较 6、收尾脚本 1），收尾时全部已结束；没有终止过任何进程，没有使用 pkill / killall |
| GPU | 用于第 1 项的原生实测与 12 个 epoch 对照、第 4 项冒烟重跑；每次前后记录 `nvidia-smi`。收尾时显存占用 1 MiB，无计算进程 |
| 研究结果 | 没有读取；报告不含冒烟验证指标的数值 |
| 网络 | 只用已有密钥的 SSH（`BatchMode=yes`）连接 48329；`scp` 传输代码与报告 |
| 与 autobot_data_check_v1 并行 | 没有写它的目录，没有碰它的进程。冒烟期间它在向 `/root/autodl-tmp/autobot_prepare_v1/` 传入缓存；本补充对该目录只读。收尾时数据盘剩余约 9 GB |

### 九、补充的附件

| 附件 | 位置 |
|---|---|
| 补充提示词与人工决定原文 | `P:PROMPT_FOLLOWUP1.txt`；`P:PROMPT_ADDENDA.md` 第 8 条 |
| 原生 sampler 实测 | `P:fu1/probe/native_sampler_probe.json`、`probe.log`、`gpu_{before,after}_probe.txt` |
| 12 个 epoch 对照 | `P:fu1/cmp12/native/`、`wrapper/`（各含 `steps.jsonl`、`epochs.jsonl`、`order.jsonl`、`state_epoch_XXX.pt`）、`native_vs_wrapper.json`、`code_sha256_at_{launch,end}.txt` |
| 脚本 | `P:fu1/native_ref.py`、`compare_native.py`、`run_native.sh`、`make_v2_code.py`、`make_v2_tests.py`、`make_v2_smoke.py`（v2 文件由旧版经逐处字符串替换生成，可复核）、`closing_checks.sh` 与其输出 |
| 代码差异 | `P:fu1/diffs/*.v1_to_v2.diff`（封装、简单模型、两份测试、比较脚本、冒烟驱动） |
| 修订后的实现 | `P:impl_v2/` |
| 单元测试 | `P:tests_v2/`：三份脚本、三份结果 JSON、三份日志、`sha256_after_try1.txt` |
| 冒烟重跑 | `P:smoke_v2/`：`frozen_code_sha256.txt`、`runs/`、`logs/`、`compare/`、`code_sha256_at_{launch,end}.txt`、`cache_sha256_size_mtime_{before,after}.txt`、`gpu_{before,after}.txt` |
| 快照比对 | `P:snapshots/*fu1_{pre,post}*` |
| 依赖清单附加文件（人工决定第 9 条） | `P:item1/dependency_manifest_addendum_fu1.json` |
| 一处说明的直接核对 | `P:fu1/zero_sign_check.json`（脚本 `finish_fu1.py`） |
