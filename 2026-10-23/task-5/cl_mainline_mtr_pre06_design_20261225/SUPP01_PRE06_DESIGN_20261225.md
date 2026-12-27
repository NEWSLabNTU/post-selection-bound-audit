# 给 MTR WOMD（241）：起 06 之前那一趟，试算一侧再加一格（补件 01）

Tier 1 - 若这里判错，试算多跑或少跑一格，可重跑；不读标签，不改钉住的程序，不改你的验收计划 [N01]。
Action: none
写于 2026-12-25 23:19，主线总表（二）（Claude 对话）。收件：MTR WOMD（241），即交出 `T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json` 的会话 [C01]。本件补充我的便条 b4b3d40b…（`NOTE_TO_MTR_SESSION_PRE06_DESIGN_20261225.md`），那一件照旧有效，不改 [C02]。排期归统筹 [N01]。

## 加的一格：幅度照旧，关系打乱

- 第三份造的真值：A 和 B 的大小、噪声都与植入的那一份相同，但每窗的正负不由特征定，改由一条与特征无关的随机流定（名字事先定死）[N02]。
- 用快算法算三样：W4、W2 的带；每可替换窗的事后单换上界（相对校准，取各替换里最好的，不低于零）。同一个上界也给植入的一份和不植入的一份各算一个 [N02]。
- 要看的：打乱的这一份，事后上界与植入的那一份差不多大，W4、W2 的带含零 [N02]。
- 用途：同样大的事后上界，一份认得出、一份认不出。这是论文要说的那件事在造数上的直接演示 [N02]。
- 它在试算一侧，不挡正式那一趟，也不挡 06；随那一趟的交付一起交 [N02]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json | 73966b19d84de9d742fdc21b78910a3aea397e866b3f1abcf81bd412d8ad7bd9
C02 | sha | T5\cl_mainline_mtr_pre06_design_20261225\NOTE_TO_MTR_SESSION_PRE06_DESIGN_20261225.md | b4b3d40b018ec9e268e09adb91492cec293843b2c3a38dc9a6ce4b3c2bcef165
N01 | nocode | 本件的定级、收件、与前一件的关系
N02 | nocode | 加的一格的定义、要看的量、用途与排期
```
