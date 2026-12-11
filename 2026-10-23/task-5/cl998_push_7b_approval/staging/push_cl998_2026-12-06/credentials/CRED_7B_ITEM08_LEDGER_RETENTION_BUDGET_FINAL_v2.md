# 7b 凭据第 8 项（定稿第 2 版）：留出集账本保留项目与预算

Tier 1 - 写错的代价是 7b 之后某个登记分析或读后证书要用的东西被删了，或盘不够；恢复途径：按本件所列原件重核；删除另有负责人规则。
Action: none
写于 2026-12-06 22:49，会话「留出线7b」。本件替换定稿第 1 版 [C31]（已送终审，不改）。相对第 1 版只改三处：合计按表中各项的预留值重算；“上界”改称规划估计；加批准后按实际计数核峰值的停止规则。保留项目、位置、保留期限、读权限与删除规则都不变；它们与草稿第 1 版 [C01] 相同。登记把账本保留内容与预算留到 7b 定 [C02][C03]。本件不放行任何构建、读取或删除。[N01]

## 0 估计口径

- 留出窗口至多 4,860 个：243 段录制 [C04]，每段至多 20 个锚点 [C05]。dev 窗口 2,915 个，dev 每系统动作 1,688,922 行 [C06][C07]。按窗口数放大的倍数是 4,860 / 2,915 ≈ 1.6672（Claude Science 计算）。[N02]
- dev 实测都是 12-06 21:52–21:56 的 `du -sb`，见 CL996 把关 [C08]。[N01]
- 窗口数有上限，每窗口的对象数与动作数没有：每窗动作数随 `1 + n_occ + 14·L_w` 变 [C32]，场景密度、编码与临时副本也会推高峰值。所以下表是按 dev 每窗口平均放大的规划估计，不是上界。[N02]

SUPERSEDED-OK CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_FINAL.md 本件就是它的第 2 版，绑定第 1 版只为记明替换关系

## 1 保留项目与大小

| # | 项目 | 机器与位置 | dev 实测 | 留出规划估计 | 保留多久 | 谁能读 |
|---|---|---|---|---|---|---|
| 1 | 留出场景（转换后） | 243 `/mnt/disk1` [C09] | dev 场景目录 11,124,966,117 字节 [C10]；3 段录制的演练输出 224,799,773 字节 [C11] | 约 18.6 GB：按每段录制 18.21 GB，按每窗口 18.55 GB，取大者；在占用上限约 50 GB 之内 [C09] | 到 7b 全部结束，不删 [C12] | 受保护构建方 |
| 2 | 留出 H5 | 241 `/home`，不进 `/mnt/evo` [C13] | dev H5 23,079,347,573 字节 [C14]；55 个锚点的演练 H5 468,014,321 字节 [C15] | 约 41.4 GB：按演练每锚点 41.36 GB，按 dev 每窗口 38.48 GB，取大者 | 到读后证书是否要建定下、论文定稿为止 | 受保护构建方；决策进程无读权限 [C16] |
| 3 | 决策时缓存与 F0（无标签） | 241 `/home` | 缓存 2,357,324,640 字节、特征 1,503,751,696 字节 [C17][C18] | 约 6.5 GB（6.44 GB） | 同第 2 项 | 决策进程 |
| 4 | 三个系统的无标签动作账本 | 241 `/home` | 每系统 12,452,154,388 字节 [C19] | 每系统约 20.8 GB，三份约 62.3 GB | 同第 2 项 | 决策进程 |
| 5 | 盲终拟合封存物与回执 | 241 规范根 [C20] | — | 每系统交接物 236,889 字节（演练长度）[C21]；摘要已推送 [C22] | 永久；删除须负责人裁定 | 7b 后由套用入口读；人员不打开 |
| 6 | 标签前封存包（每系统），含规格第 8 条与 v1.1 位移份额清单 [C23][C24] | 241 `/home`，封存目录去读权限，摘要推送 | 无同类文件 | 三系统合计预留 3 GB：按每动作行 8 个臂各 8 字节算是 0.54 GB，其余各项按窗口计，另留余量 | 永久；删除须负责人裁定 | 封存后不打开；接标签时由分析程序读 |
| 7 | 逐动作评分（原生 Top-1 ADE 与模态序号）[C25] | 241 `/home` 私有目录 | 无同类文件 | 每系统约 281.6 万行；三系统按每行 16 字节约 0.14 GB | 到读后证书用完、论文定稿为止 | 读后证书计算程序；不拷回本机 |
| 8 | 登记读数需要的逐窗、逐车日表 | 241 `/home` 私有目录 | 无同类文件 | 预留 0.1 GB（4,860 窗 × 3 系统 × 200 列 × 8 字节为 0.023 GB） | 永久；删除须负责人裁定 | 登记分析程序；本机只收登记汇总 |
| 9 | 访问与封存记录 | PC 上 T5 与公开仓库 | — | KB 级 | 永久 | 公开或本线 |

第 7 项只留原生 Top-1 ADE 与模态序号，不留逐帧与末帧误差，理由与风险同草稿 [C01]。[N02]

## 2 预算（盘）

