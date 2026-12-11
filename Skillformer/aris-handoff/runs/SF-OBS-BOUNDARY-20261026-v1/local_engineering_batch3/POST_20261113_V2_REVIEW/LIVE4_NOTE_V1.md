# BATCH_LIVE4 review note (2026-11-13)

中文摘要：
- **部署：** v2 已部署到 RERUN_V1_241，与暂存目录逐字节一致；冻结的 v1 副本是 RERUN_V1_241F。
- **第 12 轮之后的改动：**
  - 委托原文补全，SHA 改为 4a734441…；v5.5 修正文本 SHA 改为 2f28cafd…（补写由 Codex 执行停止一事和复审记录）；
  - 冻结 v1 分类器的子进程超时后改为报错；
  - v5.5 SHA 校验从导入时挪到 voided() 内部，因为服务器测试目录里没有项目文档，导入时校验会让测试失败。
- **测试：**
  - 241 回归（dep2t2）全部通过：site241 6、classify_241 24、siteiso_241 5、sup15_241 5；
  - 本地 batch_approval 7/7、batch_calls 13/13；
  - 部署后的 amended_state 输出为 NEXT_ATTEMPT(qraw1002, 2)。
- **规格：**
  - 条目依次为 qraw1002 k=2、qraw1003、qout1001–1003；
  - W 为 4 小时，启动授权到 2026-11-14T03:27:00Z，不需要上传；
  - 32 小时窗口，到 04:00Z 结束。
- **代理批准：** 复审 PASS 后由 Claude 依据委托代为批准，记录类型为 skillformer_rerun_batch_delegation_v1。最终化前，会对真实记录跑 v5.6 的 5 个用例。
- **时间：** 最后一次启动必须在 2026-11-13T07:49Z 之前（20.2 小时的启动授权必须落在批次有效期内）。

## Facts
- Deployed derive_site241_v2 into RERUN_V1_241 (byte-equal to staging RERUN_V1_241E_STAGE); frozen v1 profile RERUN_V1_241F (full copy after r1).
- Changes after API_REVIEW_ATTEMPT12 (DIFF_DERIVE_SINCE_ATTEMPT12_INPUT.txt is the diff from the derive script as reviewed in 12 to the deployed one):
  1. the delegation file now holds the user's whole message (Parts III–VI restored), pin 4a734441…;
  2. v5.5 text: the executor fact (Codex did the stop with the same tool) and the review record, pin 2f28cafd…;
  3. TimeoutExpired of the frozen-v1 subprocess -> ValueError (fails closed into REPORT_USER);
  4. the v5.5 text pin is checked inside voided() when a void applies, not at import. Reason: dep2t1 failed on 241 because server test trees carry no project .md files; the local check is unchanged (fails closed).
- Tests on the deployed bytes: 241 dep2t2 ALL_PASSED (site241 6/6, classify_241 24/24, siteiso_241 5/5, sup15_241 5/5); local test_batch_approval 7/7, test_batch_calls 13/13; earlier evo241 6/6 (remote v16 unchanged since); deployed amended_state on the live ledger: NEXT_ATTEMPT(qraw1002, 2) with the voided row; evo_roles(op role_stores): both roots under /mnt/evo, 0 /home role strings.
- Spec: items qraw1002 k2, qraw1003, qout1001, qout1002, qout1003 (L out); W 14400; auth_expires_at 2026-11-14T03:27:00Z (window end 04:00:00Z minus 33 min); no upload (a4_dr_bundle2 PASS, unchanged bundle); window WINDOW_32H_20261113 (note quotes the user's words).
- Approval: after a PASS, Claude finalizes a skillformer_rerun_batch_delegation_v1 record labelled 用户委托代理批准, pinning the delegation file. Before writing it, check_batch_approval is run on the real record and on four mutations (wrong file SHA, no label, request after 2026-11-14T04:00Z, request before the delegation).
- Timing: a launch action is 72,660 s; it must fit before the batch validity (04:00Z on 11-14), so the last launch start is about 2026-11-13T07:49Z. With evo throughput about 3 items fit.
