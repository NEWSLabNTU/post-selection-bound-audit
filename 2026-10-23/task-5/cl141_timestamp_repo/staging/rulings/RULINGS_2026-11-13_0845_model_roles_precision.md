# 用户裁定原文：2026-11-13 08:45（UTC+08:00），模型角色与评估精度

- 背景：审查方 08:4x 交付登记修订稿 v0.3（`REGISTRATION_AMENDMENT_STAGE2_v0_3_DRAFT.md`，aa6e364ba4abc3ce89496bc563d15b25abd386b2510412dd754d786d37ee8c0e），其中 Q3(b)（模型角色）与 Q2（评估精度，A4）请用户确认。
- 用户原文（逐字）：

现在确认：
1.AutoBot主确认、Wayformer 次要复现、之后还要寻找第三个模型加强验证；
2.A4评估用 `highest`
其他裁定我想先听听你的意见

- 效力：
  1. AutoBot 为主确认研究；Wayformer 为次要复现。这是对 V1.2 §3.1（第 127 行"Wayformer：主确认模型"）的修订，并闭合 CL122 的 R2。之后要再找第三个模型加强验证；第三个模型的选择、角色与登记另行确定。
  2. 评估统一使用 `float32_matmul_precision = highest`（修订稿 A4）；训练仍为 `medium`（F9，11-01 16:09）。
  3. 修订稿其余待裁定项（Q1、Q3 的 (a)(c)(d)、Q4–Q13）本次未裁定。
