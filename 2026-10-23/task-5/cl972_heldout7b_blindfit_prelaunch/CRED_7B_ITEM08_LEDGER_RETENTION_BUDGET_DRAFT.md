# 7b 凭据第 8 项（草稿第 1 版）：留出集账本保留项目与预算

Tier 1 - 写错的代价是 7b 之后某个登记分析或读后证书要用的东西被删了，或盘不够；恢复途径：本件只是草稿，定稿在 7b；删除另有负责人规则。
Action: none
写于 2026-12-06 01:06，会话「留出线7b」。登记把账本保留内容与预算留到 7b 定 [C01][C02]。负责人 15:17 第 1 条要求把逐动作评分列进去 [C03]；v1.1 位移份额补充要求把它的标签前封存清单并入 7b 的账本保留内容 [C04]。删除前先确认这些数据有没有任务再用、以后会不会用（负责人 21:14 原话 [C05]）。本件不放行任何构建、读取或删除。[N01]

## 1 保留项目

“大小”一列：有原件数字的写数字和出处；按 dev 同类文件推算的标“推算”；本机没有数字的写“7b 时实测”，由执行方在 7b 批准后、构建之前读 dev 同类文件的字节数（无标签元数据）填入定稿。[N01]

| # | 项目 | 何时产生 | 机器与位置 | 大小 | 保留多久 | 谁能读 |
|---|---|---|---|---|---|---|
| 1 | 留出场景（转换后） | 7b 后，243 转换 | 243 `/mnt/disk1`，同时占用上限约 50 GB [C06] | 7b 时实测 | 到 7b 全部结束，不删（负责人 21:52 第 3 条）[C07] | 受保护构建方 |
| 2 | 留出 H5 | 7b 后，241 写 | 241 `/home`，不进 `/mnt/evo` [C08] | 推算至多约 41.4 GB：55 个锚点的演练 H5 为 468,014,321 字节 [C09]；243 段录制 [C10]，每段至多取 20 个锚点 [C11]，即至多 4,860 个锚点 | 到读后证书是否要建定下、论文定稿为止 | 受保护构建方；决策进程无读权限 [C12] |
| 3 | 决策时缓存与 F0（无标签） | 7b 后 | 241 `/home` | 7b 时实测 | 同第 2 项（读后单行前向账本若要建，须用它）[C03] | 决策进程 |
| 4 | 三个系统的无标签动作账本（正式装批） | 7b 后 | 241 `/home` | 推算每系统至多约 20.1 GB、三份至多约 60.1 GB：CL449 报告记 dev 的 ledger 约 12 GB [C13]（原文未写明是否逐系统，按逐系统取上界），乘 4,860 / 2,915 | 同第 2 项 | 决策进程 |
| 5 | 盲终拟合封存物与回执 | 盲终拟合真实运行 | 241 规范根 `/home/thsxw/cl131/cl449_blindfit/real_fit/s<系统>` [C14] | 每系统交接物 236,889 字节（演练的封存物长度）[C15] | 永久；删除须负责人裁定 | 7b 后由套用入口读；人员不打开 |
| 6 | 标签前封存包（每系统） | 7b 后、唯一一次接标签之前 | 241 `/home`，封存目录去读权限，摘要推送 | 7b 时实测（远小于第 4 项） | 永久；删除须负责人裁定 | 封存后不打开；接标签时由分析程序读 [C05][N02] |
| 6a | 其中：规格第 6 节第 8 条所列各项 [C16] | 同上 | 同上 | 同上 | 同上 | 同上 |
| 6b | 其中：v1.1 位移份额清单 [C17]：S 所选动作的账本行号（未出手记 −1）、S 与 N6 的出手标志、逐窗 D′ 与 D″、两个分点、两个组的成员、σ′ π′ σ″ π″、第 5 节两个指标的逐窗取值、第 6 节安慰剂的随机种子与假组成员、第 6 节标签前核对结果 [C18] | 同上 | 同上 | 同上 | 同上 | 同上 |
| 7 | 逐动作评分（15:17 裁定） | 唯一一次接标签时，与正式账本一起打分 | 241 `/home` 私有目录 | 每个账本动作行一个原生 Top-1 ADE 与 Top-1 模态序号；行数等于第 4 项的动作行数，7b 时实测 | 到读后证书用完、论文定稿为止 | 读后证书计算程序；不拷回本机 [C03][N02] |
| 8 | 登记读数需要的逐窗、逐车日表 | 接标签时 | 241 `/home` 私有目录 | 7b 时实测 | 永久；删除须负责人裁定 | 登记分析程序；本机只收登记汇总 |
| 9 | 访问与封存记录（放行、回执、推送提交号、访问日志条目） | 各步 | PC 上 T5 与公开仓库 | KB 级 | 永久 | 公开或本线 |

