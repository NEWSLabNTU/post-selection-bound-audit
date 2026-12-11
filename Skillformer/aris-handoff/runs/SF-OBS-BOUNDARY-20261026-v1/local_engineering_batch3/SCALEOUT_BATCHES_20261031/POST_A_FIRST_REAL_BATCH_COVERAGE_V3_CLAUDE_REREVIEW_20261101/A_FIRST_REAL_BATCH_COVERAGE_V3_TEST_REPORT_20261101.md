# A input-only 合成覆盖修复报告 v3

状态：`LOCAL_SYNTHETIC_PASS / PENDING_CLAUDE_REREVIEW / REAL_A_LOCKED`  
合同：`SF-OBS-BOUNDARY-20261026-v1`  
日期：2026-11-01

## 1. 范围与版本

本轮是复审 151（Claude 回复 SHA-256
`71cbf8d0a7dc79abdcff9e9d76951ac9f7617f2ab2bbe3de59274e53a0ffd348`）
后的唯一一轮本地修复。旧的 v1/v2 测试和失败证据均保留；没有修改
`formal_data_extract_v5.py`、`formal_nuplan_source_v3.py`、
`formal_nuplan_sql_v3.py`、worker、driver、回执或任何已上服务器工具。

新增测试文件：

- `aris-handoff/tools/test_first_real_a_chain_coverage_v3.py`；
- `aris-handoff/tools/test_first_real_a_full_output_invariance_v2.py`；
- 证据捕获器 `aris-handoff/tools/run_a_coverage_v3_tests.py`。

全部测试仅用临时合成 SQLite、合成帧和合成输出目录；没有连接服务器，
没有读取真实数据、mini 或真实数组，没有修改 policy，也没有运行过滤器或 K。

## 2. B1：真实 nuPlan 查询探针

v2 的 SQL 探针把三个 nuPlan 查询函数换成了测试作者写的替身。该历史事实在
v3 的审计输出中明确标为
`v2_query_implementation=test_authored_substitutes_disclosed_as_historical_only`，
不再把 v2 SQL 称为真实查询。

v3 参考 `test_formal_nuplan_compat_v3.py` 的合成 DB 结构，实际调用已安装
nuPlan 包的 ego state、tracked objects 和 traffic-light 查询函数，并经
`formal_nuplan_sql_v3` 的只读执行器运行。连接包装器记录每条实际 SQL、参数和
返回行。测试中的 future-only token 共有 59 个；结果为：

- 这些 token 没有进入 ego state、tracked-object 或 traffic-light 数值查询；
- 没有 SQL 提到合成 target 表；
- 未来坐标标记没有出现在读取行；
- traffic-light 的惰性生成器被显式物化，避免“函数被调用但 SQL 未执行”的假阳性。

这证明的是当前合成路径上真实查询函数的 token 范围；它不是对真实 DB 的读取，
也不证明未来生产环境之外的代码路径。

## 3. B2：数秒级、破坏单调性的 pose 时间扰动

测试固定一个被比较 anchor，把该 anchor 之后、下一 anchor 的历史窗口之前，且
不属于任何已接受 anchor 或历史窗口的 59 个未来帧 pose timestamp 交替移动
`+4,000,000 us` 和 `-4,000,000 us`。变更后的值仍为整数，两个合成分片保持完全
一致，但时间序列已非单调。未来 lidar timestamp 没有改动，因为用户决定明确
允许它作为 timeline/anchor 的结构性输入。

两层比较均通过：

1. 真实 `formal_data_extract_v5._parent_worker` A 路径的成功状态、接受和排除身份、
   排除原因、计数及每个父日志产物字节不变；
2. 补充 role-level 测试比较 28 个输出文件，包括 summary、manifest、exclusions
   和全部合成 `.npy`，逐字节相同。该层使用合成 `v4_worker`，报告中继续明确它
   不是生产 remote-worker 链。

下一 anchor 的历史窗口是正常输入，已从扰动集合排除；测试不把这个边界外推成
“所有未来 pose 时间永远无影响”。

## 4. 用户决定的完整披露

- `A_future_read=false` 只表示没有读取未来坐标、朝向、物体数据和目标；不表示
  没有读取未来 lidar/pose timestamp 元数据。
- `timeline()` 的跨分片重复帧时间戳冲突可以中止整个父日志；合成测试观察到该
  fail-closed 路径。
- 非整数时间戳也可以中止整个父日志；合成测试观察到该 fail-closed 路径。
- 缺 `ego_pose` 行时，内连接会让对应 lidar 帧从 timeline 消失。用户已决定允许
  并披露、不改实现：未来窗口在 A input-only 提取阶段不做未来有效性检查；K
  冻结后仍按完整规则筛；历史/anchor 缺行可能改选相邻帧或排除。
- K 冻结前必须另获批准，统计真实缺行数；非 0 时逐项列出并询问用户。本轮没有
  执行该服务器动作。

## 5. 链路覆盖边界

测试分别覆盖：

- 真实 extractor v5 的 A 路径与真实 nuPlan 查询函数；
- 真实 worker/supervisor/receipt 路径，但该链中的 extractor body 是合成替身。

两者没有被串成一条完整的生产 driver→worker→extractor→receipt 链，报告不声称
完整链已覆盖。真实 A 仍须等待本次 Claude 重审无 blocking，并继续逐项获得用户
批准。

## 6. 运行证据与历史失败

最终证据目录：`A_FIRST_REAL_BATCH_COVERAGE_V3_ATTEMPT1`。

- Windows 捕获解释器：Python 3.9.13；
- WSL 测试解释器：
  `/home/thsxw/skillformer_envs/sf_server_cu128/bin/python`，Python 3.9.25；
- v3 主测试：6/6 PASS，退出码 0；
- role-level 输出测试：1/1 PASS，退出码 0；
- `capture_metadata.json` 状态为 PASS。

修复过程中另有三类本地测试基础设施失败，均未被覆盖或改写：绝对文件名交给
`python -m unittest` 时工具目录不在 import path；交通灯惰性生成器最初未被消费；
数值字符串断言最初与合法 lidar timestamp 碰撞。这些分别通过恢复脚本直接入口、
显式物化生成器、使用字段限定的坐标标记修正；都不是生产实现问题。

## 7. 当前结论

本地合成证据关闭了复审 151 的 B1/B2 候选缺口，但只有 Claude 的单轮重审判
PASS 且无未关闭 blocking 后，才能回到真实 A 批次准备。当前不授权真实 A、服务器、
全量批次、过滤器、K、GPU 或训练。
