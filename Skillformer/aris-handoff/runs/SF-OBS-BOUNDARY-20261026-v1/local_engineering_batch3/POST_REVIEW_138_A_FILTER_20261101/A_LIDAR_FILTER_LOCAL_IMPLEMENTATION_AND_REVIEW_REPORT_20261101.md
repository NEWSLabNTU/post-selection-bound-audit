# A input-only lidar 过滤：本地实现、测试与复审报告

日期：2026-11-01  
合同：SF-OBS-BOUNDARY-20261026-v1  
状态：本地 v2 合成验证与同模型 provisional 复审 PASS；Claude 跨模型
代码复审尚未进行。本文不授权服务器动作、A 批次、K 冻结或 Y_A。

## 1. 用户口径

1. 已采纳的方案一收窄版不重新开放。A 提取只作候选库存，
   A_future_read=false。
2. 现有回执只有数量，没有逐条 anchor，当前最多记为
   **“数量初步相符”**。K 冻结前仍须做正式逐条 lidar-vs-full
   比较；若需服务器 anchor 或排除记录，必须另行逐项批准。
3. 过滤代码由 Codex 编写；fresh Codex 代码复审只算同模型
   provisional，跨模型代码复审留给 Claude。
4. 决定文本由 Claude 提出，因此 fresh Codex 审查该文本按项目口径
   记为跨模型决定文本审查。
5. 先完成过滤只是执行顺序，不是用户科学决定中的新增硬门槛。若实现
   仍卡住，应回报用户，不自动阻断 A 批次。
6. calib02 占用已恢复给另一主线批准行；确切恢复时刻没有记录。

## 2. 决定文本复审 139

- 结论：PASS，0 blocking、4 non-blocking。
- 审查者：fresh Codex；建议者/作者：Claude；按项目口径记为
  cross-model decision-text review。
- 精确 served model 未由宿主单独返回。
- 重要限制：K 阶段是 lidar 代理占用，不能表述为最终 A 也满足
  90% cell / n_min；数量相同不证明 anchor 集合相同；“差异明显”
  不得自行发明容忍阈值。
- request SHA-256:
  797debeb20892d3a098ad63cc0ad9beaa4feffd62a8b0953a2821ac6bc83d71c
- response SHA-256:
  4d32d4369f49fc2878da04d7baeb74c9782441af3bec6cb557fae4db2786aeab
- meta SHA-256:
  6316904e27e0d8662d695793a0dd10af6653ecdcb5deea19352d2c146baf4dd8

## 3. v1 与复审 140

v1 保留，不覆盖：

- formal_a_lidar_filter_v1.py:
  0a425f66a5017125d798acc139d4357c5e84dbea92bffb417be3088873a93e6e
- test_formal_a_lidar_filter_v1.py:
  321d9c38479ffef2fede7322ba0a9c17c4fe49e625d88896150d30f267dfe9cb

fresh Codex 复审 140 判 BLOCK（同模型 provisional），三项阻断：

1. 保存的 origin_us 没有从 segment bounds 按 probe 规则重算；
2. 同一 parent/grid 可被两个不同实际 anchor 重复计入；
3. 没有要求并重算 probe 的 metadata_check。

request/response/meta SHA-256：

- a79bd8d650779093b70d34a30e7ed7de6c2378ca843953fc128e822e4db1d0a7
- a3a6c55fae8f0b5021d759bbecac35decece7e78bd5de53169cb27037a6fd437
- c9971d13035fc6b2961630a22a4cab18d8d7d3bcb0efbb612f315dd6579b41a8

该 BLOCK 只评价 v1 代码，不自动判定 A 批次被禁止。

## 4. v2 修复

- formal_a_lidar_filter_v2.py:
  3883a95872d4e5305e77e701c663afecdbed520b8a21b856d2f29e68f75d0344
- test_formal_a_lidar_filter_v2.py:
  f2dcc72c9cf0b5b5d5a68301b23856c1f744e48f80287c95019884e63ffe253d
