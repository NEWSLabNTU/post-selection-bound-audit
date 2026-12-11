<!-- Relayed by the user in the Claude Code session on 2026-11-09 (~21:00 local), pasted verbatim below. Reviewer as stated: gpt-6.1-sol, effort xhigh, same Codex review session as rounds 1-2; cross-family relative to the author. Request: CODEX_REVIEW_DISPATCH_V3.md. User's accompanying words: "还是block，不过我觉得是不是GPT的复审意见也不一定对？你看看呢 可以在修改一轮然后送审" -->

**复审模型 `gpt-6.1-sol`，推理强度 `xhigh`。** Codex / OpenAI GPT 家族，对 Claude Opus 5.5 / Anthropic 的跨家族复审。

15 个送审及参考文件的 SHA 均匹配，上轮回执也已核对。服务器存证显示预算测试 4/4、停止工具单元测试 6/6、dummy 自测 8/8。两条真实预热进程的存证仅核验了身份。本轮未连接服务器、运行测试或训练，也未修改文件。

上轮第 **1、2 项已关闭**。清单已调用 `compute_u_v2.py`，并明确遇到待裁定或未确定状态时不冻结 U。预算工具已按 L、Q-a、Q-b 分段计数，分开所选候选与混合样本，并将准入占用与训练并发区分。第 **3–6 项**仍有以下阻断。

## 阻断项

1. **D4 保住了反证，但遗漏了完整数据下的 `limited_support` 分支。** 决定记录第 125–128 行和草案第 96–99 行先处理缺失，再写 `not_supported`，最后将“其余情形”判为 `indeterminate`。按字面，72 条及 codec-2 都完整、方向和敏感性条件全部满足时，也会落入“其余情形”。应明确保留预注册第 553 行的全部条件。有效反证仍可判 `not_supported`，必需作业缺失只阻止 `limited_support`，其余才是 `indeterminate`。C8 只报完整性状态的修复正确。 [D4 决定](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/DELEGATED_DECISIONS_V2.md:123) · [预注册判定](D:/Codex/Skillformer/aris-handoff/config/preregistration.json:552)

2. **E 解开了网格冻结的循环，但未落实 U 的批准来源。** D3 第 58–64 行及设计第 12、25–33 行把 `compute_u_v2` 的输出 SHA 当成冻结 U 的依据。该工具始终写 `final_U=null`，SHA 只能证明候选结果。E 的 gate 应同时核对候选结果和用户确认的具体 U、规模及必要裁定，拒绝从未解决的结果直接开跑。另需修正 D3 第 91–98 行的重试口径。`NOT_STARTED`、`UNKNOWN` 和传输失败不能一律获得一次基础设施重试。尤其 `UNKNOWN` 可能仍有远端进程，须先确认终态和占用。Q 第一段应写明已有认证失败、同时还有未启动或未解析 run 时如何收尾和决定是否进入第二段。 [D3 决定](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/DELEGATED_DECISIONS_V2.md:55)

3. **E 专用口径可以独立成立，但两个新增检查还缺可执行的验收条件。** 将完成步数改为 U、把警报起点设为第 4 次定期评估、用同 q、同 head、同种子、同时程的上端参照做 1.5 倍比较，可以作为单独批准的工程口径。它不替代原 §3.4 的 19,200 步和两臂全种子义务。写入前须明确哪些 E run 要过学习门，特别是 Q 的 `1e-3` 何种学习失败足以触发换网格。设计第 40–49 行还应给 E-det 补上 D6 所需的吞吐指标和放行标准，目前只有逐位比较。C10 的“每条 E run 的最佳 checkpoint”也应区分已验收产品、失败前缀和无 checkpoint，并列出无法评估的 run。预算输出应单列这两个动作的已知 GPU 成本。 [E 设计](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/FORMAL_GRID_CHAIN_DESIGN_V3.md:34)

4. **正式链的 COMPLETE 验收和失败分类仍有断点。** 设计 C3 要核对全部 steps、step-0 和无截断，C7 却把原始日志放在第二次回传，且只明确写了正式 q 批次。应区分首读的终态及占用验收与第二读的记录器验收，写明 E、E-det 和正式批次都在哪一步取得可用资格。日志未验收时不得宣告工程门通过或放行正式选择。另一个实际缺口是 C3 的 `NUMERIC` 清单漏掉更新后参数或 AdamW 状态非有限，以及 V0 预测非有限。应保留 `worker_finalization`、`parent_acceptance` 等现有失败阶段，明确 `failure_class` 的字段与证据，并补测这些路径。按认证失败类型暂停、保留已启动作业及单独审批续排的方向正确。 [C3–C7 设计](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/FORMAL_GRID_CHAIN_DESIGN_V3.md:69)

5. **`warm_stop_v3.py` 的独占记录没有实现探测单次消费。** 第 208–211 行的记录目录以 mode、target、probe 三者命名。同一份同时看到两个 PID 的探测，可以分别为 `w0658` 和 `w0728` 创建两个目录并发送 SSH。第 129–139 行也没有核对 `INSPECTION.probe_label`、原始探测命令或对应 warmer 的精确路径。应在第一次 SSH 前按探测身份做一次性独占占用，并沿用已审探测记录的校验口径。当前测试只覆盖重复创建同一个目录，未覆盖跨目标复用。 [停止工具取证](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_DIAG_BATCH_V1/warm_stop_v3.py:119)

6. **真实 warmer 暂不能用 v3 安全停止。** 第 80–86 行所谓 KILL 前复核，只是在同一份 `SCAN` 快照上过滤 SID 和 UID，再向数字 PID 发信号。它没有重新验证存活成员的 `/proc` 起始身份，也没有证明 TERM 后看到的组仍是原组。第 95–96 行还可能把成员筛选出错当成空组。传输判定也有一处矛盾，第 185–186 行在复扫打印 `EMPTY` 后若 SSH 非零退出，仍会记录 `STOPPED_AND_RESCAN_EMPTY`，虽然 CLI 返回失败。应把信号绑定到可证实仍属原 warmer 的进程身份，扫描或身份不明时停止，并让失败、超时和成功标签与传输证据一致。dummy 自测证明了正常 TERM/KILL 路径可用，未覆盖这些失败路径。 [停止工具信号路径](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_DIAG_BATCH_V1/warm_stop_v3.py:51)

**非阻断。** Fable 的 SHA、Q 备用网格归因、L 的 joint 偏离披露及 D7 授权边界均已修正。草案第 126–127 行仍引用设计 v2 和预算 v2，应随送审版本更新。预注册写入、Q 下 joint 身份变更、规模确认、删除和 B 仍由用户决定。

VERDICT: BLOCK