- 241 `/home`：第 2、3、4、6、7、8 项按表中取值（第 6 项取 3 GB、第 8 项取 0.1 GB）合计约 113.3 GB，可用 2,432,196,042,752 字节 [C26]，占 4.66%（Claude Science 计算）。全部放 `/home`，不占 `/mnt/evo`（可用 54,508,478,464 字节 [C27]，留给 AutoBot WOMD）。[N02]
- 243 `/mnt/disk1`：第 1 项约 18.6 GB，可用 3,505,644,904,448 字节 [C28]，占 0.53%；不超过占用上限约 50 GB [C09]。[N02]
- 批准后的核对：每次写入之前，由执行方按实际的窗口数与动作行数（只报计数）重算这次写入的峰值，含临时副本；超过当时可用空间的 10% 即停下报告，不删任何数据腾盘。10% 与 dev 账本工具写入前的体积检查同一口径 [C33]。[N02]
- 时间预算不在本件，由 7b 运行派发按 dev 生产记录推算。[N02]

## 3 删除

不变：任何删除之前先确认有没有任务再用、以后会不会用 [C29]；第 5、6、8、9 项删除须负责人另行裁定；第 9 项草稿的批内删除规则 [C30] 不改。[N02]

```claims
C01 | sha | T5\cl972_heldout7b_blindfit_prelaunch\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_DRAFT.md | 863a0451304b9313aaeb2c0a06ad27edf9b7eb91e5dff6aa44863356e6a885a7
C02 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 185 | contains "confirmation 账本的保留内容、预算及其余安排在 7b 定"
C03 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 295 | contains "账本保留项目及预算"
C04 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 97 | contains "the 243 hash-selected recordings"
C05 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5970_10.4.42.243\stdout.txt | regex before_cap.: 1?[68][07], .expected_selected.: 20 | exactly 2
C06 | line | T5\cl165_seed3_formal_labelfree\REPORT_CL165.md | 92 | contains "2,915 / 2,915"
C07 | line | T5\cl165_seed3_formal_labelfree\REPORT_CL165.md | 93 | contains "**1,688,922**"
C08 | sha | T5\cl996_heldout7b_item08_sizes\GATE_CL996_DELIVERY.md | 0466401090d65fb036116c45f43fdc7f721e2b2c7f6ed410b0a97024f69b4dc4
C09 | line | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v3.md | 33 | contains "同时占用上限约 50 GB"
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6156_10.4.42.243\stdout.txt | 18 | contains "du -sb bytes 11124966117"
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6156_10.4.42.243\stdout.txt | 21 | contains "out_h0_a; du -sb bytes 224799773"
C12 | line | T5\cl968_heldout7b_cl965_supp01\COORD_RELAY_2026-12-05_2152.txt | 6 | contains "243 上转好的场景留到 7b 全部结束，不删：负责人“同意”"
C13 | line | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v3.md | 10 | contains "写到 /home，不进 /mnt/evo"
C14 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 19 | contains "du -sb bytes 23079347573"
C15 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 165 | contains "BYTES 0.h5: SAME; size 468014321 / 468014321"
C16 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 95 | contains "It must have no read handle or filesystem permission to the source H5"
C17 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 20 | contains "du -sb bytes 2357324640"
C18 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 21 | contains "du -sb bytes 1503751696"
C19 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 22 | contains "du -sb bytes 12452154388"
C20 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 7 | contains "CANONICAL_ROOT = '/home/thsxw/cl131/cl449_blindfit/real_fit/s%d'"
C21 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 125 | contains "8 个成功夹具的交接物长度都是 236,889 字节"
C22 | line | T5\cl995_push_blindfit_seals\REPORT_CL995_PUSH.md | 6 | contains "commit e552bae008d7974fd07dac318ab85fe31464300f at 2026-12-06T21:20:48+08:00"
C23 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 104 | contains "Before **one** label join, seal the ordered keys"
C24 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 44 | contains "封存清单并入 7b 的账本保留内容"
C25 | ruling | T5\cl964_heldout7b_rulings_1517\OWNER_MESSAGE_2026-12-05_1517.txt | 3 | contains "把逐动作评分列进去"
C26 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 45 | contains "2432196042752"
C27 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 48 | contains "54508478464"
C28 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6156_10.4.42.243\stdout.txt | 31 | contains "3505644904448"
C29 | ruling | T5\cl968_heldout7b_cl965_supp01\OWNER_MESSAGE_2026-12-05_2114.txt | 3 | contains "删除之前请先确认这些数据是否有任务再用"
C30 | sha | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v4.md | 0b390e7336114fe2d9a98049574697c580c3a11e853937e8b07fd44db02726f7
C31 | sha | T5\cl997_heldout7b_approval_package\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_FINAL.md | 814825beb29627ef79123cf8cb4f2bfc958825e81ea4e8498c315ee873b77bb5
C32 | line | T5\cl165_seed3_formal_labelfree\REPORT_CL165.md | 94 | contains "n_actions = 1 + n_occ + 14·L_w"
C33 | line | T5\cl165_seed3_formal_labelfree\REPORT_CL165.md | 81 | contains "/home 剩余 5,489,499,938,816 B 的 10%"
N01 | nocode | scope and basis of the final item 8
N02 | nocode | my bounds and decisions, computed in a Claude Science cell from the measured values bound in the claims
```
