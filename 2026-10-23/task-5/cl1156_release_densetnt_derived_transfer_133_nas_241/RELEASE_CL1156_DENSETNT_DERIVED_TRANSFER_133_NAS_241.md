# 放行 CL1156：DenseTNT 三份派生件经 NAS 传到 241 的 /home 盘

Tier 1 - 判错的代价：到站的字节与 133 上的不同而没有被发现，或把 241 的盘写紧；恢复途径：派生件不读标签，133 上的原件留着，可重传 [N01]。
Action: run T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_133.py

写于 2026-12-14 01:03，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付第 1 步回报的会话（NDPNet 和 DenseTNT 执行）[C01]。本件接在派发 CL1153 与它的补充之后，那两份不变 [C02][C03]。

SUPERSEDED-OK ssh_log.py 同目录的 ssh_log_cl447_s15.py 是已退役的副本，连接照用原件 [C04]

转发即可执行 [N01]。**本件不批准：** 删除任何文件，包括 133 上的原件和 NAS 上的中转件；读标签或真值；占卡 [N01]。

## 0 第 1 步回报把关

- 接受 [C01]。133 与 241 上 NAS 的挂载路径相同 [C05]；241 的 /home 盘可用 1,859,982,426,112 字节，高于写前门 [C06]。
- **我的差错：** 派发写用 133 工具的 deploy 方式送代码，那个方式不许写这次的落点；我写之前只读了工具的开头，没有读到那条限制 [N01]。你改用 run 方式解包并核摘要，工具不改：同意 [C01]。
- 你读 241 的盘余量与 MTR 线三份旧记录，是派发第 3 节要的，不算越界 [C02]。

## 1 什么时候可以传

三颗导出都过了你自己验收计划里的独立核对，就接着传，不用先等我把关导出 [N01]。有一颗没过，那一颗不传，另两颗照传 [N01]。

## 2 路线与落点

| 段 | 路径 |
|---|---|
| 133 源 | `/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/cl1153_recv_export/` [C02] |
| NAS 中转 | `/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay/` [C05] |
| 241 落点 | `/home/thsxw/womd_recv_v1/densetnt/`（本地盘，不是 NAS 挂载）[N01] |

随附清单一起传 [C02]。

## 3 性质

| 编号 | 性质 | 保护什么 | 必须失败的情形 [C07] |
|---|---|---|---|
| X-1 | 落点上每个文件的 SHA-256 等于 133 上源文件的；摘要在 241 上对落点的文件算，不是对 NAS 上的算 [N01] | 到站字节与源相同 | 把落点一个文件改一个字节，核对报错 [N01] |
| X-2 | 每次往 241 的 /home 盘写之前读一次可用字节，不少于 460 GB 才写 [C08] | MTR 06 的起跑门与它的产物空间 | 给核对喂一个低于门的读数，不写 [N01] |
| X-3 | 不覆盖：目标处已有同名文件时，逐字节相同才接受，否则停 [N01] | 不毁掉已到站的件 | 目标处放一个不同的同名文件，停下 [N01] |
| X-4 | 拷贝在服务器上脱离会话运行、可续传，每个文件留一条回执；133 工具单次调用有 900 秒上限 [C09] | 断线不从头来 | 中途杀掉自己的拷贝进程再续，结果摘要仍相同 [N01] |
| X-5 | 三份都到站并核过之后，最后才写 `LANDED_CL1156.json`，里面是三份的文件名、字节数、SHA-256 与随附清单的摘要 [N01] | 读取线据此开始到站验收 | 有一份没核过时，这个文件不存在 [N01] |

## 4 约束

- 133 用它的工具的 run 方式 [C10]；241 用审过的 `ssh_log.py` 原件 [C04]。
- 全程 nice 19。241 上 MTR 的等待程序和别的线的任务都不碰 [N01]。
- 241 的落点根 `/home/thsxw/womd_recv_v1` 由你建；NDPNet 的三份以后放它下面另一个子目录，本件不涉及 [N01]。
- 请报 241 从 NAS 读的实测速度，这个数还没有记录 [C01]。

## 5 交付

导出的交付与本件的交付可以合成一份：验收计划、脚本与摘要、三份的源摘要与落点摘要、各条必须失败情形的原始输出 [C07]；241 盘余量的前后读数；传输用时 [N01]。交付后停下。

**停下来报的：** 落点摘要与源不同；盘余量低于门；目标处已有不同的同名文件；要碰访问块之外的路径。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C11]。

```access
READ   | pc  | T5\cl1156_release_densetnt_derived_transfer_133_nas_241
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\*
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/cl1153_recv_export
WRITE  | 133 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay
READ   | 241 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay
WRITE  | 241 | /home/thsxw/womd_recv_v1
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\STEP1_CL1153_NAS_PATHS_AND_SPACE_20261214.md | deb123c141facca45290a8e5eebffd7db7edf24b67603cdcfe0496a72a412399
C02 | sha | T5\cl1153_dispatch_densetnt_derived_export_on_133\DISPATCH_CL1153_DENSETNT_DERIVED_EXPORT_ON_133.md | f34786b89d3c2dd3aa7c24350d80309bb2a1891afb37484dc93681a225149e11
C03 | sha | T5\cl1155_supp01_cl1153_densetnt_scores_are_log_scores\SUPP01_CL1153_DENSETNT_SCORES_ARE_LOG_SCORES.md | 28efcfa13a83dceda021bb6851ecdde9be5fcaab697d29734e60cb4a1d1cae3f
C04 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\STEP1_CL1153_NAS_PATHS_AND_SPACE_20261214.md | 11 | contains "133 和 241 上的挂载路径相同：`/home/thsxw/labdrive_home`"
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\STEP1_CL1153_NAS_PATHS_AND_SPACE_20261214.md | 15 | contains "`/home` 可用 1,859,982,426,112 字节"
C07 | plan | CL1156.X-1:X-5
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\wait_241.py | 29 | contains "NEED_BYTES = 400_000_000_000"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_133.py | 57 | contains "timeout=900"
C10 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_133.py | 7e58ad31a40ccf432bf16f47840a571e331dd29cd24eef2aa10d868ee5ddfe3c
C11 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、要求、范围、约束与未核事项
```