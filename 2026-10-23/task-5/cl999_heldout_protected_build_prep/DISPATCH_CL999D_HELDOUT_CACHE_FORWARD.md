# CL999D 派发：留出决策时缓存、三个系统的无标签动作账本与逐窗属性文件（241，GPU0）

Tier 2 - 判错的代价是套用读到与登记不符的缓存或账本，丢的是 GPU 时间与一次重跑；恢复途径：H5、场景与检查点都不改，缓存与账本可在新目录重建；本派发不读任何未来真值。
Action: run cache_build.py [C01] ledger.py [C02]
写于 2026-12-08 00:20，会话「留出线7b」。收件方：执行会话「留出H5前提」，最近交付 `T5\cl999_heldout_protected_build_prep\exec_build\REPORT_CL999C.md` [C03]。负责人说 241 的 GPU0 现在可以用，要现在派 [C04]。规格第 6 节第 2 项是本步的依据 [C05]；受保护构建的产物与摘要见追加记录 [C06]。[N01]

## 0 要守的约束

- 缓存只用已登记的 CL131 工具，它只读 H5 的白名单字段，不读未来、轨迹类型与难度 [C07]。CL131 的已绑模块一个不改。[N01]
- CL131 的缓存命令行只收 dev、train、synthetic 三种 split [C08]。规格要求留出走明确获批的 7b 入口，不改名冒充开放 split [C05]。所以另写一个薄入口：先核已签批准记录与签署记录的摘要 [C09][C10]，再原样调用缓存工具的构建函数，split 写 `ho7b`（补充 02 定的名字 [C11]）。账本工具从缓存表头取 split [C12]，不需要另写入口。[N01]
- 窗口集合等于受保护构建的合格安全键（4817 个，全部合格）[C13]，不增不减。[N01]
- 缓存表头里的 H5、provenance、场景清单摘要，必须分别等于构建回执里的 0.h5、provenance 与实际输入清单摘要 [C14][C15][C16]。[N01]
- 三个系统是 20261006、20261007、20261008 [C17]。每个系统的检查点、batch size、store、精度与 UniTraj 源绑定，都照它在开发集正式账本时的取值，从 241 上该系统的绑定文件与开发集运行记录读出，不手抄 [C17]。[N01]
- 只用 241 的 GPU0；开跑前读一次各卡占用，GPU0 不空就停下报告；不碰别人的进程。[N01]
- 输出放在 241 `/home` 下一个新目录；目录名要能同时通过 CL131 的路径守卫与套用驱动的禁用片段表（去问「留出套用连接」要那张表，或读驱动 `apply_heldout_r2.py`）。每次写入前照第 8 项按实际计数核峰值，超过当时可用空间的十分之一即停 [C18]。[N01]
- 不打开场景、H5 或安全键的内容到控制台；报告只写计数、摘要与判定，不写录制名。[N01]

## 1 步骤

1. **走查（只读）**：在 241 上读 CL131 缓存与账本工具的实际调用路径、开发集正式缓存与三份账本的生成命令或记录，列出将要用的参数与它们的出处。文件摘要要等于套用驱动绑定的那组 [C19]。走查里发现与本派发约束相抵的，停下报告。[N01]
2. **入口与对照（开发集，不碰留出）**：写薄入口。正对照：在开发集的前 20 个窗口上，以 split=dev 跑入口，产出的 npz 与 meta 与开发集正式缓存的同名窗口逐字节相同；对同一批窗口跑账本工具（取 20261007 的检查点与参数），行与开发集正式账本逐字节相同。负对照：批准摘要改一位，入口应当被拒，且不写任何输出；窗口清单多一个不在安全键里的窗口，应当被拒。验收计划在第一次运行前记摘要。[N01]
3. **逐窗属性文件**：列名与已绑模板相同（`window_id`、`recording_id`、`vehicle_day`、`city`）[C20]。先找到开发集那份属性文件的生成办法，照同一办法从确认侧清单与安全键产出；录制与车日要与缓存 meta 交叉核对。只报行数与核对结果。[N01]
4. **留出缓存**：用入口在 4817 个窗口上建缓存，报 cached 与其他状态的个数、表头摘要，以及表头里三个摘要是否等于构建回执里的对应值。[N01]
5. **三份账本**（GPU0，逐系统串行）：每份报行数、动作数合计、表头摘要、检查点摘要是否等于绑定值；三份账本的窗口集合必须相同，且等于缓存的窗口集合。[N01]
6. **结束读数**：各目录字节数、可用空间、各段时长；清单编号在本轮所有调用的请求与输出里出现 0 次。[N01]