第 7 项我的决定：只留原生 Top-1 ADE 与模态序号，不留逐帧误差与末帧误差。理由：读后证书只需要每个动作在评分 30 帧上的 Top-1 损失；末帧误差是到单个真实点的距离，几条预测末点加距离可以定出真实末点，WOMD 线已因此撤回逐动作末帧误差（台账 12-05）[C19]。风险：若以后要按其他口径重算证书，须再申请一次标签访问。[N02]

## 2 预算（盘）

- 241 `/home`：第 2、4 项推算上界合计约 101.5 GB，加第 3、6、7、8 项（7b 时实测）。执行方 12-05 15:38 读数 `/home` 可用 2.3T、`/mnt/evo` 可用 51G [C20]。我的决定：全部放 `/home`，不占 `/mnt/evo`（AutoBot WOMD 正式读取要用 evo 的余量）。[N02]
- 243 `/mnt/disk1`：场景按第 9 项草稿的占用上限约 50 GB [C06]。压缩包在已查范围内只有 243 上一份，按只有一份对待，不删 [C21]。[N02]
- 时间预算不在本件：前向与打分的耗时由执行方在 7b 时按 dev 生产记录推算，写进 7b 的运行派发。[N02]

## 3 删除

任何一项删除之前，按负责人 21:14 原话先确认有没有任务再用、以后会不会用 [C05]；第 5、6、8、9 项删除须负责人另行裁定。7b 前已有的删除规则（只删本批解开的数据库文件）见第 9 项草稿 [C22]，本件不改。[N02]

```claims
C01 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 185 | contains "confirmation 账本的保留内容、预算及其余安排在 7b 定"
C02 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 295 | contains "账本保留项目及预算"
C03 | ruling | T5\cl964_heldout7b_rulings_1517\OWNER_MESSAGE_2026-12-05_1517.txt | 3 | contains "把逐动作评分列进去"
C04 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 44 | contains "封存清单并入 7b 的账本保留内容"
C05 | ruling | T5\cl968_heldout7b_cl965_supp01\OWNER_MESSAGE_2026-12-05_2114.txt | 3 | contains "删除之前请先确认这些数据是否有任务再用"
C06 | line | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v3.md | 33 | contains "同时占用上限约 50 GB"
C07 | line | T5\cl968_heldout7b_cl965_supp01\COORD_RELAY_2026-12-05_2152.txt | 6 | contains "243 上转好的场景留到 7b 全部结束，不删：负责人“同意”"
C08 | line | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v3.md | 10 | contains "写到 /home，不进 /mnt/evo"
C09 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 165 | contains "BYTES 0.h5: SAME; size 468014321 / 468014321"
C10 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 97 | contains "the 243 hash-selected recordings"
C11 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5970_10.4.42.243\stdout.txt | regex before_cap.: 1?[68][07], .expected_selected.: 20 | exactly 2
C12 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 95 | contains "It must have no read handle or filesystem permission to the source H5"
C13 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 137 | contains "12 GB 的 ledger 全在页缓存里"
C14 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 7 | contains "CANONICAL_ROOT = '/home/thsxw/cl131/cl449_blindfit/real_fit/s%d'"
C15 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 125 | contains "8 个成功夹具的交接物长度都是 236,889 字节"
C16 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 104 | contains "Before **one** label join, seal the ordered keys"
C17 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052
C18 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 44 | contains "第 6 节安慰剂的随机种子与假组成员"
C19 | line | T5\cl972_heldout7b_blindfit_prelaunch\LEDGER_SNAPSHOT_20261206_0054.txt | 4453 | contains "同场景三个不共线的预测末点加距离可定出真实末点"
C20 | line | T5\cl965_heldout7b_apply_entry\exec\REPORT_CL965.md | 20 | contains "`/mnt/evo` 可用 51G、`/home` 可用 2.3T"
C21 | line | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v3.md | 41 | contains "按 243 上只有一份对待"
C22 | sha | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v4.md | 0b390e7336114fe2d9a98049574697c580c3a11e853937e8b07fd44db02726f7
N01 | nocode | 本件的范围、依据与填写规则
N02 | nocode | 我的决定与推算，依据在句中所绑原件；推算值不是实测
```
