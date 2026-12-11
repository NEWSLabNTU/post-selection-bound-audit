# 裁定记录补充 01：B4 改判保留设计 P5 条、放行走查的五条要求、B3 两种读法都做、正对照判据、补充 02 作废

级别 1 - 写错的代价是放行走查漏掉负责人要求的条目，或执行方收到含不可能情形的合成派发；恢复途径是本补充不放行任何解锁，走查与修订进 GPT 一侧终审。
Action: none
写于 2026-11-30 12:03，CL417 审查会话，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4。补充对象：本目录 `RULING_CL770_GATE_FOLLOWUP_20261130.md` [C01]。依据：负责人 2026-11-30 12:00 的意见。可能的花费：无。

## 1 裁定的内容（逐句对应负责人原话）

1. **B4 改判：保留第 253 行 [C02]，按审查方的补救做。** 在打分解锁内建本臂 store、生成本臂切片，按 1e−9 与 `metrics.py` 的 H、Hdel 核对；另外正面核实两臂没有任何策略输出和新特征表。原记录第 1 节第 5 条（负责人单独裁定 B4）由本条替代。
2. **放行走查还要写明五条：**
   - (1) 登记的打分结果先写盘；store 也先写盘，再跑 convert。convert 失败时可以离线重跑，不再开真值。
   - (2) store 采集或 convert 失败，按第 253 行只挡住盲 T3，不作废该臂已花的打分访问。依据：第 253 行规定同臂对账通过后才进入盲 T3 [C02]。
   - (3) convert 的新身份入口另加，三个正式种子的原路径字节不变。第 253 行也要求程序只接旧切片时先补接入验证，不能冒用旧身份 [C03]。
   - (4) store 采集是进入一次性真值进程的新代码，进入之前要像 B7 那样按真实顺序在合成真值上演练一遍。
   - (5) 每臂约 169 万动作的重算耗时按 CL169 的历史耗时估算，写进走查。
3. **B3：** 日志条目排在最前，失败就停在那里，两臂一次访问都没花。B3 可以有日志，不需要裁定。
4. **第 253 行 [C02]"与原表核"的两种读法两项都做：** 一是两臂各自的切片与 `metrics.py` 比；二是 B3，正式种子的已存表与 `metrics.py` 比。
5. **正对照判据：** 训练窗口上 J 的 D5 带下端严格大于 0，随修订送 GPT 一侧终审。修订稿先读完设计里 δ、c 的定义段（D5 节）再交。
6. **补充 02 作废**，由补充 02b 替代。原因：P1 列的"N_w > 14 但 L_w = 0 的窗"不可能出现，因为 `metrics.py` 强制 L_w = max(N_w − 14, 0) [C04]。改为 N_w = 15、L_w = 1 的边界窗，并写明不要为它构造不合规数据。补充 02 [C05] 没有发出。

## 2 审查方补充（待确认）：第 (5) 条的历史耗时，已从原始记录读出

- **种子 3：** store 采集共 1,688,922 个动作、2,915 窗 [C06]，墙钟 2 分 43 秒 [C07]，峰值内存约 392 MB，在 241 上以 nice 19 运行。
- **种子 2：** 开始 09:48:13 [C08]，结束 09:51:01，墙钟约 2 分 48 秒。
- **对两臂的估算（推断）：** 两臂各 1,688,922 个动作，与种子 3 的动作数相同。如果放行时 241 的负载与 11-14 相当，每臂 store 采集约 3 分钟，写进走查时标为估算。
- **对走查的含义：** store 自己打开 H5 [C09]。走查要写清它在该臂打分解锁内怎么拿到同一份授权：是同一个进程，还是同一份解锁文件，以及日志怎么记。这是第 (4) 条演练要覆盖的一步。

## 3 审查方的错

补充 02 的 P1 里写了"N_w > 14 但没有候选"的窗。`metrics.py` 第 48 行 [C04] 我在把关时读过，写派发时没有拿这条情形去对照它。补充 02 已作废。按规则 8，同类错误（派发里写的预期没有对照代码）记 TALLY +1。

```claims
C01 | sha | T5\cl770_cl417_eval_implementation\RULING_CL770_GATE_FOLLOWUP_20261130.md | 38584c6955df4124c34496c9188cddbf73e5a3aa67893cd6762ed478ac0bcaab
C02 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 253 | contains "同臂对账通过后才进入盲 T3"
C03 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 253 | contains "程序仅接旧切片时，先补相应接入验证及授权，不能冒用旧身份"
C04 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\metrics.py | 48 | contains "== max(count - K, 0) and len(set(candidates)) == len(candidates)"
C05 | sha | T5\cl770_cl417_eval_implementation\SUPPLEMENT_02_CL770_SYNTHETIC_METRICS_VS_CL173.md | c6c8bbd68af9b0510f05ae550d2d1db569c8b8fbbaddcb5a71bde5ab90051dc1
C06 | output | T5\cl169_seed3_posthoc_replication\results\store\store_s3.json | regex "n_actions": 1688922, "n_windows": 2915 | exactly 1
C07 | output | T5\cl169_seed3_posthoc_replication\results\store\store_s3.time | regex Elapsed \(wall clock\) time \(h:mm:ss or m:ss\): 2:43\.20 | exactly 1
C08 | output | T5\cl169_seed3_posthoc_replication\results\store\store_s2.json | regex "started": "2026-11-14 09:48:13 \+0800" | exactly 1
C09 | line | T5\cl169_seed3_posthoc_replication\cl169_store.py | 236 | contains "truth = SC.H5Truth(header['split'], a.h5, a.cache, 'scoring', load_json(a.dev_unlock_json))"
```