- A_LIDAR_FILTER_MATCHING_RULE_V2.md:
  52bb288d0273fb907cdedc89f4e6fccc296cf56ea3f76ebcb3ab5c08805cd2ac
- run_local_synthetic_tests_v3.ps1:
  0b2f888da83bbcf3ccc0117129d7aa24eb75dcce82c8e0b2e40fe5504806056a

v2 不改科学口径，只补 fail-closed：

- 从首个长度至少 2 秒的 segment 重算 origin=start+2s，并拒绝保存值
  不一致；
- 全局拒绝重复 record identity 与重复 (parent_log, grid_index)，stream
  跨 chunk 也保持状态；
- 从保存的 city、shard log metadata 重算 metadata_check，要求字段、
  重算值与 metadata_verified=true 全部一致；
- one-shot rows 先物化一次；
- 输出改为 O_CREAT|O_EXCL 排他创建；
- 报告继续固定声明正式 lidar-vs-full comparison 未执行。

正式 K 入口尚未接入本过滤器；本轮不能称端到端完成。

## 5. 合成测试证据

ATTEMPT1 与 ATTEMPT2 原样保留。ATTEMPT3 只用合成 JSON，不读真实/
mini 数据或数组，不连接服务器，不用 GPU：

- Windows Python 3.9.13：13/13 PASS，exit 0；
- WSL sf_server_cu128 Python 3.9.25：13/13 PASS，exit 0；
- 两端 canonical 合成报告一致：
  candidate=2、included=1、excluded=1，
  report SHA-256
  6c856b85c27d926cd08ffb22df64993c59cf89022bdc2bd52eb82f15b6879374。

证据 SHA-256：

- summary.json:
  2687791862b27875a5b9b67c0069111acab6db400a286a2968eae9b9a3194508
- Windows stdout/stderr:
  7ee652b2385169cf8c35ea8f23d78ac81b6d6549d429ed926458f2ceb29dc9c7 /
  4847791d756b439fbc929f2fab0a34ad338d3aef37fa9e49473c89e6784903bf
- WSL stdout/stderr:
  7ee652b2385169cf8c35ea8f23d78ac81b6d6549d429ed926458f2ceb29dc9c7 /
  c76869270d3bd509447cfc8d20ce1bebd0b3cfd63dcf9f955a3afd395a19d178

覆盖包括 review 140 的 100 ms 错原点反例、同网格 ±40 ms 双身份（单
列表与跨 chunk）、metadata 缺失/失败/不一致、正负 150 ms 严格边界、
断档/尾点、one-shot stream、candidate/timeline SHA 错误、现有输出和
悬空 symlink。

限制：Windows 无权创建 symlink 时测试函数会直接返回而不是显式 skip，
因此 Windows 的总 PASS 不能证明该分支实际执行；WSL 日志明确出现该
symlink 的预期拒绝。写入失败/短写分支未被故障注入覆盖。

## 6. v2 同模型复审 141

- 结论：PASS，0 blocking、5 non-blocking。
- 三项 review 140 阻断均关闭，未发现新增 P1/P2。
- 审查者：fresh Codex；代码作者：Codex；只能记
  same-model provisional。
- 精确 served model 未由宿主单独返回。
- request SHA-256:
  b568d9d0118b677b378cfcedd8ab79cb33cd90a1323f05c5a44ad8dfc8e65886
- response SHA-256:
  a62195af8d60e2640dea43f0f4487f60fed483a185d8f7064a76d70da788d946
- meta SHA-256:
  f0696c8f1918c567810b46aa90c4dfea9b307e3c70c2f925873059f8c0830ad7

下一项代码审查仍是 Claude cross-model；本 PASS 不替代它。

## 7. 当前边界

- execution_policy.json 未修改，SHA-256:
  b3651a45be010b48ad6548f4eafd960a2af0e28b9193f963eddbb886e8d2a76c
- 未连接服务器、未读取真实或 mini 数据、未打开数值数组、未运行
  loader/K、未安装、未用 GPU。
- 未做正式 per-anchor 差异比较。
- 未授权 A 批次、K 冻结、Y_A 或任何服务器动作。
