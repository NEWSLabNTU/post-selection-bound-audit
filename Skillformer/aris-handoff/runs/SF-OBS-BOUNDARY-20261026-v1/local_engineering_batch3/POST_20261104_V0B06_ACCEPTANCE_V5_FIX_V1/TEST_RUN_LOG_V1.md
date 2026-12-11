# v0b06 验收器 v5 本地测试记录

- 日期：2026-11-04（Asia/Taipei）
- 解释器：Windows Python 3.9（与本批本地控制工具一致）
- 范围：只读本机已有工程证据；不连接服务器，不打开数值数组，不运行 loader。
- `py_compile`：PASS
- 测试入口：`test_validate_full_batch_acceptance_v5.py`
- 退出码：0

标准输出：

```json
{"numeric_arrays_opened": false, "schema": "skillformer_acceptance_v5_test_result_v1", "server_connected": false, "status": "PASS", "tests": {"actual_v0_formula_binding": "PASS", "altered_rchar_limit_rejected": "PASS", "invalid_role_rejected": "PASS", "real_v0b06_entry": "PASS_52_OF_52"}}
```

覆盖范围：

1. 用真实 v0b06 证据入口验证 52/52 父日志通过；
2. 用实际 V0 `ceil(old_formula * 11 / 10)` 绑定验证通过；
3. 篡改 rchar 限额的负例必须拒绝；
4. 非法 role 的负例必须拒绝；
5. 临时目录使用短根，避免 Windows 嵌套临时路径长度干扰被测逻辑。

本记录只说明本地工程验收测试通过，不是科学结论，也不授权正式登记、loader、下一批或释放 hold。
