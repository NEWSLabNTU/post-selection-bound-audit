# 硬门槛等待版工具链：本地实现与测试报告 v1

状态：`LOCAL_IMPLEMENTATION_COMPLETE_PENDING_CLAUDE_CROSS_MODEL_REVIEW`。本报告不是执行授权；真实 runtime bundle 尚未生成，真实 policy 未修改，服务器未连接。

## 1. 用户决定与释放记录

- `first8-d0-t7-coexist-hold` 的实际恢复时刻按收到用户消息后第一时间读取的本机 Asia/Shanghai 时钟登记为 `2026-11-01T20:48:14.9474551+08:00`。
- 对应记录：`SCALEOUT_BATCHES_20261031/full_d0_batch01_runtime_v2/RELEASE_RECORD.md`。
- 首批 v2 状态固定为 `control-upload=FAILED`、`batch-extract=NOT_STARTED`；bundle 固定为 `DO_NOT_USE_AGAIN`，不复用、不重试。
- 真实 `execution_policy.json` 在本轮前后均为 `ef54af565cb3321940778bdeb8beeb4208722fe5791e6813b28f3f121830a1a2`。

## 2. 新版本与行为差异

| 文件 | SHA-256 | 相对旧版的唯一实质变化 |
|---|---|---|
| `formal_scaleout_remote_worker_v13.py` | `0d3bed79c2d58ac18e9ccecdee8c457c1ed31122330538a210f07c8b23013ab0` | v12 的硬门槛超限样本不再立即拒绝；保留样本并继续等待。最终仍须原有连续 2 个 hard+conservative PASS，等待受原有 1,800 s 单调时钟上限和 start cutoff 双重限制。 |
| `formal_scaleout_driver_v13.py` | `630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9` | 重算并核对所有样本的 flags；允许放行前的真实超限样本，仅要求最后 2 个真正放行样本 hard/conservative 均 PASS。 |
| `formal_control_upload_gate_v2.py` | `16cb9a0b03a0cc9249dff9fefbf9fd59f34882560bf3a14cb9816d6495416211` | 生成 30 s 重采样、最多 1,800 s 的上传前等待；远端脚本上限 1,920 s，本机 SSH 上限 1,980 s。 |
| `formal_scaleout_batch_builder_v4.py` | `9df515e5c0f756a4dc1e6afba6326cc9eb8ff54322e56ccd97400c1cac6f7282` | 固定接入 driver v13 / worker v13；其余 builder v2 逻辑不改。 |
| `prepare_scaleout_batch_v3.py` | `b8ec0a653eaa336af03caab66b8e2d34792a6dde27cf998163ead5fcbf1ef5b3` | 固定接入 builder v4/driver v13，并把上传脚本的单次 preflight 替换为有界等待。 |
| `scaleout_batch_runner_v3.py` | `b8d0f995d1d8bddf6b35889271a5e5cc1d53471887aa8bdfacbbcf581aa8f68c` | 固定接入 driver v13；control-upload 的远端/本机上限固定为 1,920/1,980 s。 |

旧 v12/v2 文件均保留，未修改已上传的 `scaleout_rchar_v4_v1` 工具。

## 3. 门槛没有变化

worker 和 control-upload 都继续使用：

- `load1 <= 24.0`；
- `MemAvailable >= 8,388,608 KiB`（8 GiB）；
- I/O PSI `some avg60 <= 10.0`；
- I/O PSI `full avg60 <= 5.0`。

worker 的实际提取放行条件也不变：I/O PSI `some <= 2.0`、`full <= 1.0`，连续 2 个样本；间隔 30 s。物理读、rchar、输出、内存、父日志超时、冷却、截止线和其他门禁均未改。

超时边界：worker 在 1,800 s 到达前必须取得最后一个合格放行样本；start cutoff 更早到达时更早停止。持续超限时，服务器 worker 不创建 attempt 目录、不启动提取器，也不打开 DB、地图内容或数组。它在等待前仍会读取并验证固定 request/stat/map 的**元数据控制文件**；“不读数据”在此严格指不读真实 DB/地图内容/数值数组。Windows driver 会按既有失败路径保留本机失败证据和账本事件，这不是服务器数据写入。

