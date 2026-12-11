# EVIDENCE r2：Wayformer 20261006 开发集标签访问的易逝证据清单

Tier 3 - 证据清单漏一行，访问后要核的东西就再也拿不到，F3 或登记打分的结论无法核对；恢复途径是在任何访问前把“取不到”的行全部解决（新入口写出，或负责人在读前改条款）。
Action: none
写于 2026-11-30 23:08，审查会话“Wayformer装批修订审查(2)”（skills 发布 `T5\cl635_skills_release_active`，提交检查 v5）。配套：走查 WALK_CL812 r2（同目录）。取代同目录 r1（原编号 CL809，重号，未发出）；新增 E17、E18，E10 扩到四处读后中止。本文件不放行任何访问。

“写出位置”一栏只写已读到的代码行。两个入口都还没有 Wayformer 真值版，所以凡依赖新入口的行都标“新入口须写”，在入口建好后按代码重填；在那之前它们都算“取不到”，挡住放行 [N01]。

| 编号 | 谁需要 | 证据 | 写出位置 | 只在何时存在 | 由谁比对、何时 | 状态 |
|---|---|---|---|---|---|---|
| E1 | 修订 03 第 5A 节第 1 项：访问日志点名两份账本 [C05] | 访问日志条目（打开前写），含两份账本摘要 | 合成版在打开前写 ACCESS.json，含两份账本与装批回执摘要 [C01]；共用访问日志未接 | 打开 H5 之前 | 我，放行前与访问后 | 新入口须写 |
| E2 | 每次读取：所读 H5 就是登记的 b31ee1e9 [C27] | 本次访问内对整文件算的 SHA-256 | CL131 的读取类只过门后打开文件，不算摘要 [C02] | 句柄打开期间 | 新入口与登记值比对 | 新入口须写 |
| E3 | 解锁与登记绑定（计划第 136 行）[C28] | 解锁记录：用途、口令、登记摘要、路径 | 过门函数核口令 [C29] | 打开之前 | 过门函数，打开前 | 未写（两份解锁都没有） |
| E4 | F3 判读 [C30] | 两项比较的均值与上界、评估身份摘要 | AutoBot 版写身份摘要并与演练比对 [C03][C04] | 访问内 | 门脚本，访问内；我，访问后 | 新入口须写（Wayformer 版不存在） |
| E5 | 修订 03 第 5A 节：正式先完成并落盘 [C05] | 正式 ACTIONS、WINDOWS 与 RECEIPT 摘要 | 回执在两份输出写完后写出 [C13] | 访问后即固定 | 半径阶段先核回执再用 [C06] | 由运行保存（合成版已有；真值版须沿用） |
| E6 | 修订 03：误差半径单独回执 | 正式与证书两份半径回执 | 半径阶段捕获失败并写失败回执 [C07] | 访问内（需内存中的真值） | 我，访问后 | 由运行保存（同上） |
| E7 | 修订 03：证书失败不影响正式 | 证书失败记录 | 证书失败被捕获并写失败文件 [C08] | 访问内 | 我，访问后 | 由运行保存（同上） |
| E8 | 一次访问内每窗只取一次真值 | 内存缓存与重复取值即报错 | [C31] | 访问内 | 代码自身 | 由运行保存 |
| E9 | 不可打分窗弃权 | WINDOWS 里 scorable=false 的行 | [C09] | 访问内 | 我，访问后 | 由运行保存 |
| E10 | 计划第 71 行：T6 在打分后、解释前 [C12] | 每窗 T6 残差与分解残差（超限只加标记，打分行照写）；真值异常窗的原因记录 | 现有代码在四处抛异常中止：T6 [C32]、分解残差 [C40]、形状 [C41]、非有限值 [C42] | 访问内 | 我 | **取不到（现状会在读后中止且不留记录）**；新入口须改为记录并继续 |
| E11 | 修订 04：名次检查在该颗任何开发标签访问之前 [C14] | 名次检查回执 | CL807 r4 第 13 项 [C16] | 访问前 | 新入口核回执摘要 | 未产出 |
| E12 | 修订 04 第 2 节：B10 同步置换门 | 门回执 | CL807 r4 第 12 项 [C16] | 访问前 | 同上 | 未产出 |
| E13 | 修订 03：装批比较了结 | access_gate 的 settled 结果 [C22] 与打分入口要求的装批回执 [C10] | 两者的字段与状态名不同，需执行方说明对应关系 | 访问前 | 打分入口在打开前核 | 未产出；对应关系待执行方走查 |
| E14 | 计划第 310 行：c₁、c₂ 读前未取整记录 | 正 L 切点 [C25] | 输入验收记录 | 已固定 | 我 | 已保存 |
| E15 | 计划第 312 行：Δ_WF 在看任何策略收益前锁定 [C15] | 三颗 S0 基线 | 不属本颗访问 | 第三颗读前 | 我 | 不在本次范围，记下 |
| E16 | 真值不落盘 | 输出文件只含损失、收益与半径，不含真值坐标 | 动作与窗行字段 [C11] | 访问内 | 我，访问后抽查字段名 | 新入口须保持 |
| E17 | 修订 03 第 5A 节第 3 项：F3 各量的证书账本值作描述报告 [C43] | 证书侧 F3 描述回执：两项比较的均值与上界、评估身份摘要（应等于 F3 访问的摘要） | 现有代码不写；F3 打分器要真值原件 [C44]，现有读取只留 30 帧坐标 [C45] | 登记打分访问内（原件只在内存） | 我，访问后与 F3 访问的身份摘要比对 | **取不到**；新入口须在同一次访问内算出，失败只记失败（补算要再访问，须负责人裁定 [C46]） |
| E18 | 第三颗训练不受干扰（训练护栏 10%） | 复制账本期间的训练中位步时读数 | 新复制步骤须写；护栏基线见 [C47] | 复制期间 | 执行方，复制中与复制后 | 新步骤须写，或改在训练结束后复制 |

