# CL820 派发：在 118 上用 MTR 部署的加载程序从 lab drive 读真实数据测速

级别 1 - 写错的代价是按错的加载速度决定 WOMD 的 MTR 数据放不放 lab drive；恢复途径是重测，本派发不占卡、不训练、不动任何现有运行。
Action: read-only
写于 2026-12-01 00:39，CL776 审查会话（118 与 lab drive 线），skills 发布 `T5\cl635_skills_release_active`。收件：交出 `D:\Codex\2026-10-23\task-5\cl815_labdrive_speed\exec\DELIVERY_CL815_LABDRIVE_SPEED_20261201.md` 的执行会话 [C01]。负责人发出本派发即为批准。写入目标：118 上 `/home/thsxw/cl820/`（环境与本地对照副本，合计不超过 15 GiB）；lab drive 上 `/home/thsxw/labdrive_home/cl820_sample1024/`；本机 `T5\cl820_labdrive_loader\exec\`。可能的花费：无 GPU。

## 0 这份工作支持什么

CL815 测的是人造的随机 431,518 B 读取：随机读只有 6–9 MB/s，顺序读约 110 MB/s [C01]。训练实际怎么读，取决于加载程序和读取顺序，所以要用真实的程序和真实的数据再测一次。审查方的把关记录 [C02] 说明了理由。

## 1 输入（第 1 步核对，不符就停）

- 数据：CL722 补充 04 留下的 1,024 行 nuPlan 训练子集（`sample1024/0.h5` 与 `file_list.pkl`，方案乙 768，lzf）[C03]。142 上 `/tmp3/thsxw_cl722_mtr_trial_20261128/sample1024` 与 241 上 `/home/thsxw/cl722_supp04_20261129/sample1024` 各有一份 [C04][C05]。两个文件的摘要从 `T5\cl722_mtr_trial_dispatch\records\supp04_20261129\` 的原始记录里读，不要手抄；到达后的摘要必须相同。
- 加载程序：`T5\cl722_mtr_trial_dispatch\trial_data.py` 的 `ExistingTrainingCache` 及其 collate [C06]，以及它依赖的路由包 [C07]。参照做法是 `supp04_decode_142.py` [C08]。这个脚本的守卫是为 142 写的（核对 142 上正式 Wayformer 的进程号），你另写一份 118 版的计时脚本，但加载类、768 折线、批 64、prefetch 2 都不改。
- lab drive 的挂载仍是负责人挂的 `/home/thsxw/labdrive_home`。不卸载、不重挂、不输入密码；挂载断了就停下问负责人。
- 搬运路线由你选（本机中转，或沿用 CL776 的代理转发条件 [C09]）。

## 2 要测的

1. 在 118 上 `/home/thsxw/cl820/` 里装起能运行这个加载程序的 Python 环境，只用 CPU，与 142 的 MTR 环境同一版本的 torch 与 h5py（142 用的是 `/home/thsxw/cl464/venv310` [C10]）。装不起来是工程问题，你自己解决；动用 sudo 或系统目录就停下。
2. 子集放两份：lab drive 上的 `cl820_sample1024/`，以及 118 本地的 `/home/thsxw/cl820/sample1024/`（对照）。
3. 每份各测两种读取顺序：
   - 文件顺序（`shuffle=False`，与补充 04 的做法相同）；
   - 打乱顺序：用固定种子的随机排列读全部 1,024 行。
   每次都是 8 个 worker、批 64、prefetch 2、只用 CPU。
4. 两个训练同时读的情形：在 lab drive 那份上，同时起两个上面那样的加载进程（共 16 个 worker），两种顺序各测一次，报合计 samples/s。
5. 每次测量前都要保证子集不在 118 的页缓存里。办法由你定，但要用一次“不清缓存直接重读”的对照，证明这个办法确实起了作用。每项测两轮，两轮之间至少隔 10 分钟。
6. 报：samples/s、ms/sample、每个 worker 的 CPU 秒数、测量时 `eno1` 的接收字节数 [N02]。

**数据规则（与补充 04 第 1.3 条相同）[C11]**：读出的样本只在内存里解码成张量，用完即丢；不打印、不保存任何数值，只记录行数、时间与资源读数。这是训练集产物，训练步骤本来就会读它。

## 3 判读（审查方写在测量之前，待负责人确认）[N01]

依据：方案乙每条样本的计算时间约 10.6 ms，即每个训练至少需要每秒 94.3 条 [C12]。取正式 MTR 训练将采用的那种读取顺序；这个顺序在把关时如果还没有定，就按打乱顺序判。
- 两个加载进程合计不低于 189 条/秒：WOMD 的数据放 lab drive，两张 4090 同时训练。
- 单个加载进程不低于 94.3 条/秒，但两个合计达不到 189：lab drive 上一次只训练一颗。
- 单个也达不到 94.3：不用 lab drive。

## 4 科学约束（不可变）

- 不读任何真值、标签、开发集或留出集的分数；数据规则见上。
- 不占卡，不启动 GPU 进程；整个过程把 CUDA 设为不可见。
- 不删、不改、不移动任何已有文件；不碰 142、241 上的任何运行与目录（只读取子集一次用于搬运）。
- 不碰别人的进程，不 sudo，不挂载、不卸载。

## 5 验收（审查方列性质，执行方写验收计划，随交付回来）

按纪律 C 节写验收计划，第一次运行前记下计划摘要 [C13]。
- P1 每次计时读取都没有命中 118 的页缓存。必须失败的情形：刚读过、不清缓存再读，那次的数被当作结果。
- P2 计时用的是 `ExistingTrainingCache` 与它的 collate，参数为 768、批 64、prefetch 2、8 个 worker。必须失败的情形：换了加载类或改了其中任何一个参数。
- P3 每次都读完全部 1,024 行，打乱顺序是一个真正的随机排列。必须失败的情形：行数不足，或排列与文件顺序相同。
- P4 两地的子集摘要都与补充 04 记录的相同。必须失败的情形：任一摘要不同。
- P5 全部写入都在第 0 节点名的写入目标之内。必须失败的情形：命令记录里出现写到点名目录之外的命令。

## 6 授权与停下

- 工程问题在约束内自己解决，事后记录；纪律 E 节适用 [C13]。
- 停下照纪律 A 节。另外：挂载不在或中途断开、需要密码、需要 sudo，就停下问负责人。
- 子代理与工作流可以用：代理的结论不直接采用，进交付的每一点由保存的脚本重新得出；交付附代理工具调用的范围记录；代理同样受纪律 D 节约束 [C13]。

## 7 交付

`T5\cl820_labdrive_loader\exec\DELIVERY_CL820_LABDRIVE_LOADER_<日期>.md` 一份。内容：第 2 节各项的结果表（附原始日志路径）、缓存办法及其对照、环境清单（Python、torch、h5py 版本与占用空间）、验收计划与结果、纪律 C 节的前提文件节与破坏性命令扫描、所有脚本的路径与 SHA-256。不需要你给建议。交付后停下 [N02]。

```claims
C01 | sha | cl815_labdrive_speed\exec\DELIVERY_CL815_LABDRIVE_SPEED_20261201.md | ef01168307da372011d617d1d3c6e89f14da2311b10e2e28127396445b80ce74
C02 | sha | cl820_labdrive_loader\GATE_CL815_LABDRIVE_SPEED_r2.md | 00e8dece2573e202fa6e6f65b7323041cd8c74341d0db755b55d686c1147d77f
C03 | line | cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_04_20261129.md | 79 | contains "The same 1,024-row nuPlan subset landed and passed both digest checks"
C04 | line | cl722_mtr_trial_dispatch\supp04_decode_142.py | 25 | contains "root = TASK / 'sample1024'"
C05 | line | cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_04_20261129.md | 79 | contains "/home/thsxw/cl722_supp04_20261129/sample1024"
C06 | sha | cl722_mtr_trial_dispatch\trial_data.py | 3d6af5d10f212456a44d0daf58eb6ee7c7d8b57883e2dc4b8c21f0ffffa3a393
C07 | sha | cl722_mtr_trial_dispatch\trial_import_route_r4.py | 8310fde5bb6c16aa2c96d73a9ae395bee7a1d769b0537e9fa0b08328160ef0b8
C08 | sha | cl722_mtr_trial_dispatch\supp04_decode_142.py | e2e5ec137783c16b7c67b8b998f3e03c02ad4d1f053b15e87b536d1233cc7f89
C09 | sha | cl722_mtr_trial_dispatch\RULING_CL722_DIRECT_ROUTE_TRY_r2.md | 38c81ce4a570d6f906e16c8c64b739f86b11feb69d7f479849c7f2d68553f917
C10 | output | cl776_server118_survey\exec\records\item1_mtr_environment_size_142.txt | regex 7.7G\s+/home/thsxw/cl464/venv310 | exactly 1
C11 | line | cl722_mtr_trial_dispatch\DISPATCH_CL722_SUPPLEMENT_04_COMPRESSION_ROUTES_241_r2.md | 15 | contains "Records are decoded into tensors in memory and discarded"
C12 | line | cl722_mtr_trial_dispatch\GATE_SUPP04_AND_DECISIONS_MAP_SCHEME_WOMD_HOST.md | 27 | contains "decoding keeps up with 10.6 ms per sample"
C13 | sha | cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 判读规则是审查方事先写下的决策规则，不是对代码行为的断言
N02 | nocode | 交付格式要求，不是对代码行为的断言
```
