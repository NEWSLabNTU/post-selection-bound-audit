# D v0.39：完整 recording 一致性与生命周期试验输入锁定

仅本机准备，尚未执行。C 新版契约/代码/额度到齐后才接合，不改 C 文件，不生成生产批准。

选择第 6 批冻结 24 recordings 按 `(anchors, recording_id)` 排序的下中位（零基 index 11）：原 ordinal 23，`2021.08.25.17.55.51_veh-41`，**151 个完整锚点**，原提交 521,486,336 B。原子名单 SHA `8ad4aa154fb6f3f647e954463a06c29572cb804b07ebc538278b2803e2ff4088`。这不是全源 recording 的所有时刻，而是原生产冻结名单中该 recording 的全部 151 锚点，不能截成微子集。

原 scene expected SHA 逐条保留（v0.33 既有实际读取也逐条一致）；新路径每条与这些原 expected SHA 比。相同仅支持此 recording、此版本的字节一致性；不同必须停止并逐字段区分 volatile metadata 与语义差异，不能自动按语义等价放行。

第二笔固定复用原 tiny01 第一条：`2021.09.07.15.28.24_veh-40@1631029238000722`，token `f235089e63635dfe`。不另挑选，总计 2 recordings / 152 scenes。完整 recording 在前，便于检验其 runtime/publish 都终结后再进入第二笔。

两笔每根必须留真实 commit 时和 dispatcher 退出后完整逐文件/目录快照，published tree 零差异。另用实际 ledger 事件和派发时间证明：rec0 worker 写完→退出前真实 actual 转 HELD→父 wait/身份退出及无遗留 writer→close 稳定 residual→publish COMMITTED→rec1 reserve/spawn。不能只检查最终状态；没有新的 quiescence 例外。

测量各 child spawn→转换就绪、实际转换、hold、wait、cleanup（含 close）、publish commit 和总时长。必须从实际阶段记录取值，缺失不得由消息时间或旧速率反推。若 C 没有必要的 ready/转换边界时间接口，先报精确缺口，不把创建进程当转换就绪。启动开销计入新速率参考；不再将旧 1.495 scenes/s 作为新路径承诺。

通过原冻结 FORMAL_PLAN 完整 SHA 复核第 7–20 批：**14 批 / 436 recordings / 49,751 anchors**。这是计划计数，不是新运行速度预测。runtime/publish 同时在途、runtime 最终残留及四道硬预算闸仍须待 C 数值接合后重新核算，不能用旧预算 PASS 代替。

本轮未 SSH、未重转、未 close、未动任何生产记录。旧历史 source reacceptance 与第 6 批 index-only 条件不因此豁免；生产仍等根会话明确范围。
