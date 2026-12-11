# 请 Claude 对 A input-only 合成覆盖修复做一次跨模型重审

请只读审查；不要改文件，不连接服务器，不读取真实/mini 数据或数值数组，不运行
真实 A。请给出唯一总判定 `PASS` 或 `BLOCK`，列出 blocking 与 non-blocking，记录
模型/提供方，并明确会话是否 fresh。若仍有 blocking，执行者将按用户决定停下询问，
不再自动开下一轮。

## 1. 上轮与本轮范围

上轮回复：
`POST_A_FIRST_REAL_BATCH_COVERAGE_V2_CLAUDE_REVIEW_20261101/CLAUDE_CROSS_MODEL_REVIEW_RESPONSE_20261101.md`，
SHA-256 `71cbf8d0a7dc79abdcff9e9d76951ac9f7617f2ab2bbe3de59274e53a0ffd348`。

请重点判断 B1、B2 是否关闭，并检查修复是否引入新的 blocking：

1. v3 是否实际调用安装的 nuPlan ego/object/traffic-light 查询函数、记录真实 SQL/参数/行，
   且 future-only token 没有用于未来坐标、朝向、物体或目标读取；
2. 数秒级、破坏单调性但整数且跨分片一致的 pose timestamp 扰动，是否位于明确边界内，
   是否足以支持当前限定的不变性结论；
3. 是否明确披露 v2 的 SQL 是替身、两个 fail-closed 完整性例外和缺 pose 用户决定；
4. 是否如实保留 extractor 与 worker/receipt 没有串成同一完整生产链的边界；
5. 是否没有修改生产实现或越权解锁真实 A。

## 2. 关键文件与 SHA-256

| 文件 | SHA-256 |
|---|---|
| `aris-handoff/tools/test_first_real_a_chain_coverage_v3.py` | `05bc345d185e7e8b755bf0e34837a868c860a5c9e50ce64ec9f039d78f628ee4` |
| `aris-handoff/tools/test_first_real_a_full_output_invariance_v2.py` | `0afc071f510d26f2d364561aeac751ea65fbc86ab0d4c53c9fdd1a5ed7794d09` |
| `aris-handoff/tools/run_a_coverage_v3_tests.py` | `3adb47c5fc86f12b55f3eea2673e40266846e254e7b76de9bca2b367a01b3f91` |
| `aris-handoff/tools/formal_data_extract_v5.py` | `32895ddfeed253cc9c068f03d71714968e9031f832a94f3bbabee506669a4a44` |
| `aris-handoff/tools/formal_nuplan_source_v3.py` | `8816703783f71b24a0090f2ad86beda2a143b936c48a5cb3d445c1e54464061c` |
| `aris-handoff/tools/formal_nuplan_sql_v3.py` | `bb13778aaa9db8cdfbe106e7bbcb7b65023fa5537895656c7abb084a745a4d03` |
| `aris-handoff/tools/formal_time_grid_v3.py` | `78de0e5268c3d56edaefaddbb163531ef350104d6c20fc8442b3c77afafa2538` |
| `A_FIRST_REAL_BATCH_COVERAGE_V3_ATTEMPT1/capture_metadata.json` | `4b104ba94bafd304c39a411be899b127ecb9f7cbd3ce8ff6e83b4838d94a0570` |
| `A_FIRST_REAL_BATCH_COVERAGE_V3_ATTEMPT1/test_first_real_a_chain_coverage_v3.stdout.bin` | `fa950d4e5b67bf3d1ff7f55f9e74fb8dadf6443bfd4b8b723687dd874c52e3fb` |
| `A_FIRST_REAL_BATCH_COVERAGE_V3_ATTEMPT1/test_first_real_a_chain_coverage_v3.stderr.bin` | `e8346faf000d458f73404cabbc0b7bc7f8bd7dc1f4f3b2341211b5166d5db30c` |
| `A_FIRST_REAL_BATCH_COVERAGE_V3_ATTEMPT1/test_first_real_a_full_output_invariance_v2.stdout.bin` | `404a5dca9d23674ebb208f822d3851ea9d3cba5e0ac57f32c3338ac77739db8e` |
| `A_FIRST_REAL_BATCH_COVERAGE_V3_ATTEMPT1/test_first_real_a_full_output_invariance_v2.stderr.bin` | `f68fe27c9fe134d2b4e75a07a50ef849a223fc715ecbcae50bad39644997659c` |
| `A_FIRST_REAL_BATCH_COVERAGE_V3_TEST_REPORT_20261101.md` | `7bc3bf71772bfcce0a1ef2ff2f34afb382347742c051ca087c947b21e6c25fc9` |

测试解释器和退出码见 capture metadata；主测试 6/6、补充测试 1/1，均退出 0。

## 3. 当前锁定状态

本地 PASS 不是工具可用判定。真实 A、服务器、全量批次、K、GPU 和训练均未授权。
缺 `ego_pose` 行的处理已经由用户决定允许并披露，不重新开放；K 冻结前的真实缺行
计数仍是需要另行批准的服务器动作。
