# 以后可单独批准的动作包清单 v1

合同：`SF-OBS-BOUNDARY-20261026-v1`。状态：`LOCAL_SYNTHETIC_PASS / NOT_UPLOADED / NOT_AUTHORIZED`。

本文件只是打包边界，不是服务器请求。所有动作都须使用新的、精确绑定输入与 SHA 的用户批准；不得从本文件推导服务器、真实数据、K、A4 或训练授权。

## 动作 1：缺 `ego_pose` 行计数

- 入口：`formal_missing_ego_pose_count_v1.py`，SHA `609837a852e70c27c120590c7b677963c7448c7737b94d66d0a74b678b096cbb`。
- 包装：`action_missing_ego_pose_count_v1.sh`，SHA `74c7341f576ddb127e8d2f2e0c1f22744de0b3e36e6787a0bf47d15d5c3da06d`。
- 输入：另批批准的 canonical spec；每个 parent/shard 的绝对路径、size、mtime、角色与资源上限。
- 读取：SQLite `mode=ro&immutable=1`、`query_only`；只读 `log/lidar_pc/ego_pose`。
- 输出：stdout canonical JSON；0 行 exit 0，非 0 行完整逐项输出并 exit 3，格式/资源/身份失败 exit 2。
- 未决定项：2026-11-01 决定没有明确真实计数应覆盖 D0/V0/A 的哪一组 parent；未来动作必须把用户批准的 scope 写入 spec，K boundary 按同一 scope 核对。

## 动作 2：逐 anchor lidar-vs-full 比较

- 入口：`formal_anchor_rule_compare_v1.py`，SHA `766e3f92028a27223ce2022811d46bff1ee3ef2b24fed997d9a6ca985991d861`。
- 包装：`action_anchor_rule_compare_v1.sh`，SHA `961cc7b1a5dd2e9292ffa816332055be7eef2426a7383bc9e639bc89c1e404ea`。
- 输入：D0/V0 的两个 canonical normalized inventory；工具本身不读 DB、数组或排除文件。
- 输出：逐 grid 缺项、anchor 时间、eligibility、reason 差异；不判断“差异明显”。合法差异报告 exit 0，工具失败 exit 2。
- 真实前置：未来另批的 metadata inventory 生成/来源核对；必须证明每个冻结 D0/V0 parent 的 inventory 行完整，不能只信声明的 parent scope。

## 动作 3：D0/V0 排除原因计数

- 入口：`formal_exclusion_reason_counts_v1.py`，SHA `a657b34b9a1187df52f1f305f05bf66a266d0e4db96fb2d4d16a80b02c7b890b`。
- 包装：`action_exclusion_reason_counts_v1.sh`，SHA `e8ba54d51702a78137dfa4c1e8725d73aa48db5df97b9273ca49f7e9e0ad32ec`。
- 输入：另批批准的 D0/V0 per-parent exclusion JSON 路径和 SHA。
- 输出：只含按 role/reason/parent 的计数；A spec 明确 exit 2。A 排除内容是否读取继续留给用户决定。

## 动作 4：K 真实过滤接线候选

- 新 boundary：`formal_k_boundary_v5.py`，SHA `3a377d8e15f55e4da3bb520c561d8ae07515f2debe58b91a64b9816b7e84e9a6`。
- 新 bridge：`formal_k_filter_bridge_v3.py`，SHA `6fa4efcf34f0e11584ce0aa28c99656e5055a9efbe66a0e903e7035961829ed4`。
- 新 run：`formal_k_run_v5.py`，SHA `92539221c89bc0a7bf7b6963c472650ba2d06212359589adc6c3dddb7670ba1c`。
- 固定旧依赖：`formal_k_math_v2.py` SHA `536aa7a73304353f747dbd3778ef7825581f4cfae51d493ff344c9dc2f94f7e5`；`formal_k_select_v3.py` SHA `3eabee7c043f1101e11dfcaa9348b098ef98bb85a125657d9a3bae00c0cdd2fc`；reviewed filter v4 SHA `995c3f95510294debf3b82e6eb916fef0c9357b5acbb58ec40fd41f573c62be3`。
- 合成包装：`action_k_filter_synthetic_v1.sh`，SHA `a439cbb4f8362675affe9ad6b86d7cc6f5f86aa009e68106f70cf427e27c6115`。它只验证真实 filter hook，不是生产 K action。
- 生产前置：真实 filter binding、缺行 CLEAR 报告、完整 D0/V0 anchor 比较、差异继续决定、精确 `input_only_K` policy/request、工具上传和 Claude 跨家族 PASS。

## 动作 5：主线 batch-source guard

- 入口：`formal_batch_source_guard_v1.py`，SHA `e52b2d282b0217d3b54e7193043d002b3edacadd711b4d99b89788cabb67a603`。
- 生产包装：`action_batch_source_guard_v1.sh`，SHA `b735277ab207bd0efba1e5cb1fc51a8394b4b917528342da784197490c63e2e3`。
- synthetic 包装：`action_batch_source_guard_synthetic_v1.sh`，SHA `43156d90761aaf9e62aad162a465c335fc2c35841264aa11da539b0b64e4f507`。
- 固定条件：`batch_sources` SHA 必须等于 `e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd`；D0 不含 `2021.05.14.00.01.18_veh-30`；expiry 至少为 cutoff+3000 秒；失败 exit 2。
- 当前没有读取 a0b02/d0b05 或 batch_sources 原件；生产正向须在另一主线获批动作中运行并把 spec 值绑定实际 batch/policy。

## 共同约束

- wrapper 使用 `timeout`、`ulimit -t`、`ulimit -v`；Python 内另有输入行数/字节/输出/时间上限。
- 不自动重试、不自动清理、不改变门槛。
- 所有输入路径均要求绝对路径；关键 JSON 要求 canonical 字节与显式 SHA。
- 本地合成使用临时文件；最终证据是 `LOCAL_SYNTHETIC_TEST_ATTEMPT4/summary.json`。
