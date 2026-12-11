唯一总判定：BLOCK

我仅静态阅读了消息中提供的源码、设计、测试源码、测试输出、变异记录和历史验收记录；**没有运行代码、连接服务器、读取文中路径指向但未附出的文件，也没有独立重算所列文件摘要。** 以下区分确定的实现问题与证据不足，不把未验证的风险说成已经发生的干扰。

## BLOCKING：部署对应组件前必须修复

### B1．gate 默认记录目录与 runner 实际目录不一致，执行后的关闸与登记会失效

**位置：**
- `update_execution_policy_gate_v6.py::DEFAULT_RECORD_ROOT`
- `make_open()`、`make_close()`
- `scaleout_light_runner_v1.py::PREP`

gate 默认把 attempt 目录放在工具目录；runner 则固定在：

```text
runs/.../POST_REVIEW_118_LOCAL_PREPARATION_20261031/
```

可直接从源码推导出以下默认路径：

1. `open` 未传 `--record-root`，审计记录保存工具目录。
2. runner 在 `PREP` 下实际执行并产生记录。
3. `close --execution-started yes` 在工具目录找不到记录，拒绝关闸。
4. 更严重的是，此时 `close --execution-started no` 反而能通过，将真实执行记成未执行，并回退 attempt 计数。

测试显式把 gate 和替身 runner 指向同一临时目录，因而没有覆盖生产默认值。

**建议补丁：** 统一两者的生产记录根目录，并让 close、record-result 使用同一个实际 attempt 目录。增加使用生产默认路径关系的离线测试，确认“实际已创建记录”绝不能被登记为未执行。

### B2．工具上传允许的总耗时超过所确认的 20 分钟窗口

**位置：** `scaleout_light_runner_v1.py::tool_upload()`、轻量动作请求第 1、2 节。

当前四文件上传的本机分步超时预算为：

```text
prepare 240 + 4 × SCP 300 + finalize 240 = 1680 秒（28 分钟）
```

这还没有计入 transport 的有界终止等待及步骤间开销。即使所有步骤都成功，也存在总耗时超过 20 分钟、但没有任何单步超时的路径。

gate 只要求用户确认下一次另一主线动作至少在 20 分钟后；runner 没有整个上传动作的截止检查。因此，**该确认不足以覆盖代码自己允许的执行时长**。这不是要求轻量动作套用提取的 48 分钟规则，而是当前轻量请求自身的窗口与实现不一致。

**建议补丁：** 为整个上传使用共同的单调时间预算，并将剩余预算传给各步骤；或者先核实 transport 的终止上界，再相应修订请求和最小窗口。增加“每步未超时、累计已越界”的测试，越界后不得启动下一次连接。

### B3．builder 生成的新批次缺少远端 attempt 父目录的就位步骤

**位置：**
- `formal_scaleout_batch_builder_v1.py::worker_request()`、`build()`
- `formal_scaleout_remote_worker_v10.py::run()`

builder 生成：

```text
WORK/runs/<新 batch_id>/<parent>
```

作为 attempt；但上传清单只包含：

```text
WORK/requests/<batch_id>/<parent>/
```

下的三个文件。worker 使用：

```python
attempt.mkdir(mode=0o700)
```

不会创建缺失的 `WORK/runs/<batch_id>`。

因此，在一个新 batch_id、仅按当前上传清单完成文件就位的情况下，worker 会在门禁和磁盘检查后因父目录不存在而失败。builder 的 worker 测试仅调用 `validate_request()`，没有进入这次 `mkdir()`；其他 worker fixture 又提前创建了父目录，掩盖了这个集成缺口。

**建议补丁：** 明确由哪一个现有步骤创建受限于本线的批次父目录：可以是以后单独审查的批次就位步骤，也可以是 worker 中明确受限的目录创建。补一个从空的新批次目录开始、真正进入 `worker.run()` 的合成测试。

此项阻塞的是**未来批次部署**，不意味着本次已经请求了批次执行。

### B4．gate 先打开授权，再写唯一的关闸审计材料；后者失败会留下开闸状态

**位置：** `update_execution_policy_gate_v6.py::write_entry()`。

当前顺序是：

1. `os.replace()` 更新真实 policy；
2. 回读 policy；
3. 才以 `xb` 写 audit。

audit 路径只检查“不存在”，没有预先检查父目录。例如指定一个不存在的 audit 父目录，`open` 会先成功打开授权，再报文件写入错误。此时没有完整 open audit，而 `close` 又必须读取它。

这不是恶意本机用户场景，而是普通输出路径错误或写入失败导致的**开闸后无法按既定流程关闸**。

**建议补丁：** 开门前验证输出位置，并保证可供 close 使用的开门凭据完整落盘后，才提交开门状态。保留失败材料即可，不需要新增事务框架或自动清理。测试至少覆盖 audit 父目录不存在及 audit 写入失败，要求 policy 仍关闭。

## NON-BLOCKING：可以后续完善

### N1．失败证据保存有所改善，但仍不完整

上轮 N1 的两个具体问题已经修复：worker 的门禁 `Refused` 会携带样本，超时错误也会包含 stop failure。

仍有明确缺口：

