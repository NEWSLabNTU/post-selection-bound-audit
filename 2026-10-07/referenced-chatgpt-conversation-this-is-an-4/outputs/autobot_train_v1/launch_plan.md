# 阶段B启动方案（阶段A只准备）

四项同时成立才允许启动：阶段A通过；A5无缺项；质量集城市核验规则已冻结；用户在对话中明确写“授权阶段 B”。目前没有B授权。授权原文届时存为本轮 `B_AUTHORIZATION.json`（user_text、city_rule_frozen），阶段A不创建此文件。

执行目录 `/root/autodl-tmp/autobot_train_v1/`，冻结入口 `/root/autodl-tmp/autobot_prep_v1/impl_v2/train_wrapper.py`。只调用原入口，不改代码。正式规格 `formal_spec.json` 原样复制自data_check，27训练单元、8验证单元、8,819训练样本、218验证窗口，无子集。五次运行预期次序位于 `A4/expected_order_<name>.json`，覆盖100轮。

串行顺序：autobot、gate_lr1e-3、gate_lr3e-4、noagent_lr1e-3、noagent_lr3e-4。全部100epoch、batch128、每5epoch评估、评估batch1。AutoBot不传lr，使用原配置0.00075；两个简单模型各用0.001、0.0003。优化器及日程复用冻结实现。默认不保存全部100个epoch的完整状态；C4重放使用已有keep-epoch-states保存46至50。

授权后启动方式（阶段A不执行）：

```sh
cd /root/autodl-tmp/autobot_train_v1
nohup bash run_all.sh > logs/B_driver.log 2>&1 < /dev/null &
```

启动PID需立刻记录在本轮logs/pids.jsonl。串行驱动另记录各训练子PID，任何运行非零返回、读取次序差异或数值异常均停止后续运行。每次运行开始前核对代码、全部缓存、GPU无其他计算进程、磁盘预算。已有完整B_COMPLETE回执的运行不重跑；已有未完成运行必须有记录的工程中断及恢复决定，不能把数值/代码错误自动当作工程中断。

日志在logs及runs/<name>，checkpoint、步骤、次序、评估文件保留。预计五次运行约7.4小时是前轮小样本外推，未实测正式训练，不是完成时间保证。阶段C另需GPU重放与认证时间。B全部成功后，由执行会话继续已授权的C1至C7；B完成标记不等于C完成。

## 写出顺序（读冻结代码）

`train_wrapper.py::main`：每步结果先保存在内存recs；epoch结束后调度器step，依次追加steps.jsonl → order.jsonl → epochs.jsonl → 检查状态有限性。评估轮写eval_epoch_XXX.npz → 追加eval_history.jsonl → build_checkpoint → 原子写last.pt → 原子写ckpt_epoch_XXX.pt → 如启用keep-epoch-states写state_epoch_XXX.pt。epoch计时先存在内存，整个运行成功退出时才写timing.json或timing_resume.json。

因此实际顺序是last先于评估checkpoint，不能沿用其他版本的写出顺序。各checkpoint临时文件先写.tmp，再replace；JSONL可能留下不完整末行，不能把它算成已完成记录。run_meta_resume_eK.json保留恢复信息。

## 恢复边界与回滚

冻结入口只从run/last.pt恢复，先要求已存在，并断言order_sha、model_kind、sampler及eval_history的epoch序列。它追加日志，不自动截断；不得直接在有超前记录的目录执行resume。

`code/recovery.py`先在last及评估checkpoint中找可加载、状态完整且日志/评估一致的最大epoch k。完整记录需要69×k个有效步骤、1至k连续epoch和次序，以及5、10…k的评估记录/输出。没有可用完整边界就停止。首先复制整个运行目录到本轮interruptions并记录SHA清单，副本此后只读。再把有效JSONL截到k，删除本轮运行目录中k之后的评估、checkpoint、epoch状态和.tmp，保留副本；把选中的完整checkpoint原样复制为last.pt。

核对冻结代码及缓存后，用原命令加--resume。恢复后核对步骤、epoch、评估无重复，全部读取次序匹配预期；若现场副本保留更晚的完整输出，重算后逐位比较。不能修改原有研究目录。

计时限制：冻结封装不逐步落盘，突然中断时未提交epoch中已经执行了多少更新，以及精确的逐epoch耗时可能无法恢复。已提交日志可计有效及可识别的回滚步数；不能观察到的部分标“无法判定”，以启动/退出外部记录给出耗时范围，不把它写成零。不为取得这些数字修改冻结封装。多次中断若额外副本超出一次副本预算，重新核算磁盘再恢复，不删除存档腾空间。

## 阶段C材料与操作

C3：保存的eval_epoch_XXX.npz包含ids、float32轨迹/概率、float64窗口指标。重新评估时逐位对照。C4：评估checkpoint与last使用同一ck对象，完整包含模型、优化器、调度器、四类随机状态、epoch、global_step、eval_history、order_sha与sampler设置；在新重放目录复制epoch45checkpoint为last.pt，复制run_meta并截断辅助日志到45，保持原规格哈希。

冻结入口支持--stop-after 50，可与--epochs 100 --resume --keep-epoch-states一起使用。因此无需靠外部终止进程来停在50。它保存46至50的状态，可与原epoch50checkpoint、损失、次序及评估逐位比较。GPU状态恢复以既有冒烟及C4为证据；阶段A只核验CPU加载、断言和CPU状态恢复，未在CPU模拟CUDA恢复。

研究指标只在最后一节报告。质量集不在本轮访问，城市规则只登记为已收到10.4。52950本轮没有写入。
