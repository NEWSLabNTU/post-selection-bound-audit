# Excerpt of AMENDMENT_REQUEST.md: the v6.2 decision, review and confirmation (verbatim; 2026-11-15)

## 2026-11-15 — 用户决定：校准批次 1 中 output_only 三条的时限处理（选方案 1；修订 v6.2 草案待复审）

- **背景：**
  - 校准批次 1（a4_s2u_ce286e9e_b1）的第一段读回 r1 与 C7 证据读回 e1 都已 PASS。
  - ucal_raw_1001–1003 为 CAL_PASS。
  - ucal_out_1001 在第 30,321 步（共 38,400 步）撞上单条 5 小时上限。失败记录为 "training time budget exceeded"（OTHER / time_or_authorization_limit，pre_step_check），分类为 STOP_REPORT，原因 TIME_LIMIT，不判数值失稳。
  - 批次随即暂停，ucal_out_1002、1003 未开始（REQUEUE_UNDER_APPROVAL）。
  - 按修订 v6.1 第 7 条，时限属于"停下报告"，compute_u_v4 给出 STOPPED_REPORT，没有 U；登记重试只覆盖 OOM 与断连。
  - 按 5 小时跑到 30,321 步的速度估算，跑满 38,400 步约需 6.3 小时，超过用户定的单条上限 6 小时。
- **向用户提出的三个方案：**
  - ① 把时限当作基础设施问题，给 output_only 三条足够跑完的时限并重跑（对这三条放宽 6 小时上限）；
  - ② 保留 6 小时上限，设法让 output_only 跑快；
  - ③ 接受 STOPPED_REPORT，改用别的方式定 U。
  Claude 倾向方案 1。
- **用户原话**（2026-11-15，台北时间约 10:30，回应上述三个方案）："方案1"。
- **决定时已看到的内容：**
  - 六条的第一段状态；
  - ucal_out_1001 的失败记录（类别、种类、步数）；
  - raw 三条的门槛结果，包括最后 5 个计划点 V0 的中位数 0.337 / 0.352 / 0.378（38,400 步一侧的 raw 值）。
  没有看 ucal_out_1001 的 V0 曲线：前缀曲线已取回本地，但未打开。确证集 B 与测试集都未读取。
- **依据与先例：** 2026-11-10 的诊断批次时限例外（方案 2，v5）。当时用户授权 Claude 自行判断这类时限问题。
- **下一步：**
  - 修订 v6.2 草案 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/AMENDMENT_V62_TIMELIMIT_DRAFT_V1.md` 先送 Codex 方法复审；
  - 通过后实现。需要改代码，单独设计、单独复审；
  - 每个服务器动作仍单独批准。
  在此之前，三条 output_only 都不重排。
- **方法复审：** Codex（CODEX_REVIEW_ATTEMPT30，用户转交，跨家族）PASS，没有阻断。复审的是草案 V1，SHA-256 `64923b5422e00836c9a35182f13c1f5ac7cfd57db2b2391a444c883d976e3956`。
- **草案 V2：** `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/AMENDMENT_V62_TIMELIMIT_DRAFT_V2.md`（SHA-256 `1a44d42beb3de0dd05ef0f408085d9b1f5eb77f99f782bad6002fd3d79c8a4e4`）。只按非阻断意见第 2–6 条改写措辞，规则没有放宽：
  - 时限情形写成逐条明确的规则：在 10 小时上限下撞时限一律 STOP_REPORT，包括 1002、1003 的第一次；
  - 例外的资格条件改为精确的报错信息加检查位置；
  - 写明 30 小时不是总预算；
  - 更正 raw 中位数的用途：它们是学习门的统计量，不是计算 g 用的最低值；
  - 逐项写明决定时实际显示过的内容；
  - 写明这是看过部分结果之后的资源修订。
- **待用户确认：** 复审要求用户明确确认文本，包括 10 小时上限。确认之后修订生效，然后才做实现的设计与复审。
- **用户确认文本（原话）：** "确认 v6.2 1a44d42beb3d"（2026-11-15T02:40:00Z，应用记录时间）。确认的是草案 V2，SHA-256 `1a44d42beb3de0dd05ef0f408085d9b1f5eb77f99f782bad6002fd3d79c8a4e4`，其中包括 output_only 三条的 10 小时上限。
- **状态：修订 v6.2 已生效（方法文本）。** 下一步是实现的设计与复审，每个服务器动作仍单独批准。三条 output_only 在实现复审通过、批准之前都不重排。
