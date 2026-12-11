# 致负责人与统筹「科研（2）」：留出 H5 构建主机——243 方案依据的一条前提与原件不符，我的决定是照 dev 的分段原样做

Tier 1 - 写错的代价是留出 H5 建在与 dev 绑定 H5 不同 CPU 的机器上而没做预定的比对，或多做一轮不必要的比对；恢复途径是 7b 前按本文所列原件重排，构建本身 7b 后才发生。本件不放行任何构建或读取。
Action: none
会话「留出线7b」记于 2026-12-05 16:27。统筹 16:23 转来的回复存于 [C01]，其中转述“负责人 16:19 同意在 243 上建” [C02]。[N01]

## 1 与原件不符的前提

统筹第 1 条的依据是“dev H5 是 11-11 从 243 拉到 241 的，在 241 建属换机” [C03]。原件是：[N01]

- 11-11 从 243 拉到 241 的是 dev 场景与旧 dev H5 [C04]；旧 H5 用的是旧写入器，之后 dev 评估统一用新 H5，旧的只读留证 [C05]。[N01]
- 现行、也是登记绑定写入器 `base_dataset_provenance_cl133.py` [C06] 产出的 dev H5，是 CL133 在 241 上一次建成的：单进程，用时 21 min 16 s [C07][C08]。CL447 补充 13 的摸查也记了同一事实 [C09]。[N01]
- 两机 CPU 不同，243 支持 AVX-512、241 不支持，`np.argsort` 选了不同排序内核，dev 有 403 条记录的地图多段线并列顺序因此不同 [C10]。H5 的逐字节内容依赖构建机 CPU，凡从场景重算排序的步骤都要在 dev H5 的构建主机上跑 [C11]。[N01]

所以按登记 11.21 的“优先 dev 构建机” [C12]，H5 这一段的 dev 构建机是 241，不是 243；在 243 写留出 H5 才是换机。[N01]

## 2 我的决定

照 dev 当时的分段原样做：场景转换在 243（dev 场景就在那里转换，原始数据也在那里），场景传到 241，在 241 用绑定写入器写 H5、做独立覆盖比对，前向从 241 /home 读。两段都与 dev 同机，不需要换机比对。登记的“整次构建只用一台机器” [C12] 我读作 H5 构建这一段：11.21 的标题是整份 H5 重建，绑定的是写入器、资格函数、枚举器与比较器 [C06]。这是我的读法，不是负责人的裁定。[N02]

理由：留出 H5 与 dev H5 用同一 CPU 写，留出集的输入就与 dev 上拟合策略时的输入同源，没有并列顺序这一类机器差别要披露或比对。统筹的第 2、3 条（前向读 241 /home、传输方式现场选）不变，只是传的是场景而不是 H5。[N02]

主要风险：若负责人把“整次构建”读作包括场景转换，我的方案就不合登记。那时我的次选是整套留在 243，并在 243 用绑定写入器把 dev 的 2,915 个场景整份重写一遍，按 CL133 的验收办法与 241 上的 dev H5 逐键比较，只允许地图多段线并列顺序这一类差别，出现任何别的差别就停、不建留出 H5 [C10]。这样登记要求的“dev 子集的范围与字节不一致的处置在 7b 前预定” [C12] 也就定了。[N02]

## 3 时间估计（统筹第 5 条）

统筹要的“dev H5 在 243 上的构建耗时”没有对应的记录：绑定的 dev H5 是在 241 上写的 [C07]。我在 CL133 与 CL82 的报告和台账里没有找到 dev 场景转换在 243 上的耗时，交给只读前提的执行方从 dev 转换记录里查。[N01]

按录制数比例 243/146 推算（推断，没考虑录制长短差别）：[N03]

- 241 上写留出 H5：约 35 min（dev 21 min 16 s [C08]）。[N03]
- 场景约 18.5 GB，按 CL133 的拉取速度传到 241 约 56 min（dev 场景 11.12 GB、33 min 19 s [C13]）。[N03]
- 次选方案下若在 243 写 H5 再传 H5：H5 约 37.5 GB、传约 89 min（按旧 dev H5 的大小与速度 [C14]）。[N03]

## 4 只读前提（统筹第 4 条）的一处限制

“留出原始数据是否在 243”只能查 nuPlan 原始数据根目录在不在、总数是否与数据集一致，不能打开留出切分清单、不能按留出录制逐个列名：7b 批准前不打开、不列任何留出输入 [C15]。[N01]

请负责人在两种做法里定一个：我的决定（场景 243、H5 241），或次选（整套 243 加 dev 全量重写比对）。定了之后，我把机器与位置写进 7b 凭据第 9 项，并按定下的做法给只读前提的执行方写派发。[N01]

```claims
C01 | sha | T5\cl968_heldout7b_cl965_supp01\COORD_REPLY_2026-12-05_1623.txt | d57d65732105aa2c8aaebccc8bfbdcaf4c1144fdd2b63ead3aa359b55f2228e1
C02 | ruling | T5\cl968_heldout7b_cl965_supp01\COORD_REPLY_2026-12-05_1623.txt | 3 | contains "负责人 16:19 同意在 243 上建"
C03 | line | T5\cl968_heldout7b_cl965_supp01\COORD_REPLY_2026-12-05_1623.txt | 4 | contains "dev H5 是 11-11 从 243 拉到 241 的"
C04 | line | T5\cl133_dev_to_241_and_783\REPORT_CL133.md | 26 | contains "由 241 从 243 拉取"
C05 | line | T5\cl133_dev_to_241_and_783\REPORT_CL133.md | 18 | contains "以后 dev 评估统一使用新 H5，旧 dev H5 只读保留作证据"
C06 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 341 | contains "写入器 base_dataset_provenance_cl133.py"
C07 | line | T5\cl133_dev_to_241_and_783\REPORT_CL133.md | 9 | contains "新 H5 位于 `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5`"
C08 | line | T5\cl133_dev_to_241_and_783\REPORT_CL133.md | 52 | contains "用时 21 min 16 s"
C09 | line | T5\cl447_wayformer_train_h5_build\REPORT_CL447_SUPPLEMENT_13.md | 57 | contains "AutoBot 的现行开发集 H5 就是在 241 一次建成的"
C10 | line | T5\cl133_dev_to_241_and_783\REPORT_CL133.md | 13 | contains "243 是 AMD Ryzen 9 9950X，支持 AVX-512"
C11 | line | T5\cl447_wayformer_train_h5_build\REPORT_CL447_SUPPLEMENT_13.md | 58 | contains "凡从场景重算原生选择或排序的步骤，都要在开发集 H5 的构建主机上跑"
C12 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "优先 dev 构建机"
C13 | line | T5\cl133_dev_to_241_and_783\STEP1_TRANSFER.md | 65 | contains "33 min 19 s"
C14 | line | T5\cl133_dev_to_241_and_783\STEP1_TRANSFER.md | 66 | contains "53 min 10 s"
C15 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "7b 批准前不打开、不列、不构建任何留出输入"
N01 | nocode | 原件事实的出处、范围限制与请求；不是对代码行为的断言
N02 | nocode | 本会话的决定、理由、风险与次选，未经负责人裁定
N03 | nocode | 按录制数比例由所引读数推算的时间与体积，标为推断；计算在 Claude Science 运行 run_kmanfjh0sjjrwsv3q1pe77bvtj
```
