# 四分片合成 v5 测试：第 1 次尝试结果

合同：`SF-OBS-BOUNDARY-20261026-v1`  
状态：`INDETERMINATE_OUTPUT_CAPTURE_LOST / RELOCKED / NO_RETRY / AWAITING_USER_DECISION`

## 已准备的测试

- 测试文件：`aris-handoff/tools/test_formal_four_shard_v5.py`
- SHA-256：`52a0a069b972a4693c4356bddc7e724cac36eddc0c94695b4dc5142a08c05320`
- 只新增测试文件；5 个受保护实现文件的 SHA 均与复审 079 前后一致。
- 夹具为一个 D0 父日志的 4 个合成 SQLite 分片。
- 真实覆盖部分：`formal_nuplan_source_v3.NuPlanInputs.timeline` 的跨分片合并，以及 v5 `run → store/manifests → InputSequence/load_targets`。
- 明确的合成适配部分：夹具没有完整 nuPlan 表，因此 numeric `read_inputs`、地图/processor 和 target 数值由确定性合成适配器提供；不声称验证 native nuPlan processor/map/target 组合。
- 预定用例：跨分片窗口；相同 timestamp/token/pose 合并；token 或 pose 冲突拒绝；分片顺序打乱后科学输出不变。

## 唯一一次执行尝试

命令记录：`FOUR_SHARD_SYNTHETIC_V5_COMMAND_20261030_212635.json`  
命令记录 SHA-256：`4688b1b7a00af86479bd51615180bb95c5da3d88a11d2b66bf01a0f674442f69`

获批的本机 WSL 命令只启动了一次。子命令已返回到编排脚本；编排脚本随后按“先上锁、后解释输出”的顺序调用 `apply_patch`。该补丁因 JSON 字段顺序与补丁 hunk 顺序不一致而匹配失败，脚本在调用 `text()` 前抛错，故保存在内存里的 unittest exit code 和 stdout/stderr 没有回传，且无法从本次调用恢复。

因此本次结果既不能认定 PASS，也不能认定为测试断言 FAIL，只能记为 **结果不可判定的编排失败**。没有重试。

原始失败记录：`FOUR_SHARD_SYNTHETIC_V5_ATTEMPT1_20261030_212706.log`  
SHA-256：`edd419fbea123a40aba15d909b4bdc3cedcb6681b8f7fd2f36b9bd75236bae45`

## 锁与边界

- `local_WSL_synthetic_test_authorized=false`
- `test_file_creation_authorized=false`
- 服务器连接/写入、上传、stat、地图、正式提取、真实数据、mini、安装和 GPU 均保持 `false`
- 未修改任何实现文件
- 未启动 Claude 复审，因为没有可判定的测试结果

依用户止损规则，本轮在此停止。是否授权新的第 2 次测试尝试，由用户另行决定。
