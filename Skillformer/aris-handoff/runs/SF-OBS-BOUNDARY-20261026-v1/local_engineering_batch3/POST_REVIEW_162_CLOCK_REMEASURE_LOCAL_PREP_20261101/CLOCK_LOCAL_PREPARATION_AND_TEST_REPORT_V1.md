# 时钟重测 v2 本地准备与测试报告

状态：`LOCAL_ONLY / TEST_PASS / PENDING_CLAUDE_CHECK / REAL_POLICY_NOT_INITIALIZED`。

## 1. 产物和固定 SHA

| 产物 | SHA-256 |
|---|---|
| `aris-handoff/tools/scaleout_clock_runner_v1.py` | `1e1b22b9bda4c8e81b703717423e15a93b46676eb96935c120fb3642461cb1ca` |
| `aris-handoff/tools/update_scaleout_clock_gate_v1.py` | `a4aee7bf8f152988da46a635164678c14ce3438b20e84ae09d2d2a177d7bc902` |
| `SERVER_CLOCK_REMEASURE_REQUEST_V2.md` | `3b81aabfaef16dc514ef129d87d1fd96771976b0d52fe0f17177f5adc29bad95` |
| `CLOCK_POLICY_INIT_V1.json` | `c194cb7653761d57e89914fbd76b78626ab1ce4dccb4fce56391089908fadfbe` |
| `test_scaleout_clock_policy_to_ssh_boundary_v1.py`（当前） | `c5753272b9136966510fa683b947a4c49d723480108e39be262831bbe2ac971f` |

新 runner/gate 固定新条目 `scaleout_clock_remeasure_v1_20261101`，只含
`clock-measure` 一个动作和 3 个可打开开关。runner 固定 clock tool、transport、driver
公式来源和请求文件，记录目录固定为 `CLOCK_MEASURE_ATTEMPT1`。旧
`scaleout_light_runner_v4.py` 没有改动，复核 SHA 仍为
`fdc29f937093df71fa4b8ce319b527c39f7213ad1c9877f80701a9c178e5eeaf`。

runner 在接受测量前直接执行并记录实际公式：

```text
offset - ceil(round_trip) - 30 >= -300
```

gate 的 approval 不能传入动作名或开关集合；它只接受固定 attempt 1，并要求用户担保且
尚未释放的占用、另一主线当前无动作、至少 20 分钟窗口、VPN/唤醒确认及固定 SHA/PASS
复审绑定。init/open/close/record-result 均使用按键写回和非目标条目相等检查。

## 2. 两次本地测试

解释器固定为：
`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B`
（CPython 3.9.13）。

### Attempt 1：封套环境失败，保留

首次测试把 policy 副本放到 Windows sandbox 的系统临时目录。gate 写完 pending 文件后，
`os.replace` 被宿主以 `WinError 5` 拒绝；6 项均在 init 阶段报错，SSH boundary 没有到达，
没有服务器连接。失败时测试源 SHA 为
`f1e16d5407f696a8c2aabdc2e73c6da95b92e698563e2194356b1bc09e36f2bc`。

证据目录 `CLOCK_POLICY_TO_SSH_BOUNDARY_TEST_V1/`：stdout/stderr/exit-code SHA 分别为
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`、
`bd0e3e4067eb1e37be825c34c0409a46287e55cd991216316441e438dc79829e`、
`4355a46b19d348dc2f57c046f8ef63d4538ebb936000f3c9ee954a27460dd865`；exit code 1。

只把临时副本根改到项目可写目录后重跑；生产 runner、gate、请求和真实 policy 均未改。

### Attempt 2：PASS

证据目录 `CLOCK_POLICY_TO_SSH_BOUNDARY_TEST_V2/`：

- 6/6 测试通过，exit code 0；
- stdout/stderr/exit-code SHA 分别为
  `e8d9527288b88ca2f3988e32af8f1814892df4bcac88132156f82781ce425754`、
  `02dc63e3842647f096e21436ad05c622d1028f6ee74750ca6183af0f3a747638`、
  `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa`。

覆盖内容：

1. 真实 gate 对真实 policy 的字节副本执行 init/open，真实 runner 到达唯一一次
   `C:\Windows\System32\OpenSSH\ssh.exe` 的 `Popen` 边界；`shell=False`，远端命令精确为
   `/usr/bin/date -u +%s.%N`。只把 `Popen` 换为本地 sentinel；
2. 仍只替换 `Popen`，用合成当前时间输出走完 clock tool，实际公式 PASS；
3. 合成服务器时钟慢约 400 秒，实际公式失败关闭、没有生成 clock record、没有重试；
4. approval 的 request SHA 错误时 open 拒绝；
5. 另一主线窗口只有 19 分钟时 open 拒绝；
6. policy 副本多出第 4 个 true 授权开关时 runner 在 `Popen` 前拒绝。

每项 tearDown 都复核真实 `execution_policy.json` 和旧 light runner 的 SHA 未变。测试没有
连接服务器；路径常量仅指向 policy 副本和临时记录根，业务 gate/runner 没有替身。

## 3. 隔离启动与真实 policy

runner 和 gate 均以 Windows Python `-I -B` 直接启动到预期 usage 拒绝，exit code 2，
没有 `ModuleNotFoundError`。当前真实 policy SHA 在准备前后均为
`c2b581871c3d50834d1c22e02e4c1f9a059eb79ff99573d1c0908b9873218f4a`；没有新增
`scaleout_clock_remeasure_v1_20261101`，没有打开任何开关。

## 4. 复审和后续边界

本包尚未经过 Claude 核对，不能初始化真实条目，更不能执行时钟动作。Claude PASS 后仍
需用户明确决定才可 init；init 只创建全锁条目。未来每次服务器动作仍须用户单独批准。

