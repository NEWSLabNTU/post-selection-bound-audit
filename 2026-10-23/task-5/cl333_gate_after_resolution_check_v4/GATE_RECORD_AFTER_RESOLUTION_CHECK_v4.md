# 审查方把关记录：v4 消解核对之后（2026-11-19）

写于 15:27 之后（UTC+08:00）。记录人：审查方。照用户 13:04 的分工，审查方只把关，不核对事实，不改写材料包。WOMD 评估真值没有读过。

## 输入

`cl332_resolution_check_v4_round25_26\RESOLUTION_CHECK_REASK_PACKETS_v4.md` `adb9a36fd0cd1a2a814104a7aaca3d4414d5d1da82baf6b9c06bd307242aa303`，本机核过 SHA。

## 结果

- 两份材料包都没有 MUST。
- 第 26 轮 v4 没有新意见，原样定稿。
- 第 25 轮余一条 SHOULD：第 74 行的一句解释，与第 17 轮其中一份回答的句子相近（"the same interpretation across seeds with different T"）。数学本身两边都用，不构成归属的线索，但句子层面的相似可以避免。

## 处理

采纳。只替换这一句，用核对方给的句子：

- 原句："This gave the interval cutoffs the same interpretation across seeds with different T."
- 新句："On this scale, matching ordinary transfer gives S = 0 and full retention gives S = 1 wherever S is defined."

由 S = (R − T)/(1 − T) 直接推出：R = T 时 S = 0，R = 1 时 S = 1。

改动只有一句，用的又是核对方自己的措辞，所以不再做消解核对。起草方出 v5 后，审查方用逐行比对确认只有这一句不同，然后作最终把关。

## 定稿

- 第 25 轮：v5（待交付）。
- 第 26 轮：`PACKET_ROUND26_v4.md` `f09c60e96ab008aa27575708cbf384c25c9f18b048429edcaaf9d11fa08f89c0`。
