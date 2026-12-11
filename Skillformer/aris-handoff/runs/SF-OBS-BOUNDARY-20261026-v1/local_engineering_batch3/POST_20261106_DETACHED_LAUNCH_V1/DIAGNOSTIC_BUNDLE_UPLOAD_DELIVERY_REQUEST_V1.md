# 诊断静态包上传草案 · Claude 复审请求 V1

这是 `CLAUDE_DETACHED_R1_AND_DRAFTS_REVIEW_V1.md`（`f0751b9804f1e2eac3f029c152a801f9ba3cc7f1083568834e2e04bf72147ce5`）所列的最后一份草案。条目为 `a4_raw_diag_bundle_20261106_v1` ATTEMPT1。本次上传部分只做了本地准备和合成测试。

| 文件 | SHA-256 |
|---|---|
| `R1_DRAFTS_V1/DIAGNOSTIC_BUNDLE_PREREQUISITE_V1.json` | `ffc8350ae305d1d38dc3889854f3e74fdc5df71548406541ba0b9ff33103b41f` |
| `R1_DRAFTS_V1/DIAGNOSTIC_BUNDLE_UPLOAD_PLAN_DRAFT_V1.json` | `7945d1405c5be49f4761f663dffe05300fca172af8a53309358c491adc895720` |
| `R1_DRAFTS_V1/DIAGNOSTIC_BUNDLE_UPLOAD_APPROVAL_REQUEST_DRAFT_V1.md` | `267ce46909d1bb40c082a479692df00db1ee32a0ccd77b521a8f35ec8d037445` |
| `test-evidence/DU_1793980633496228500/SUMMARY.json` | `03ea6354cb940a6933d31af37eebf56ea83f1975e454c3b4dff6b0c8562f731c` |

请核对上传计划与诊断 launch 前驱的 38 项路径和 SHA 完全一致、唯一远端根、120 s 和 2 MiB 限额，以及批准文本只覆盖静态包上传。gate/runner v9 沿用原字节。计划保持 DRAFT，尚无真实上传批准。

`test_a4_diag_bundle_upload_draft_v1.py` 在两个 policy 副本上走真实 init/open/runner/close/record-result。两组均只替换 SSH Popen，实际生成的 282,622 B 上行 payload 用生产解包器校验 38 项。合成回执 4,094 B，全部 SHA 正确时登记 PASS，篡改一项时登记 FAILED_NO_RETRY。两组测试前后的真实 policy SHA 均为 `f37f1c51c1d3ce10acd631851189b05f885952efbb7cb282d6c9ac4bd419aa3b`。该值已包含此前单独批准的旧 raw 回读登记，上传测试没有改动真实 policy。

旧 raw 的回读结论为 `UNRESOLVED`。旧任务占用与 `read2-final-20261105-hold` 均保留，诊断 launch 前置条件未满足。

请给出 PASS 或 BLOCK，区分 blocking 与 non-blocking，并记录审查者身份、模型家族和会话是否 fresh。