## 2 停下的情形

- 正对照不相同、任一摘要不符、窗口集合不等、GPU0 被占：停下报告，不改已绑模块，不把检查改到通过。[N01]
- 连接断了、作业里还没开始的段，可以照原法续跑，事后记下；已开始的段有半截输出就停下报告。[N01]
- 不懂的地方停下问，不猜。交报告过提交检查；下一步归我：把缓存、账本与属性文件的路径和摘要交「留出套用连接」配置。[N01]

```access
READ   | pc  | T5\cl999_heldout_protected_build_prep
READ   | pc  | T5\cl131_post_seed2_tools\tools
READ   | pc  | T5\cl997_heldout7b_approval_package
READ   | pc  | D:\Codex\NewsLab RTX5090\数据集\split_registration_v2\splits\confirmation_recordings.csv
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_build
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env
WRITE  | 241 | /home/thsxw/cl999_ho7b_decision
FORBID | 243 | *
FORBID | pc  | T5\cl149_seed2_usability_gate
```

```claims
C01 | exec | T5\cl131_post_seed2_tools\tools\cl131\cache_build.py | b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3
C02 | exec | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C03 | sha | T5\cl999_heldout_protected_build_prep\exec_build\REPORT_CL999C.md | 750fae9ae86e30389924f02cbff1b0bc918ee40b221f3916c75470a1696823de
C04 | ruling | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-08_0017.txt | 2 | contains "现在241的GPU0可以用，请现在就写派发吧"
C05 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 98 | contains "The CL131 closed-split guard requires an explicitly authorized 7b entry, never a renamed split or a dev unlock."
C06 | sha | T5\cl999_heldout_protected_build_prep\RECORD_7B_ACTUAL_INPUT_MANIFEST.md | ca0b3ea3e377b14a10e6cac0de552d6fa63e5768472dc0cbb5731ee27f3fa288
C07 | line | T5\cl131_post_seed2_tools\tools\cl131\common.py | 25 | contains "H5_INPUT_WHITELIST = frozenset(AGENT_FIELDS + WINDOW_FIELDS + IDENT_FIELDS)"
C08 | line | T5\cl131_post_seed2_tools\tools\cl131\cache_build.py | 324 | contains "choices=('dev', 'train', 'synthetic')"
C09 | sha | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v3.md | 816d8a181895559d414bc02c273c9560529da8ec8d71855f975a89e69a49e11f
C10 | sha | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_SIGNED.md | 14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a
C11 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_02_CL999A.md | 1eb1ce655c6b074ff8d283efc599c4356eb56d39424f60691bc0f04c11818c3f
C12 | line | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 138 | contains "'split': cheader['split']"
C13 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | regex ^ .qualified.: 4817,$ | exactly 1
C14 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 21 | contains "41f9583d19493dbbbab084498001226ce43f0ee478759ecd2e585dc792653c3c"
C15 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 47 | contains "132ea04f3bc3526c446599ae546defc31a5bb53a0211cb8723762deefc42e96a"
C16 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 38 | contains "f0e4b74dc1b6413456e050477a3d4462c5fa4ee5739e1c14b5b1ebe1ef35d0c8"
C17 | line | T5\cl999_heldout_protected_build_prep\exec_glue\tools\prep_rehearsal_inputs_02.py | 27 | contains "SYSTEMS = ('20261006', '20261007', '20261008')"
C18 | line | T5\cl997_heldout7b_approval_package\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_FINAL_v2.md | 35 | contains "超过当时可用空间的 10% 即停下报告"
C19 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r2.py | 61dab67dd90bac715e0ed10ad79032fb49f1fd8eb52946b9830063a2cf56c596
C20 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_02_CL999A.md | 1eb1ce655c6b074ff8d283efc599c4356eb56d39424f60691bc0f04c11818c3f
N01 | nocode | constraints, steps and stop conditions of the cache and forward stage
```
