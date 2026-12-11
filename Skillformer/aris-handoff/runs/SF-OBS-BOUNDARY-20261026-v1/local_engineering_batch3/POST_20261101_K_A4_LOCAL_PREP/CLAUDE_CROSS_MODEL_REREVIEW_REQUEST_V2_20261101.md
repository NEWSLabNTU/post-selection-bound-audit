# 请 Claude 对 K adapter 修复做一次跨模型重审

请只读审查；不要改文件、连接服务器、读取真实/mini 数据或数组、运行或冻结 K、
运行 A4。请给唯一总判定 `PASS` 或 `BLOCK`，列 blocking/non-blocking，记录模型/
提供方和会话是否 fresh。若仍有 blocking，执行者按用户决定停下询问，不开下一轮。

## 1. 上轮与本轮范围

上轮回复 SHA-256：
`c90872a7bae6800058a26fe66d4204a0edd78144cfd7bb596513ebe47069673a`。
唯一 blocking 是 adapter 要求完整时间线只含冻结 A，并在集合比较前处理其他角色。
filter v4 和 A4 gate 上轮无 blocking，本轮未改其科学逻辑。

请重点审查：

1. v2 是否先按 `recording_id` 从完整固定 SHA payload 选择冻结 A，再调用真实
   `timeline_index()`；
2. B、D0/V0、未知和不可识别记录是否不验证 body、不保留；
3. 是否仍绑定原完整文件 SHA，并拒绝冻结 A 缺失或重复；
4. poison 夹具是否真的包含 B、其他角色和不可识别项，能抓到越界读取；
5. provenance 和后续 stream 是否只包含冻结 A，且没有读取未来或目标字段；
6. 是否如实保留 `-I` 生产入口接线、逐条比较、缺 pose 真实计数等后续阻断项。

## 2. 关键文件与 SHA-256

| 文件 | SHA-256 |
|---|---|
| `aris-handoff/tools/formal_k_a_filter_integration_v2.py` | `ddb32fcdd3f22d637a2fe85556c14ed3f58d2ff9328ddcff271a2e31c07bff7d` |
| `aris-handoff/tools/test_formal_k_a_filter_integration_v2.py` | `f1bf6074a45e2098053d298b622f691e46078628ebebd40fa0e98089133253` |
| `run_local_synthetic_tests_v4.py`（失败捕获器，保留） | `efc846feb72227071ccc4a86343c76b18919c2f893cc9b7ae306c101c557d702` |
| `run_local_synthetic_tests_v5.py` | `96261b3eb3e074dd6c4f50e1769bfed800de0e51ebc7c81f81573ed248490645` |
| `LOCAL_SYNTHETIC_TEST_ATTEMPT4/HARNESS_FAILURE_RECORD.md` | `a3fda5e6213b0a02a74edd9652ceb41571344165ec7163c4bf2f83ca963a8cb7` |
| `LOCAL_SYNTHETIC_TEST_ATTEMPT5/summary.json` | `e32237e902081d8b6e9194a6b25a7480fb7f7d6eb4d9fe5f3535d5b5ff403f3e` |
| `K_A_FILTER_INTEGRATION_DESIGN_V2.md` | `7ae9eda8ccfeb7f9f833985c4ac5cab5651397120282d128f61c0b93673ee0d8` |
| `LOCAL_K_A4_PREP_REPORT_V2.md` | `3d26a093aa241cc18ab0c01d088c30e5e5d53c4f08c07e8bf47824df16135835` |
| `aris-handoff/tools/formal_a_lidar_filter_v4.py`（未改） | `995c3f95510294debf3b82e6eb916fef0c9357b5acbb58ec40fd41f573c62be3` |
| `aris-handoff/tools/formal_a4_calibration_plan_gate_v1.py`（未改） | `63432646652b1a460b9ef1d4550145ee849b9a168234396ce318262283ea4692` |

最终 attempt 5 在 Windows/WSL 上运行 filter v3、filter v4、adapter v2、A4 gate，
8 个测试/平台组合均退出 0；adapter 自身每个平台 6/6。attempt 4 的捕获器路径错误
原样保留，没有写成 PASS。

## 3. 当前锁定状态

真实 A、全量批次与 K 继续锁定。重审 PASS 不授权 actual K、K freeze、A4、服务器、
GPU 或训练；K 冻结前的真实缺 `ego_pose` 行计数仍须单独批准，非 0 时必须询问用户。