结论：E1、E2、E4、E10、E17、E18 依赖尚未建成的入口，E3、E11、E12、E13 尚未产出。任何访问都不放行。

```claims
C01 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 177 | contains "json_new(destination / 'ACCESS.json'"
C02 | line | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 61 | contains "self.f = h5py.File(guard_path(h5_path), 'r')"
C03 | line | T5\cl149_seed2_usability_gate\cl149_gate.py | 146 | contains "'identities_sha256': hashlib.sha256("
C04 | line | T5\cl149_seed2_usability_gate\cl149_gate.py | 259 | contains "asm['identities_sha256'] != a.expect_identities_sha256"
C12 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 71 | contains "计分后解释前做 T6"
C05 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 58 | contains "The formal scoring is completed first"
C13 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 116 | contains "json_new(directory / 'RECEIPT.json', receipt)"
C06 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 124 | contains "radius source does not match its scoring receipt"
C07 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 149 | contains "except Exception as exc:"
C08 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 199 | contains "CERTIFICATE_FAILURE.json"
C09 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 107 | contains "scorable=False, reason='not all 30 scoring frames valid'"
C14 | line | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | 20 | contains "before its development label access"
C10 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 166 | contains "packing['status'] != 'ready'"
C11 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 112 | contains "write_window(dict(window_id=wid, scorable=True, best=best"
C15 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 312 | contains "必须在查看任何 Wayformer 策略收益前锁定"
C16 | sha | T5\cl807_wayformer_noise_production\DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 143778a5fafe028377aaa36e15b9494dffb70c3f5a6f35d28684c12e6513c2c0
C22 | line | T5\cl788_wayformer_ledger_stage_b\code\packing_gate.py | 18 | contains "return dict(status='settled', comparison='include', decision_sha256=None,"
C25 | output | T5\cl788_wayformer_ledger_stage_b\records\s05_full_01\INPUT_PREFLIGHT.json | regex "positive_L_cuts": ?\[19\.0, ?44\.0\] | exactly 1
C27 | output | T5\cl788_wayformer_ledger_stage_b\records\rehearsal_r4_exec_01\build_log_full.json | regex "h5_sha256":"b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560","host":241 | exactly 1
C28 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 136 | contains "Rebind the per-seed scoring unlocks of F2:112 to this plan and the Wayformer seeds"
C29 | line | T5\cl131_post_seed2_tools\tools\cl131\common.py | 72 | contains "or unlock.get('phrase') != 'DEV-UNBLIND:%s:%s' % (purpose, reg):"
C30 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 318 | contains "nuPlan F3 两比较各自均值及双侧 95% 上界严格 <0"
C31 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 184 | contains "raise ValueError('label window requested more than once')"
C32 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 91 | contains "raise ValueError('registered T6 residual exceeds tolerance')"
N01 | nocode | 对放行条件的要求，不是对现有代码行为的断言
C40 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 82 | contains "raise ValueError('registered decomposition residual exceeds tolerance')"
C41 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 39 | contains "raise ValueError('scoring requires the registered 30-frame coordinate and mask shapes')"
C42 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 44 | contains "raise ValueError('nonfinite scoring coordinates')"
C43 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 59 | contains "certificate-ledger values of its quantities are reported descriptively"
C44 | line | T5\cl149_seed2_usability_gate\cl149_gate.py | 197 | contains "center_gt_trajs=np.asarray(gt), center_gt_trajs_mask=np.asarray(mask)"
C45 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 42 | contains "gt = np.array(gt[:FRAMES, :2], dtype=np.float64, copy=True)"
C46 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 58 | contains "no further label access is made for the certificate ledger without the owner's ruling"
C47 | line | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_CERTIFICATE_R7_GUARD_STOP_20261130.md | 14 | contains "0.434104114"
```
