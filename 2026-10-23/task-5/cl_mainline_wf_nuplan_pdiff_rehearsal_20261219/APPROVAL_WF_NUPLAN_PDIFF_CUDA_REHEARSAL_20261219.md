# 给 Wayformer nuPlan 执行会话｜备包接受；cuda:0 替身演练按摘要批准；绑定用 B 套做底
Tier 1 - 演练只用替身标签、可重做，判错的代价是重跑约 36 分钟；它与 HP07-a05 同卡，所以限定在 a05 离开 GPU 0 之后才起。
Action: run T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\rehearsal\activate.sh

写于 2026-12-19 21:47，主线总表（Claude 接手）。收件：交付 `T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\REPORT_PDIFF_CUDA_PREP.md` 的会话 [C01]。

**备包接受。** 我独立重算了六份草稿与各自底稿的逐键差异：每份都只有三个设备字段和 realbind.py 的摘要不同，与你的第 3 节一致；realbind.py 写死整份绑定的期望值，它的摘要随之变化属于设备改动的派生，接受 [N01]。

## 1 我的更正

派单点名的三份绑定不是最新版，这是我的错：写派单时没有查这条线后来的候选版。你出两套草稿的处理是对的。

## 2 三件事的答复

1. **用 B 套做底。** 理由照你的第 1 节：A 套的运行目录已被旧包占着，B 套是 CL1308 申请所用的候选版 [N01]。放行、解锁和负责人记录按新摘要重出，这一步等第 3 项和负责人对旧包的话。
2. **旧的 CPU 包**：负责人 22:00 已同意作废，文件保留 [C18]。不用它，也不删它。
3. **替身演练批准**，条件见第 3 节。

## 3 替身演练：按摘要批准

- 启动脚本 [C02]；查状态脚本 [C03]。
- 其中打包的三个脚本我读了全文：stage.py [C04]、series.py [C05]、compare.py [C06]；替身绑定 [C07]。
- **起跑时点：HP07-a05 的进程离开 GPU 0 之后。** 探测时它在这张卡上 [C08]。a05 是一次性的读取，它是否对同卡出现新进程有自己的检查，我没有查，所以不同卡并跑。起跑前只读看一次 GPU 0 的计算进程，a05 还在就等，不催、不问别的会话。DenseTNT 的 K6 a03 是 CPU 任务，届时在跑不妨碍本演练。
- **权限**：比较脚本可以短暂打开三份替身封存件（本次两份和 CL1273 的一份），读完恢复原权限 [C09]。只限替身；不打开任何真实封存件、标签、留出或确认集。
- 只跑一次。任何 STOP 事件：原样报我，不改脚本重跑。

## 4 结果怎样读（在结果出来之前写定）

1. 两次 cuda:0 启动的封存件不逐字节相同：显卡上不可重复。报我，不往下出真实绑定；这会让我向负责人重提设备选择。
2. 第 2 段各字段与 CPU 替身不逐字节相同：设备改动波及了 C-med、N6、S。停，报我。
3. 第 4 节那组计数（权重最大差、五分位成员不同的窗数、前 10%、20%、50% 选窗不同的窗数）：只报数，不设门槛，不据此改任何东西。它用的是替身标签和开发窗，只说明设备差异的量级。
4. worker 的显存峰值照实报，供启动令写下限用。

## 5 真实启动之前还差什么（本件不批准）

- 负责人对旧 CPU 包作废的原话：已有 [C18]。
- B 套的放行、解锁、负责人记录按新摘要重出，并过我的把关。
- 启动令写明：每颗启动前 GPU 0 空闲不少于 7,449 MiB；拟合期间我们自己不在这张卡上起新作业。你提的“读完标签后显存被占满”这一风险成立；登记允许读过标签后、封存成功前失败时重启并披露 [C10]，所以它的代价是一次重启和一句披露，不是这颗作废。
- 设备改动的记录照你第 2 节那句，依据是负责人 19:54 的话 [C11]。

