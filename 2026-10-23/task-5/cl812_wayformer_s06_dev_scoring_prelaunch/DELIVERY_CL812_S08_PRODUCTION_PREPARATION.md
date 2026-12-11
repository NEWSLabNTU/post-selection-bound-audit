# CL812 · Wayformer 20261006 生产准备交付

Tier 3 - 真实访问前的登记、窗身份、组名和日志编号任一有误，都可能耗掉一次访问。本报告核对此四项准备，真实访问另候负责人放行。[C01][C02]
Action: none

## 生产目录与 A1

2026 年 12 月 1 日，241 上的四项准备及各自的反例均通过。生产目录为 `/home/thsxw/cl812_s06_production_01`。本轮只在试编号时打开私有合成 H5；真实开发 H5 未打开、列出或复制，未签署解锁，未连接 142。[C01][C04][C10][C11]

**登记文件。** 生产目录中的 `wayformer_plan_v1_0.md` 与本机 Wayformer 计划 v1.0 逐字节复制后，241 两次读回的 SHA-256 均为 `405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e`。在试验副本中仅翻转一个字节，向 CL131 过门函数传入只指向该损坏副本的合成参数，过门函数按登记摘要拒绝。[C04][C06][C10][C11]

**生产 A1。** 用冻结入口的 a1 模式和 dev 拆分读取 20261006 完整正式账本、真实缓存。所得 795 个 matched 窗覆盖 40 个车日，评估身份摘要与 CL149 A1 原件完全相同。把 matched 名单换成仅差一个字节的副本并保留登记摘要后，A1 拒绝，输出目录未创建。[C04][C05][C09][C10]

生产 A1 文件为 `A1.primary/A1.json`，SHA-256 为 `5b9acfa2865f6d51fc5ab2d7dbf5bf7414d25fe34c6a5f71f9d1c004612279c9`。本机副本保存在 `records/S08_PRODUCTION_A1.json`。正式账本目录为 `/home/thsxw/cl812_s06_rehearsal_01/ledgers/formal`，真实缓存为 `/home/thsxw/cl788/full01_20261130_s05/full/cache`。[C04][C05][C10]

**验收计划。** 四项检查在运行前冻结于 `ACCEPTANCE_PLAN_CL812_S08_PRODUCTION_PREPARATION.md`，SHA-256 为 `0df86d0753d9e558dcbc6cff298f5029d421cc8d21a38733403b491190ce7e15`。四项汇总回执在生产目录的 `PREPARATION.json`；本机取回件摘要为 `887a92563f0bafdf4178259fd429822b5daf2680a230ac844d272a62c4f0a86c`。[C03][C04][C10]

## 组名的构建来历

CL447 补充 14 于 2026 年 11 月 22 日在 241 构建 Wayformer 开发 H5。构建批次为 dev-v1，构建回执中的进程号为 296029。CL447 的 Wayformer 写入入口使用 CL133 的来历写入器基底 `base_dataset_provenance_cl133.py`。当次构建回执直接记录 H5、来历文件的路径和摘要，产物清单独立列出两者及构建回执本身的摘要。[C07][C08][C09][C15]

构建来历原件位于 `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/provenance.jsonl`。同目录的 `build_receipt.json` 在 241 实测 SHA-256 为 `9430b15d284523afa9c0675391239dfc278a92f0e5c81cb9aaa95b4d245c0d55`。按构建回执及清单对照，H5 身份为 b31ee1e9dee5，来历文件为 631e65ae6077；241 又对来历文件本身算了一次完整摘要。两者的全长登记值分别见 C14、C15。[C04][C07][C08][C09][C10][C14][C15]

生成器先用正式账本中的录制号和锚点查出场景 ID，再用场景 ID 与中心对象 ID 关联来历记录，写出窗号到组名的 JSON 对象。33,678 条来历记录覆盖全部 2,915 个正式窗。落盘后独立回读得到 2,915 个窗号、2,915 个不同组名；每窗恰有一条匹配记录。移除一条实际参与映射的来历记录后，生成器以缺少必需记录拒绝。[C04][C10][C11][C13]

生产映射为 `/home/thsxw/cl812_s06_production_01/groups.json`，267,315 字节，SHA-256 前缀 9fad0f6727af。全长值见 C13 及汇总回执的 map.groups.sha256；这些检查只读来历元数据、场景清单、账本身份和映射文件。[C04][C10][C13]

## 日志试编号与回写约定

共用日志的索引表最大号为 10，条目标题最大号为 46。本机快照、241 初始副本和试验结束后的本机原件摘要相同，前缀 efb1b1dcdfe0。对初始副本作四窗合成 F3 访问，入口续为第 47 条。再在独立副本上仅将最高标题从 46 改成 47，相同入口续为第 48 条。两份副本均保留完整旧前缀；本机原件未追加。[C04][C09][C10][C12]

