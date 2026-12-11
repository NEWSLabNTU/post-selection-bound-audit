# 第6批隔离 index-only → AutoBot 接合：本机契约阻塞

状态：BLOCKED_LOCAL_CONTRACT_BEFORE_SSH_DEPLOYMENT。

本轮只核对本机现有源码、完整哈希、冻结第6批名单和 CL51b 原始读回。没有建立 SSH、部署、启动测试调度器、运行 C/E CLI、预占、转换或生成 H5。服务器目录是否存在、服务当前状态、实时空间及账目均未查询。不是运行失败或权限拒绝，也没有执行结果不确定的服务器操作。

## 已核输入

第6批24个 recording / 3532个场景；冻结门控24个锚点，AutoBot 859个目标三元组，预期ego训练目标21个，场景级sdc映射24个。数字来自实际冻结名单/期望文件，不是实测门控结果。源码和名单的完整SHA及路径见 LOCAL_CONTRACT_EVIDENCE.json。

## 精确接口冲突

C index-only 在新隔离目录写索引，但复用原 recording 场景，不复制场景：
- index_payloads.py:122 用原场景所在目录相对新 index_root 生成 mapping。
- :123 把原场景绝对 path 保留在 scenes。
- :130 写入 scene_manifest。
- index_only_entry.py 要求新索引与原批次目录不重叠，ISOLATION 输出必须位于隔离根。

E 原生 writer 的 native_inputs 要求：
- run_dynamic_autobot_sample.py:193–195：scenario_root 必须恰是 batch_artifact_root，或其直接子目录 index。
- :135–138、:143、:204：manifest 中每个场景的解析后路径都必须在同一个 batch_artifact_root 内。
- :127–131：symlink/reparse 和 hardlink 不能作为替代。
- :389 先执行 native_inputs，:403 才构造 LedgerClient。

本次新索引必须位于：
/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_D_batch6_index_gate_native_v0_1_attempt1/

而 CL51b 既有成功 index-only 的3532条 scene_manifest 仍引用：
/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0006/scenes/recordings/...

例如第一条场景的完整路径和原 manifest SHA 已逐字保存在 JSON。这是已取回文件内容，未重新查询服务器或重算场景 SHA。

因此，把 batch_artifact_root 设为新索引或其直接父目录，原生产场景会在边界外；把它设为共同 PROJECT 根，则新隔离 scenario_root 又不是 PROJECT 或 PROJECT/index。现有字段不能同时合法表达新索引根与原只读场景根。这是静态代码与实际原索引路径共同证明的契约冲突，不是本轮实际触发的异常。

## 停止边界

授权明确要求“若现有接口不能合法满足该预算/隔离模式，停止报具体接口，不改源码”。本轮按此停在部署前，没有改 C/E/SDK，没有复制场景、改路径、造 symlink/hardlink、改模式或生成批准去绕过检查。

尚未执行：新索引5文件生成、同次 VALIDATED_INDEX 绑定、原生 H5/checker、阶段耗时、实际提交/预占/终态、现场四预算闸与生产前后摘要。旧 CL51b 的索引成功不能计为本轮 C/E 接合成功。

待父会话协调：现有 E 单一 artifact root 契约与 C index-only 外部只读来源的接口冲突。D 不在本轮实现或尝试修复；需要明确解决契约后再给新的有界执行指令。本轮不作生产放行判断。