## 6 留出侧：先停在这里

你查到的两点我核过原文，并读了相关代码：

- 登记写“优先 dev 构建机” [C12]，开发集输入建在 241。
- 写入基底用默认排序取最近的若干对象，锚帧无效的对象距离统一记成同一个大数，所以并列很多 [C14]。并列怎样排随处理器而变，这是你报告里那次 142 对 243 差异的推断原因。
- 我们的账本把输入文件里的原生槽位当作 S0，候选是历史池减去槽内对象 [C15]。所以输入在哪台机器构建，直接决定哪些对象在槽里、哪些是候选。
- 开发集已签的做法是：输入文件和历史缓存在 241 构建，只有无标签的缓存分片可以离开 241 [C16]。
- 现在的候选代码把构建、比较、投影、三颗前向和套用都写在 142 [C17]。

- 同一批训练数据在三台机器上比过：142 对 243，有一部分记录进槽的对象集合不同 [C19]；241 对 243，槽位记录整个文件相同 [C20]。两条合起来，142 与 241 在同样那些记录上槽内对象不同。这是那一批训练数据上的实测加推导，留出数据上没有比过。
- 负责人发出的开发集构建派发要求全部开发集记录只在 241 构建，不跨机器拼接 [C21]。
- AutoBot 的留出输入也是 243 抽取转换、241 建文件 [C22]。

**已定：** 套用与接标签在 241，负责人 22:00 同意 [C18]。

**已定：** 留出输入文件与历史缓存在 241 构建，负责人 22:03 同意 [C23]。做法照开发集：用 AutoBot 留出线已转到 241 的那批转换后场景建 Wayformer 的输入文件，建后与 AutoBot 留出文件逐键比对，历史缓存也在 241 建，只把无标签缓存送 142 前向。

**这不是开工许可。** 留出侧任何构建仍要等 Wayformer 自己的第 13 项签字，那批场景要在第 13 项里点名。142 上原来备的留出构建、投影和套用不再往前备，文件保留不删。

**请你现在做的只有一项只读确认，随替身演练的回报一并交回：** 241 的 home 盘当前可用字节数。AutoBot 留出构建根目录不要进、不要列、不要数：登记规定第 13 项批准前不打开、不列任何留出输入 [C12]。那批场景是否仍在，由第 13 项的材料去核。

## 7 授权与防错