| 副本 | 新标题 | 打开前新增事件与台北时间 | 关闭时新增事件与台北时间 |
|---|---|---|---|
| 原字节副本 | 第 47 条（CL812，minimum_usability_gate） | reserved_before_open · 10:08:34.953920 | closed · 10:08:35.231347 |
| 单编号反例 | 第 48 条（CL812，minimum_usability_gate） | reserved_before_open · 10:08:36.387419 | closed · 10:08:36.609666 |

两个事件行均含相应条目号、用途 minimum_usability_gate、拆分 synthetic、四窗演练正式账本摘要及带时区的时间戳。两个标题和四条 JSON 事件的逐字原文保存在汇总回执的 log.base.added 和 log.variant.added，亦见本次操作底单第 71–79 行。[C04][C10]

**真实访问的日志约定。** 另行放行后，每次访问前逐字节复制当时的本机共用日志，记下原件摘要，以生产目录内的该次副本作为请求日志。访问结束后，复核副本旧前缀，并在同一受互斥保护的操作中重算本机原件摘要与追加新增字节。如原件摘要已变化，停止并报告，不合并。第 47、48 条仅为本次快照试编号，实际编号由届时的副本决定。[C01][C04]

**前提与范围。** 第 0 步核对了补充 08、交付裁定及其最终 CLAIMS。登记和 A1 的前提为本机冻结计划与 CL149 A1；组映射的前提为 CL447 构建回执、产物清单、CL788 生产绑定、正式账本与场景清单；编号前提为本轮快照和原有四窗合成夹具。工具为原入口、CL131 过门函数及本轮核对脚本。241 包装器第 4922 号（10:06:24–10:08:37）完成准备，第 4923 号（10:08:48–10:08:49）独立回读。底单记录两次请求、输出和错误文件的摘要、行数及操作源码扫描。真实门回执、完整配对演练和放行裁定仍依交付把关记录另办。[C01][C02][C04][C07][C08][C09][C10][C11][C12]

```claims
C01 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/SUPPLEMENT_08_CL812_PRODUCTION_PREPARATION.md | d5ba1d879792885e58ba0d614462458b0f91c51ebc64d085183c0c09b4d2587b
C02 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/GATE_CL812_DELIVERY_S06.md | 87adfb5248a3fbcb3d2121db9c08cb1c2ddfac1aa2586c2f7679f183afd568fd
C03 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/ACCEPTANCE_PLAN_CL812_S08_PRODUCTION_PREPARATION.md | 0df86d0753d9e558dcbc6cff298f5029d421cc8d21a38733403b491190ce7e15
C04 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S08_PRODUCTION_PREPARATION.json | 887a92563f0bafdf4178259fd429822b5daf2680a230ac844d272a62c4f0a86c
C05 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S08_PRODUCTION_A1.json | 5b9acfa2865f6d51fc5ab2d7dbf5bf7414d25fe34c6a5f71f9d1c004612279c9
C06 | sha | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C07 | sha | cl447_wayformer_train_h5_build/evidence/s14/real/real/h5/dev-v1-wayformer-full/build_receipt.json | 9430b15d284523afa9c0675391239dfc278a92f0e5c81cb9aaa95b4d245c0d55
C08 | sha | cl447_wayformer_train_h5_build/evidence/s14/real/real/run/product.sha256 | 4cb73f1daf16130ac7398500d2d3f280b07a9a24538d7c693c0add175f2fc708
C09 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S08_INPUT_BINDING.txt | c5fc795690d36566dd0070ba607a1871a9cd0d0e5064c26c85eb8f56098f7cd2
C10 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S08_CLOSE_RAW.txt | 74fffee5822bf7aba58e18dd5e2d3ea5f7c350e31c9afdea8e6183c60de3e6a7
C11 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/exec/s08_prepare_241.py | f2c12a84940a23ac7b972d4155e5f9f399948c2a120ac1341fab10b1fa1b9983
C12 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S08_INPUTS.json | a7e35206d16979930a7afb2c1233ccf68b2bd600cd1c33e74fde3ca4f1cfc9d2
C13 | output | cl131_post_seed2_tools/phase_b/ssh_log/4923_10.4.42.241/stdout.txt | regex FILE GROUPS .* observed 9fad0f6727af72800210fe1d81eac018b80124a301096d5979bea52abd4add8c | exactly 1
C14 | output | cl447_wayformer_train_h5_build/evidence/s14/real/real/run/product.sha256 | regex b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560  0[.]h5 | exactly 1
C15 | output | cl447_wayformer_train_h5_build/evidence/s14/real/real/run/product.sha256 | regex 631e65ae6077ae08e6cd9d56eadeed034b756005caac7ebfa627f666200c51be  provenance[.]jsonl | exactly 1
```
