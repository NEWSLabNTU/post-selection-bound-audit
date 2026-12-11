# CL788 演练 r5 过关与补充 05：补回读、建全量缓存，为全量前向准备证书并发检验

Tier 1 - 写错的代价是多一轮或多建一次缓存，均可重做；不读标签，不跑全量前向。全量前向（Tier 2）另行放行。
Action: run [cl788_wayformer_ledger_stage_b/code/run_stage_b_r5.py]
写于 2026-11-30 12:07，CL779 审查会话（skills 发布 `T5\cl635_skills_release_active`）。收件：CL471 训练执行方，即交付 `REPORT_CL788_REHEARSAL_R5_STOP_20261130.md` 的会话 [C01]。核对纪律 v4 照附 [C02]。

## 1 过关结论

四窗演练过关。我独立核过的事实：
- r5 代码清单 45 项复算一致 [C03]。账本只在“唯一不过的项是固定置换”时继续：T5 重复不过仍然拒绝，控制记录原字节写进账本头 [C04]。
- I1：142 上绑定的 `wayformer.py`、`base_dataset.py` 摘要等于开训配置。写入器按锚帧距离升序取前 K，锚帧无效记 1e10 [C05]。
- I2：位置参数随置换同步重排后，16/16 通过，最大 3.82e-6 m，Top-1 不变 [C06]。
- I3：4 个 S0、239 个候选、124 个删除、7,409 个替换，违反均为 0 [C07]。
- 四步 rc=0：两份账本各 7,537 个动作，装批最大坐标差 0.0229 mm（低于 0.1 mm，状态 ready），访问前裁定 settled／include [C08][C09][C10][C11]。
- 第三颗训练的步时升幅最大 3.91%，在 10% 护栏内 [C08]。

调查结论（供科学解读用）：固定置换超线由按槽号的位置参数完全解释（甲）；本流程的全部动作输入都保持原生写入器的距离名次。是否就此登记新的对照，由负责人另定；在他定之前，账本头里的 hold 照旧保留。

## 2 本机越界检索的处置

三次本机递归检索超出派发范围（v4 D），另有一次内联脚本未先存盘（v4 B）[C01]。屏幕返回的只是文件名，没有打开任何文件内容，也没有产生与标签或受保护集合内容有关的信息。按事件记录，不影响任何结果，不重跑。

成因：你在找绑定代码的本机副本。今后需要的本机文件只按派发里列出的路径读；找不到就停下问，不做全盘检索。

## 3 补充 05 的工作（按顺序）

1. **补回读（只读）。** 取回第 3 节所列两账本的 HEADER／INDEX／COMPLETE、逐批 GPU 统计、装批 RECEIPT 与 DIFFERENCES、access_check，逐个复核 SHA-256。另做一次收尾探针：GPU 0 MIG 已释放，训练仍在。
2. **全量缓存（构建登记 (b)）。** 演练缓存已通过传输、接收、输入验收三步，登记 (b) 的条件已满足 [C12]。照登记建全量缓存：先写访问日志，再开 H5。随后做传输、接收与全量 `input_check`，其中 AutoBot 切点与三档窗数的复现门必须通过。不做任何全量前向。
3. **证书并发检验（四窗，20261007，GPU 0 MIG）。** 串行证书 20.56 动作/s，全量约 36 小时/颗（由演练实测外推，属于估计）[C09]。
   - 要守的性质：每个动作仍独立做批 1 前向；同一窗口的分片字节，在 4 进程、8 进程两种并发下都与已存的串行证书账本相同。
   - 不同则一律串行，差异原样交回。并发期间同样套用 10% 步时护栏。
4. **交回全量放行所需材料：**
   - r6 差异：范围从 20261007 与四窗扩到三颗与全量缓存，其余不变（基于 [C14]）；
   - 按实测改过的 WALK/EVIDENCE（排期、并发数、磁盘、续跑方式）；
   - 第 1–3 项的原始输出。

停下报告的情况不变 [C13]。

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/REPORT_CL788_REHEARSAL_R5_STOP_20261130.md | 34f585b47cd28da177d33a819b05241d79c8742df848ad3f8896b84c8c930b43
C02 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | cl788_wayformer_ledger_stage_b/SHA256SUMS_CL788_CODE_r5.txt | 5d87e52a72f648e2e99ea97cc4cc8a953c393ee15af461c5305407e22ac89a8a
C04 | line | cl788_wayformer_ledger_stage_b/code/controls_r5.py | 42 | contains "T5 repeat control failed or is incomplete"
C05 | sha | cl471_wayformer_training/remote/ssh142_log/0176_10.2.15.142/stdout.txt | 25eae52d2fc1c6f6f1403728a7fc856eb627d5455832a36580a4e2460d165f21
C06 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r5_exec_01/i2.json | f0cd28c61c80facb8deff6740565158d7c3147d601843c1246d31fde84c314a9
C07 | sha | cl788_wayformer_ledger_stage_b/records/I3_R5_RAW.txt | 73acc7b9669eaa1fab46fc40d5412a31dbb6cf0aabb5b1808a44b9c0b1d88a26
C08 | sha | cl471_wayformer_training/remote/ssh142_log/0180_10.2.15.142/stdout.txt | 650f2e67b38605801e0ca86e98d46411a593b5a15a41a1fce8fe6f571df66951
C09 | sha | cl471_wayformer_training/remote/ssh142_log/0181_10.2.15.142/stdout.txt | 343ebf559bd2212798252b15d34e26849f99dda7f8d68fe1ed04b7a5403591d0
C10 | output | cl471_wayformer_training/remote/ssh142_log/0182_10.2.15.142/stdout.txt | regex "max_xy_mm": 0\.0228928 | exactly 1
C11 | output | cl471_wayformer_training/remote/ssh142_log/0183_10.2.15.142/stdout.txt | regex "comparison": "include" | exactly 1
C12 | sha | cl788_wayformer_ledger_stage_b/BUILD_REGISTRATION_CL788_WAYFORMER_DEV_CACHE_r2.md | bf5d440d84df6598ffc631d8bb7caccf670683ce4683a4363fff1bdc76402e63
C13 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_01_CL788_REHEARSAL_r2.md | 5b0c3be9836e4b99105ddf62ed141bc6b393b99b728eef0d9f9d7ef27d9e9c3b
C14 | exec | cl788_wayformer_ledger_stage_b/code/run_stage_b_r5.py | 7b94d4234be7c28157375127fd7cfdd572abbfa7cbdbc5a1351979d6d2fca902
```
