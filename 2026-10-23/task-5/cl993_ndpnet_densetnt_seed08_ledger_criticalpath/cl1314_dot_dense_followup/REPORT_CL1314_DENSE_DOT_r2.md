# CL1314 后续｜DenseTNT WOMD 接班只读实测与就绪判据 [C01]
Tier 1 - 错把估算当可用空间会误排队；保留原回执，在真实放卡和每次收货后复算。
Action: none

**论文结果：无新正式数字。** 本件只从原阶段行政回执及主机容量判断下一步；无启动、转运、删除、重试、切源、标签或评分。原阶段不动。[C01][C02][C06][C09][C10]

### 实测（台北时间）

- **118，12/17 01:08:32**：已见 210/288 个分片标记，06/07/08 为 96/96/18；06、07 已有总检 rc=0。双 4090 均有原运算占用，三处 B1/B2 输出根均未出现，未见整作业退出。210 是按前缀计数，不是对 288 项终态唯一标记的验收。对过去 4/6 个完成间隔外推，剩余 78 片在 **12/17 12:36–14:15** 完算；不含尾片偏斜、总检及放卡，不是承诺。[C02][C11]
- **118 同次**：home 40,985,149,440 B、renegade 59,294,552,064 B 可用，块 4,096 B；可用 inode 分别 226,441,989 和 111,672,571；两盘通过原同 UID/GID 配额和挂载判据，并不消除交接时实际承诺和竞争写入。下表均为此时点预算，不是已签分配或实际余量。[C02][C03][C04][C08]
- **241，12/17 01:09:36**：原接收父目录 /home/thsxw/womd_recv_v1 的 /dev/sdb1 通过原挂载、同 UID/GID 配额判据，现有 1,327,064,518,656 B 与 232,147,262 个可用 inode，预定接收根 densetnt_b_cl1308 未出现；三份 29,030,141,952 B 的块对齐净载荷可由这一瞬时块空间覆盖，尚未核有效承诺、峰值和生产期限。Lab Drive 是 fuse.sshfs，挂载全局 free 16,316,479,016,960 B、inode 字段为 0；这不等于专用目录有效配额、权限或生产吞吐已验证。未读取研究文件。[C05][C06][C08][C10]

### 排程与容量（同一最新快照，十进制 B）

| 路径 | 预算判定 |
|---|---:|
| 普通 B1 三颗同批、仍预扣完整 B2 | 缺 4,636,883,336 B [C04] |
| B2 先行（完整估算）、再并同批 B1 06/07（含 B1 包） | 余 14,695,089,954 B [C04] |
| 上两颗实际收货后才判断 B1 08：25/15 GB 条件案、完整 B2 场景（包含整数与整窗余地） | 缺 2,590,554,268 B [C04] |
| 只计 B2 预测件和包的乐观下界，同口径条件案 | 仍缺 2,340,729,618 B [C04] |

等原双卡正常退出、三颗独立总检和 288 个唯一标记实际对上，按原批准入口刷新挂载、配额、空间、峰值及其它在途承诺。若仍有上述限制，先走独立就绪的原 B2（renegade 每颗启动至少 20 GB，运行至少 15 GB），收货后用实盘核原 B1 06、07；B2 只扣一次。保留该两颗正常工作，不等 08。若实盘恢复且三颗同批和 B2 都实际可保，按既有优先级选同批。08 仍按原要求验证普通不可行和条件案整窗精确分配，不改变 25/15 GB 及竞争预留。[C01][C04][C08][C09]

**08 盘位需实容量回升而不是挪一个新的输出根。** 当前目标是在原两盘补回至少 **2.591 GB** 及从现在到实际运行的新增占用，再过每盘条件。已明确允许释放的 2.66 GB tar 早已释放，当前已经入账；历史证据中 N1 rows 没有复用或清理许可、历史 timing 证据没有恢复或释放证明，原主账、N2、运行中的子集、训练及抽取依赖均不能作为冷数据迁移来源。本轮未发现新且可验证无依赖的获批对象。若净空未自然恢复，仅建议向存储负责人请求在原批准卷为本次提供实空/排除争抢，或在确有新冷对象及完整副本证据后逐件报批；没有新对象不动盘，也不将 B1 输出改到 Lab Drive。[C01][C04][C07][C08][C12][C13]

**接收端已做好无需抢卡的静态准备。** 沿用已有复核的 Lab Drive 父进程与 241 接收入口，不做第二次小样或直连测试。只在全三颗 B1 独立收货和 B2 正常关闭后进入原 B3（118 原生六路 60 帧保留，241 接收前 30 帧），再等全三颗的双端收货一致后才走 B4。实际期限、同生效配额、两端针对成员隔离及持续绑定须在阶段就绪时核；51.42 GB 是原交换区的起点，加 ancillary/竞争承诺，32 GB 是每颗重测门。私表接入、B5、切源、正式读和任何失败后重试不在此报告授权内。[C01][C06][C08][C10][C13]

闭合：原派发、原批准、118/241 本轮行政回执和容量计算、历史冷盘证据与接收交接。未读：标签、私表、账本窗数据、原训练输入；未判定任何新的科学接受。[C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13]

```claims
C01 | sha | T5\cl_mainline_next_after1314_20261217\NEXT_KEYAN10_AFTER_CL1314_r2.md | 8c6c41d8527382fff80a29263613c3fc462ad0a21f686fef0d2806302e445d36
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1314_dot_state118_01 | 219857cd62c5a6d3be2383a7f4bafd51767d292401c8bec80855f46cc320ad20
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1314_dot_dense_followup\capacity_dot.py | 172d740f29cb7e080326d91db0e1ea526b07c7e148c8dc0004b349fbc66c9ab0
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1314_dot_dense_followup\capacity_dot.txt | d0cb88b90b6f14c116edede8a225274a8703f174cd336f68cd51f3926c16af55
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1314_dot_dense_followup\site241_readonly.sh | 68d9187c907651ed9d749a5dd7540725c834e54f04ddfa7c3f74f29e24fe1966
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1314_dot_dense_followup\SITE241.txt | 1c166f289272011279d33e50eeda63adbddc56ef729c76726a58d598d9ffa719
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1309_disk118\EVIDENCE_CL1309_118.txt | a0b24c7673cc41ccbeda8b356fd78421066bb3346519c4cb3081fcbfb360e1f6
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1314_dense\HANDOFF14.txt | f115aefb9813548e66a0e1f1b6bd0cba5a43749d5d3518ba1eab2b93826b0644
C09 | sha | T5\cl1307_keyan10\OWNER_NEXT_CL1307.txt | b24cf9247928eaad8b6341e24e3c1d9f8fec8171f1a439c47022777cbb0e65e5
C10 | sha | T5\cl1312_keyan10\OWNER_WF_DT_CL1312.txt | 5d814a79caf8016eb0d25ddb7909fde2f6a2c4fc99c5cef6c38f3b104d4b014b
C11 | sha | T5\cl_mainline_next_after1314_20261217\OBS_AFTER_CL1314.txt | 7c91546d856401c45d01097b6b89695adebf39c4bab72bdc42485c8a3adf93b4
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\OWNER_COPY_SCOPE.txt | 19916caba89aaf5f0b6180c4d825492ac9a75e2ada169e42cc7336b9e167c53d
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1314_dense\REPORT_CL1314_DENSE.md | 805ee2d2227588d8630822f617578836773c4febad6e675ccabe0c64766a8aaf
```