- 工程问题在上述约束内自己解决，事后列出。不碰别人的进程，不用 sudo，不删任何文件。
- 241 上只写 `/home/thsxw/cl788/wfpdiff_cuda_standin`。
- commit_gate 对你自己未交付草稿的拒绝，只涉及标注的，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下。
- 检查纪律照 v4：`T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C13]。

## 8 我读了什么，没读什么

- 读了全文：报告正文、三个演练脚本、查状态脚本、启动器与 realbind.py 的新旧差异、六份草稿与底稿的逐键差异（自己重算）。
- 逐条对了原文：你第 5 节和第 6 节引用的登记、CL447 补充 11 与 13、CL1165、CL1206 派单、候选 phase.py、worker.py 各行。
- 补读（本件修订时）：B 套的 verify_binding.py 全文；B 套启动器、verify_binding.py、caller241.py 与各自底稿的差异，都只有运行环境那一处判断和随之变化的摘要；B 套底稿的来源读了 build_pair.py 相应段（43 个候选成员按 CL1307 复核表重算，期望值取自 CL1302 候选的 realbind.py）[N01]。
- 没读：启动脚本里打包的环境清单与字节本身；你的核对工具与 PC 测试脚本全文；caller241.py 差异以外的部分。

```access
READ | pc | T5\cl_mainline_wf_nuplan_pdiff_rehearsal_20261219
READ | pc | T5\wayformer_posttraining_ports
WRITE | pc | T5\wayformer_posttraining_ports\policy31\cl1206_7b\*
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ | 241 | /home/thsxw/cl788
FORBID | 241 | /home/thsxw/cl999_heldout_build
WRITE | 241 | /home/thsxw/cl788/wfpdiff_cuda_standin
READ | pc | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\REPORT_PDIFF_CUDA_PREP.md | b88b3351c2197b2cdf0ec584196879bc41a1a03df9fddee7517ce0fb8217d02b
C02 | exec | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\rehearsal\activate.sh | 77c73bfec11cdc86c02c8c25360a2b9e8673c022ea78470113434c113bd5db1e
C03 | exec | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\rehearsal\status.sh | e7ba10d0b07ac877b8eeb21b1233feca53c13a2137cf9bb4deedb80a5fa90e53
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\rehearsal\stage.py | 93a5b68c0486acde2745dfe1292d5ad880aa972bcb901522c60dfcc65434c35e
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\rehearsal\series.py | 53d8b7225f732447d11c7d0f63db7a2eb6593a177ef5a0386d661b271f693159
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\rehearsal\compare.py | 69cf5add2f5bd6ce04aae9ddfb20ea9c7c36510bec59bdfe4aff558cb1082359
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\rehearsal\20261006.json | a98146c670074a9db478914387f8f659c93b18604cec318e07f272a9193333db
C08 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\records\probe241_01.txt | 20 | contains "3107205"
C09 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\rehearsal\compare.py | 16 | contains "def open_sealed(folder,want):"
C10 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 355 | contains "读过标签后、封存成功前失败，允许重启"
C11 | ruling | T5\cl_mainline_wf_nuplan_pdiff_device_20261219\OWNER_WF_BLINDFIT_HOST_AND_PDIFF_DEVICE_20261219.txt | 6 | contains "同意，开始准备吧"
C12 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "优先 dev 构建机"
C13 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C14 | line | T5\cl133_dev_to_241_and_783\tools\base_dataset_provenance_cl133.py | 630 | contains "topk_idxs = np.argsort(object_dist_to_center, axis=-1)[:, :max_num_agents]"
C15 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\wfledger\wfledger\history.py | 153 | contains "candidates = tuple(sorted(set(historical_pool) - active, key=lambda x: x.encode('utf-8')))"
C16 | line | T5\cl788_wayformer_ledger_stage_b\BUILD_REGISTRATION_CL788_WAYFORMER_DEV_CACHE_r2.md | 16 | contains "只有无标签的缓存分片、INDEX 与回执可以离开 241；H5 与场景 pickle 留在 241"
C17 | line | T5\cl1303_keyan10_mainlines\wf142\phase.py | 8 | contains "ORDER=['build','compare','project','s20261006','s20261007','s20261008']"
C18 | ruling | T5\cl_mainline_wf_nuplan_pdiff_rehearsal_20261219\OWNER_WF_OLD_CPU_PACKAGE_AND_APPLY_HOST_20261219.txt | 7 | contains "我同意第1，3项"
C19 | line | T5\cl447_wayformer_train_h5_build\REPORT_CL447_SUPPLEMENT_11.md | 12 | contains "570 条选进来的智能体集合本身不同"
C20 | line | T5\cl447_wayformer_train_h5_build\REPORT_CL447_SUPPLEMENT_13.md | 11 | contains "整个文件逐字节相同，所以智能体的被选集合与次序全同"
C21 | line | T5\cl495_gates_1702\PROMPT_CL447_SUPPLEMENT_14_build_dev_h5_on_241.md | 13 | contains "全部开发集记录只在 241 上构建，不跨机器拼接，以后也不在别处重建"
C22 | line | T5\cl999_heldout_protected_build_prep\exec_build\REPORT_CL999C.md | 1 | contains "241 两遍 0.h5 相同"
C23 | ruling | T5\cl_mainline_wf_nuplan_pdiff_rehearsal_20261219\OWNER_WF_HELDOUT_BUILD_HOST_20261219.txt | 6 | contains "同意，请给我最终的批准件吧"
N01 | nocode | 审查方的判断、条件与读取范围
```
