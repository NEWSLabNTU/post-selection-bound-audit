# rcharv4tools02 与支持动作本地准备报告 v1

记录时刻：`2026-11-01T18:13:56.5553040+08:00`  
合同：`SF-OBS-BOUNDARY-20261026-v1`  
状态：`LOCAL_ONLY / NO_SERVER_CONNECTION / ALL_REAL_POLICY_SWITCHES_LOCKED`

## 1. 占用释放与 GPU

用户恢复另一主线服务器批准行的消息在本机收到时记录为
`2026-11-01T18:07:16.9588869+08:00`；该时刻已写入旧批次
`rcharv4tools/RELEASE_RECORD.md`，SHA
`aaad6f070d93808544adc4e81f03884c7f293acf3c8a45e013fc651a308aa98d`。

`readonly_gpu_status_v2` 未执行、未打开，仍为：三个授权开关 false、
`execution_forbidden=true`、`attempts_started=0`、`result_status=NOT_STARTED`。本轮没有
消耗 GPU attempt。

## 2. rcharv4tools02 固定文件与差异

| 文件 | SHA-256 |
|---|---|
| `rcharv4tools02/control_upload.sh` | `599228b0b437d9aeed4717190d62b8b029563761f184d89e1b23c70b8fbcdc2b` |
| `rcharv4tools02/plan.json` | `3b93109321c888d51db74a8fe67fd981e19348112f019d364d657129b951176b` |
| `rcharv4tools02/control_upload_manifest.json` | `0bc6de1ce8adbdd83fcad427982dc5a35dcebc250b2773ea07774f6d0e1c7f68` |
| 重新上传请求 v1 | `07874aaac0dc8ed7bbbe536077a91885df8d5aa3152d491861d9c66c9d9a9795` |

相对失败的 `rcharv4tools`：

1. `control_upload.sh` 两文件逐字节比较为 0 处差异，SHA 相同；
2. plan 只把 `batch_id` 从 `rcharv4tools` 改为 `rcharv4tools02`；
3. manifest 只改 batch id、plan 的绝对路径和 plan SHA；
4. 七个服务器文件的路径、SHA、字节数和远端目录完全相同；
5. 固定 load/内存/PSI 门槛、传输、验收、失败停机规则均未修改；
6. 旧 policy 条目、失败证据和旧控制文件全部保留。

PowerShell 对两个 JSON 归一化后，替换上述允许字段再比较，结果为
`DIFF_SCOPE_OK`。

本轮另尝试从受限宿主启动 WSL `bash -n`，宿主在发行版启动层返回
`Wsl/E_ACCESSDENIED`，因此不把它记成一次新的语法检查 PASS；没有请求提权重跑。新脚本
与此前已通过语法检查、已复审的旧脚本逐字节相同，这里只采用字节等同性结论。

## 3. 真实 policy 初始化

- before：`7ab2d3f596ddba61a5ef07ebb3785f8ac668332f840fb9360a129889b5897dda`
- after：`aafba6e76ea877eef9c25594105e69b241720d40c25f47af5bbcd9d47da31a4b`
- init JSON：`025802aadf5c8c2111114111b24c75f7a770f31c3f20155a7fc463dc1793de3a`
- init audit：`9c8fd276e94d7eca2bfb5c61c747b436e63c5dd14c4af07ac85687e53dc3df00`

真实 gate v8 的 init audit 证明：59 个非目标条目相等、没有服务器连接、目标 true
授权开关为空。新条目 `scaleout_batch_rcharv4tools02` 的两个动作 attempts 均为 0，
`active_action=null`、`execution_forbidden=true`，所有授权开关 false。初始化不是执行授权。

## 4. 到 SSH 启动前的本地验证

测试文件 SHA：
`8e8ea88b3e680d04dc4bc5cc6ffe11cb1d6e3bb3bf5fb7a3764c3e976cbce7e8`。

测试复制真实 policy，使用真实 gate v8 open/close、真实 runner v2、真实 plan/manifest/
script；只把 `scaleout_light_runner_v4.subprocess.Popen` 换成抛出 sentinel 的函数。结果：

- 1 项测试通过，exit 0；
- 确实到达一次 `ssh.exe` Popen；
- `shell=False`、stdin 为 PIPE；
- copy policy 重新全锁；
- 真实 policy SHA 在测试前后保持 `aafba6e7…1a4b`；
- 没有服务器连接。

stdout/stderr/exit-code 证据 SHA 分别为
`9a302619f468a04947502f01b573f8c23b412eccccc769f2e7459770febe5943`、
`6c47b2aa94bbf645fd1636c64a22d5b1631ccedeb0162a9d8769ee74b4341036`、
`9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa`。

## 5. 首个 D0 metadata-only receipt 准备

| 文件 | SHA-256 |
|---|---|
| 请求 v1 | `1a6117054aff05e705274856a31dcbd95c7bffd8f8793aa7bf57f8b596a11d75` |
| canonical receipt spec v2 | `ccbff3ab61a71380e57e0f15290455bd91bc670c2c3e875336850e5ecd5608de` |
| canonical acceptance decision | `37ac7871bd96a0bffc27b8a9585328b0f2455fa914302c3d3a8126a70c9914e7` |
| receipt v2 工具 | `7bf5f506e6e3a9d3666ca827ea80d89a791b11f45ce01861cb725b9ca2c51357` |

请求已固定服务器路径、旧历史限额、证据 SHA、四项预检、600 秒远端上限、720 秒本机
上限、metadata-only 范围和确切远端 argv。它仍是**不可直接批准**的草案：现有项目里
没有一个已复审并由 policy 固定的本机 runner/gate 能投送这三个文件、只开 metadata
身份读取并回传 receipt。本轮没有为了凑命令而新增未复审执行代码，也没有用手工
ssh/scp 或临时 `python -c` 绕过。Claude 核对后须先版本化补齐固定 wrapper。

## 6. 时钟重测准备

请求 v1 SHA：
`80ae23ded85035ba7bf23883ae2eb6f0f5f97b2a0d97cf46d01aff2c60b4e43c`。

请求已固定现有 reviewed runner v4 的命令、`date -u +%s.%N`、30 秒 SSH 上限、10 秒
RTT 门槛、输出格式和 20 分钟占用条件。它同样**不能直接批准**：旧
`scaleout_light_actions_v2_20261031/clock-measure` 已 PASS，gate v7 按设计禁止重开；
必须先建立新的全锁 action instance，不能篡改旧 PASS 状态。本轮未初始化该实例。

## 7. 结论与 Claude 核对范围

`rcharv4tools02` 已达到“本地绑定完成、真实 policy 全锁初始化、真实 gate/runner 到 SSH
边界通过”的状态，可交 Claude 只核对上述有限差异；仍须用户新批准才可连接服务器。

两份支持动作请求已经把对象、固定命令/argv、门槛和占用条件写清，但因现有 gate/runner
实例缺口，当前还不是可直接执行的批准文本。这个缺口是本轮准备结果的一部分，不以猜测
或绕过方式掩盖。
