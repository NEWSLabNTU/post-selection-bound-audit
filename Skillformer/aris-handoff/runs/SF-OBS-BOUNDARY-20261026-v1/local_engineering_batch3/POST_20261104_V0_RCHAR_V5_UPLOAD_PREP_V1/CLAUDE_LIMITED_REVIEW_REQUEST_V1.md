# Claude 有限核对请求：rchar-v5 工具上传准备与 bundle fail-closed

请做一次 cross-family 有限核对。请记录审查者身份、模型家族和会话是否 fresh。

## 范围 A：上传准备

核对：

1. 12 文件是否覆盖 formula v4/v5、worker v14/v13/v12/v11、supervisor v11/v10/v9、receipt v5/v4/v3 的固定 SHA 闭包；
2. 新远端目录是否 fail-if-exists，且只写本线 `tools/scaleout_rchar_v5_v1`；
3. 是否在首次写入前等待原四项硬门槛，上传后逐文件核 SHA/mode400/nlink1；
4. gate v10、runner v5、WK evidence v1 的绑定是否一致；
5. 本地测试是否真实走 init/open/runner/close，仅替换最终 SSH Popen，且没有修改真实 policy；
6. 前次 PASS 的 C1/C2 是否如实保留。

关键文件：

- `RCHARV5TOOLS01_UPLOAD_EXECUTION_REQUEST_V1.md`
- `RCHARV5TOOLS01_POLICY_INIT_DRAFT_V1.json`
- `RCHARV5TOOLS01_LOCAL_PREPARATION_REPORT_V1.md`
- `test_rcharv5tools01_policy_to_ssh_boundary_v1.py`
- `TEST_RESULT_V1.json`
- `../SCALEOUT_BATCHES_20261031/rcharv5tools01/{plan.json,control_upload.sh,control_upload_manifest.json}`

## 范围 B：明早 bundle 阻塞

核对 `V0_TOMORROW_BUNDLE_PREPARATION_BLOCKER_V1.md`：builder v2 是否确实拒绝 `FAILED_PRESERVED`，ledger v2 的 retry 是否确实要求固定 SHA approval；没有生成 bundle 是否为正确的 fail-closed 行为。请不要把“建议新增 retry-planning 版本”误记成已授权实现。

## 输出

- `PASS` 或 `BLOCK`
- blocking / non-blocking 分开
- 明确本核对不授权服务器连接、上传、真实数据读取、policy init/open 或批次执行