- 门禁采样发生 `OSError` 等其他已被 `main()` 捕获的异常时，已有样本不会附入失败输出。
- `clock_measure()` 把 SSH stdout/stderr 仅留在内存；非零退出、非空 stderr、格式错误或往返超限后，通常只留下概括错误，`steps=[]`、`result=None`，原始响应丢失。

建议保留已有样本及测量的原始响应、退出码和计时信息，不增加连接或重试。

### N2．“候选 control policy”只是文字标记，不是 extractor 的门禁

`control_policy()` 保留模板的 `formal_data_extraction.authorized`，更新请求、角色和到期时间，再添加 `candidate_status`。真实 boundary 不检查这个候选标记；新增测试正好证明这些候选文件能被真实提取入口接受。

**正常 driver 路径仍有独立的批次授权检查，所以不能据此说 builder 会自动执行或绕过 driver。** 但报告不应让人误以为候选标签会被执行入口拒绝。后续批次请求应明确：这些是具有可执行控制语义的拟批准材料，只能在相应批准后部署、使用。

### N3．测试闭环明显进步，但不能概括为全部完成

- 上轮 N2 已实质改善：新增测试确实进入真实 supervisor、包装链和 receipt v3，不再只有替身 receipt。
- 仍没有在这组真实 receipt 测试中覆盖错 parent、最终资源越限；非零退出案例是在进入 receipt 前被 worker 拒绝的。可补离线案例。
- 变异记录中 worker、supervisor、builder、gate、runner 基线为零退出；**driver 基线仍有失败**。作者对此披露准确，不能称整个变异检查具有干净基线。
- supervisor 测试的部分源码没有实际附在消息中，我只能看到对应测试输出，不能独立检查其断言。

## 历史服务器动作：记录之间一致，但不足以完成独立证据验收

我没有重新审查生成这些记录的旧 runner。

### 能由所给记录支持的部分

- stat 上传的路径、字节数和摘要字段在验收报告与 SUMMARY 中一致。
- 四城复查、对应回读的城市、报告字节数及摘要字段相互对应，没有看到串城或 attempt 配错。
- 所列四城 I/O 数值均低于各自上限；所列 read/rchar 上限之间也符合既有公式关系。
- 按验收报告列出的数值，四城实际对齐结果均过门槛，两个 50 m 对照均不过。
- **Las Vegas 北移 5 m 仍过门槛，不违反所述预先规则**，因为规则只要求两个 50 m 对照失败。保留检查力较弱的限制是正确的，不应事后改阈值。
- 匹兹堡最大距离 3.212 m 也不违反没有设置最大值限制的规则。

### 所给材料不能独立支持的部分

消息里没有提供这些旧动作的原始通信流、四份地图报告正文、原生 supervisor receipt，以及相应 policy 前后文件。因此不能仅凭验收者的叙述和 runner SUMMARY，独立确认：

- stat 上传确实完成了实际文件类型、mode、链接数及内容检查；
- 地图监督器确实具有完整最终计量、组清空、零错误和零触发；
- 回读表中的统计量、分片计数和字节和确实来自报告正文；
- 原始 stderr 为空、实际传输完整、policy 其他条目未改变。

这属于**证据不足，不是已经证明这些 PASS 错误**。尤其“脚本核对成功后打印固定期望值”本身不构成缺陷；只是这里没有足够的一手材料核对该检查链。

建议补入**已经保存在本机的**对应原始记录和报告正文，完成只读复核；不要为补审而重跑 stat、地图检查或新增远端探测。在此之前，不能把本次审查写成这些历史 PASS 已得到完整跨模型确认。

## 明确正确的部分及剩余审查边界

- 截止线公式、server basis 的换算方向、300 秒只扣一次，以及墙钟加固定单调截止点的组合是正确的。没有把轻量动作的 20 分钟误用于父任务启动。
- 60 秒首父及父间冷却、两次 PSI 启动采样、1,800 秒闸等待、1,080 秒父任务、3,000 秒 SSH 上限、内层 `timeout -k 5 900` 和 8 GiB 地址空间限制都有实现。
- 磁盘门禁确实在创建 attempt 前使用“当前父 cap + 8 GiB reserve”。
- worker 对 DB 和地图逐项比较身份，不只是比较总字节；真实 boundary 拒绝 B，并强制 A input-only。
- receipt v3 读取实际保存的 supervisor、stdout、stderr、GNU time、summary 和 manifests，不是只接受成功字符串；不重新打开数值数组是明确的 metadata-only 边界。
- supervisor v7 保持 leader 未收割至最后一次组信号之后，上轮 PID/进程组复用修复仍在。
- v9 已更新版本及截止线文字，也明确了首个 D0 导入可放到 finalizer 前。

但上轮 N4 中的隔离核对仍未完成：transport、内部 `formal_data_supervisor_v3.py` 和另一主线 launch 判定没有完整提供。**命令文本不含另一主线路径，不能单独证明 SSH 启动 shell、cwd、环境及整个子进程链都不会引用它。** 应通过现有源码、可脱敏的 transport 和部署说明做离线核对；我没有证据声称已经发生串扰，也不建议新增携带另一主线路径的远端检查。

以上是静态审查结论，**不构成任何连接、上传、测量、探针或提取执行授权**。