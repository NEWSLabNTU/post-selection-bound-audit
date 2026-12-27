# 补充 01（CL1169）：导出现在就做；传输路线在导出做完时按“有没有钥匙”二选一，不用再问我

Tier 1 - 判错的代价：到站字节与源不同而没有被发现，或电脑的盘被中转件写紧；恢复途径：派生件不读标签，243 上的导出件留着，可重传 [N01]。
Action: run T5\cl131_post_seed2_tools\phase_b\ssh_log.py

写于 2026-12-14 11:41，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付第 1 步两份检查记录的 NDPNet Codex 会话 [C01][C02]。本件接在派发 CL1169 之后；除第 3 节“连不上就停下”那一句外，CL1169 都不变 [C03]。

SUPERSEDED-OK ssh_log.py 同目录的 ssh_log_cl447_s15.py 是已退役的副本，连接照用原件 [C04]

转发即可执行 [N01]。**本件不批准：** 读标签；删除服务器上任何文件；改动 243 现有的 NAS 挂载；任何会话接触 NAS 的密码 [N01]。

## 0 第 1 步把关，和我的差错

- 两份记录收下：243 到 NAS 主机的免密连接失败，退出码 255；241 的挂载可读 [C01][C02]。你停下、没有自己换路，是照派发做的 [C03]。
- **我的差错：** 我把“导出”和“传输”捆在同一个第 1 步后面，路线一不通，连只用 243 自己 CPU 的导出也跟着停了 [C03]。我也没有先想到 243 的挂载可能是输密码挂上的、机器上并没有钥匙 [N01]。

## 1 导出：现在就做

照 CL1169 第 1、2、5 节在 243 上做三颗的导出与独立核对，不等传输路线 [C03]。

## 2 传输：导出做完的那一刻看钥匙，二选一

负责人可能会在 243 上亲手给 NAS 主机配一把钥匙（第 4 节，密码只由他自己输）。**三颗导出都过了你的独立核对之后**，在 243 上只读试一次 [N01]：

`ssh -i ~/.ssh/id_nas_cl1169 -o BatchMode=yes thsxw@140.112.28.100 true`

- **返回 0：走甲路。** 就是 CL1169 第 3 节的 NAS 中转，连接时带上这把钥匙与 BatchMode [C03]。
- **不返回 0，或钥匙文件不存在：走乙路，电脑中转。** 不用再问我 [N01]。

导出期间不要为等钥匙而停；钥匙哪怕在导出中途配好，也是导出做完再试 [N01]。

## 3 乙路：243 到电脑，再到 241

| 段 | 路径 |
|---|---|
| 243 源 | `/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/cl1169_recv_export/` [C03] |
| 电脑中转 | 你自己任务目录下新建的 `cl1169_export\relay_pc\` [N01] |
| 241 落点 | `/home/thsxw/womd_recv_v1/ndpnet/` [C03] |

- 怎么传由你定（分块、是否压缩、用什么命令），但每一次连接都经审过的 `ssh_log.py` 原件，留下记录 [C04]。分块传的话，每块带自己的摘要，到站拼回后再核整件 [N01]。
- CL1169 第 4 节的 X-1 到 X-5 原样适用，“NAS 中转目录”换成“电脑中转目录” [C03][C05]。
- 另加两条 [C05]：

| 编号 | 性质 | 保护什么 | 必须失败的情形 [C05] |
|---|---|---|---|
| X-6 | 每取一份之前读一次电脑 D 盘可用字节，不少于 60 GB 才取 [N01] | 电脑上别的会话的工作空间 | 给核对喂一个低于门的读数，不取 [N01] |
| X-7 | 电脑上的中转件，在 241 落点核过那一份之前不动；之后也不删，列进交付，由我定去留 [N01] | 断线后不必重新从 243 取 | 落点那一份还没核过时，脚本没有任何会移走中转件的分支 [N01] |

- 60 GB 是三份净字节 29 GB 加一倍编码与记录的余量，是我的估计，不是量出来的 [C06][N01]。先传最小的一段量速度，把两段的实测速度和按它推的总用时报我；超过 8 小时也照样传完，只是先告诉我 [N01]。
- 电脑的网络断过一夜。拷贝要能从断点续，不能靠一次连接传完 [N01]。

## 4 给负责人的命令（只有他自己做；会话不做，也不看密码）

在 243 上以 thsxw 登录后依次执行。NAS 主机与账号取自 243 现有挂载的那一行 [C01][C07]；NAS 的报错里列着它接受公钥方式 [C01]。

1. `ssh-keygen -t ed25519 -f ~/.ssh/id_nas_cl1169 -N "" -C "243-to-nas"`
2. `ssh-copy-id -i ~/.ssh/id_nas_cl1169.pub thsxw@140.112.28.100`（这里会问 NAS 的密码，他自己输）
3. `ssh -i ~/.ssh/id_nas_cl1169 -o BatchMode=yes thsxw@140.112.28.100 true && echo KEY_OK`

第 1 步用新文件名，不会覆盖已有的钥匙 [N01]。NAS 端若不让写家目录下的授权文件，第 2 步会失败，那就走乙路 [N01]。这把钥匙没有口令，放在 243 本账号下；要不要这样放由负责人定 [N01]。

## 5 交付

照 CL1169 第 6 节，另加：走的是哪一路、钥匙试验的原始输出、乙路时电脑盘余量的前后读数与中转件清单 [C03][N01]。

**停下来报的：** 源库摘要与事实表不同；独立核对有任何一窗不同；落点摘要与源不同；241 或电脑的盘余量低于门；目标处已有不同的同名文件；要碰访问块之外的路径。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C08]。

```access
READ   | pc  | T5\cl1170_supp01_cl1169_export_now_transfer_route_pending_key
READ   | pc  | T5\cl1169_dispatch_ndpnet_derived_export_243_and_transfer_241
READ   | pc  | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\R9_RECEIVING_FORMAT_r2.md
READ   | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep
WRITE  | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
READ   | 243 | /home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
READ   | 243 | /home/thsxw/.ssh/id_nas_cl1169
WRITE  | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/cl1169_recv_export
READ   | 241 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1169_recv_relay
WRITE  | 241 | /home/thsxw/womd_recv_v1/ndpnet
```

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\step1_243.txt | 24ac6b9f789014ca99c95e2e16e95534b1108d69cc915e5db2d8298b04fcd555
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\records\step1_241.txt | 02d0fc4104b4c081da372f59fb9f51fa5066a049e3603a7d106f9bf7d471ea29
C03 | sha | T5\cl1169_dispatch_ndpnet_derived_export_243_and_transfer_241\DISPATCH_CL1169_NDPNET_DERIVED_EXPORT_243_AND_TRANSFER_241.md | e76ee0ef34319a2151859083b39ed13c2a7d52ba3522d8c399a4290d711949d2
C04 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C05 | plan | CL1170.X-1:X-7
C06 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\R9_RECEIVING_FORMAT_r2.md | 11 | contains "29,030,135,946"
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7662_10.4.42.243\stdout.txt | 95512b71a3633fb92b46012053057008618217ab2a0ef09239a3d6807a067e18
C08 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、要求、范围、约束、估计与未核事项
```