control-upload 的 `read_pressure` 调用位于服务器第一次 `mkdir` 之前；1,800 s 内没有合格样本就退出，目标目录和 `.partial` 均不会由该脚本创建。脚本仍在合格后检查目标不存在，不覆盖旧目录。

## 4. 新工具上传包

- batch：`rcharv4tools03`；
- 新服务器目录：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v2`；
- 旧目录 `scaleout_rchar_v4_v1` 不覆盖、不删除；
- plan/script/manifest SHA：
  - `1055ea709292da136a8aa3db36ac7b8d1928866b276f4ce3bc65c91a46fab1fd`
  - `875854d3e54d4ed1d6c0f46f143747e4d418269d57d86e80698e60e2445ad101`
  - `919cbba1cbf1d979e0c806dd2284b470651a37aeaa4e214441ac260597ba3923`
- `batch_sources_v3.json` SHA：`e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd`。

上传闭包共 8 个文件：公式 v4、worker v13/v12/v11、supervisor v10/v9、receipt v4/v3。新 worker 必须与 v12/v11 同目录，所以两级依赖均列入。上传动作本身先按四项硬门槛等待，最多 1,800 s；通过后才首次写服务器。因为最坏等待加远端余量可达 1,920 s，未来批准的占用窗口应覆盖该上界；本报告不提供批准。

## 5. 测试结果

### Windows CPython 3.9

- 证据 summary SHA：`467dd7920d0f138c096bda521cd3126b962e7fe5550a1063907e9793112b6afb`；
- 7/7 case 符合预期；其中真实 policy 副本、gate v9、runner v3、driver v13 `run_batch` 到两个 SSH `Popen` 边界 2/2 PASS；只替换 `Popen`，没有连接服务器；
- batch-extract 测试保留真实首父日志 60 s 冷却，整组约 60.45 s；
- driver/runner/preparer 在 `python -I -B` 无参数时均按设计 exit 2，而不是 import/SHA 失败。

### 本机 WSL `sf_server_cu128`

- 解释器：`/home/thsxw/skillformer_envs/sf_server_cu128/bin/python`；
- 证据 summary SHA：`32b999ce4c71e53208a51be11cb95520b0401fe1c83f44da6c25d7721422fca8`；
- 5/5 case 符合预期；worker v13 两条真实运行路径均 PASS：
  - `load1=24.01 → 24.0 → 24.0`：保留失败样本，60 s 后放行并运行合成提取；
  - 始终 `load1=24.01`：60 个失败样本、1,800 s 合成单调时间后拒绝；未创建 attempt、未调用提取进程；
- control-upload shell：超限后恢复会放行；持续超限时 60 个样本后退出且 first-write marker 不存在；`bash -n` PASS；
- worker v13 在 `-I -B` 无参数时按设计 exit 2，没有缺依赖或 SHA 错误。

所有测试仅用合成压力、合成控制/输出和已存本机元数据证据；未读真实 DB、地图内容、mini、数组，未用 GPU，未连接服务器。

## 6. 差异与局限

- 源码 unified diff：`FULL_SOURCE_DIFF_V1.patch`，SHA `523ed5e90146dc91ab1b3a81fb2b177ef91f4f829564e0c27779f94bfa6908b2`。
- 固定 SHA 清单：`SHA256SUMS_V1.txt`，SHA `990f11195f562d86cc660e0fd81074c3dd5954faa3ad0d61c4480be82852dd3d`。
- 开发期失败/夹具修正另见 `DEVELOPMENT_TEST_HISTORY_V1.md`，不冒充实现缺陷或最终 PASS。
- 本轮没有在服务器实测“高负载等待后恢复”，只有真实代码的合成压力测试；上传新工具和任何真实批次都必须在 Claude 复审 PASS、真实 policy 全锁初始化、用户逐项批准后进行。
- 真实 bundle 按用户决定尚未生成；应在新工具上传 PASS 后，用届时的新时钟/账本另行生成和复审。

