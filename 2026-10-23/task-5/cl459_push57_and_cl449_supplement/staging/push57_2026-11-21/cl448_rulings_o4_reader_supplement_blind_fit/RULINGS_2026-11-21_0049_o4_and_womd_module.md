# 裁定记录：盲终拟合失败后的重启（O4）与 Wayformer 的 WOMD 部分怎么登记（2026-11-21 00:49，UTC+08:00）

审查方记于 2026-11-21 00:51。

## 背景

第 34 轮问询（问询包 `ae52d8e1…`；Codex 回答 `5b67a979…`；Fable 5.2 回答 `3bfa73e4…`；读取 `cl446_round34_reading_and_wayformer_rulings\READING_ROUND_34.md`，`cc7bc0ed25136105c696d49b657e2494124df7d34cdbf191aca142999ecbc5689`）。审查方 00:3x 的回复给了建议：Q-B 采两方一致的做法；Q-A 不设上限、加 Fable 的五个条件；Q-C 取 Codex 的方案。

## 用户原话（00:49）

「1.Q-B（P_diff 训练到一半中断）：同种子从第 0 步重来。一旦发生过中断，论文不能再无条件写“每系统拟合一次”，要附一句披露。
2.采取你说的"不设上限，加五个条件".
3.Q-C（Wayformer 的 WOMD 部分怎么登记）：现在只登记 nuPlan；WOMD 以后单独登记，并标明登记时已经知道哪些结果。」

## 裁定的内容

1. P_diff 训练中断：同种子从第 0 步重来；发生过中断，论文不得无条件写“每系统拟合一次”，须附披露。
2. 读过标签之后、封存之前失败：允许重启，不设次数上限，附五个条件——
   - 只在退出状态非成功时重启，绝不因为某个可读字段的取值而重启；
   - 第一份封存成功的结果即为定案；
   - 未封存的部分输出不读、直接删除；
   - 每次启动都记入访问记录，并在论文里计数；
   - 真实拟合之前，先在替身标签上启动两次，两次的输出摘要须逐位相同。
3. Wayformer 的 WOMD 部分：现在只登记 nuPlan；WOMD 以后单独登记，并标明登记时已经知道哪些结果。

## 审查方补充（待确认）

- 两份问询回答都指出：失败发生在哪个阶段对操作者是隐藏的，所以第 1、2 条在执行上是同一条规则——任何“读过标签后未封存即结束”的启动，都按第 2 条重启，重启即从头（含 P_diff 从第 0 步）。
- 第 2 条所说的重启用同一份冻结代码、输入与绑定。代码有缺陷时，只许不改任何数值运算、经复审并在替身上演练过的修复（两份回答一致，审查方在建议里写过，用户的“五个条件”原话未含这一句，故列在此处待确认）。只有改数值才能修好的，该系统记为失败。
- 第 1 条的披露句，建议用：“One P_diff fit per system was completed, sealed and used (fixed seed, 3,000 steps, no search). For system s, k launches were interrupted and restarted from step 0 under a ruling timestamped before the first launch; no output of an interrupted launch was read or kept.”
- 本裁定须在第一次真实启动之前随外部时间戳推送。
