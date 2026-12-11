# 读取一全量 full_v2 执行请求（待Claude复审、待用户分别批准）

合同SF-OBS-BOUNDARY-20261026-v1。本文件是可审请求，不授权服务器动作。

## 预算依据：reader明确4500秒

已通过试跑：6父日志、13唯一分片；D2访问5片，D4访问13片，共18次；D2有效帧65340，reader实际wall=4.391332293860614秒。原始报告SHA `2543bd6bba311bfbf97d7bd55afa689af8c9fdc313be93f080846bb3f0d10826`，试跑精确指标在READ_AUTHORIZED_20261102_ATTEMPT1/READ_SANITY_METRICS_V1.json。

| 外推分母 | 试跑均摊速率 | 全量分母 | 未加余量的外推 |
|---|---|---:|---:|
| 唯一分片 | 约0.338秒/片 | 3295 | 约1114秒 |
| 分片访问 | 约0.244秒/次 | 6168 | 约1505秒 |
| D2帧 | 约67.2微秒/帧 | 14173470 | 约952秒 |

取最大量级约1505秒，按用户决定采用约3倍保守余量，**reader上限固定4500秒**。精确访问外推为1504.763199秒，其精确3倍是4514.289598秒；4500是用户明确指定的近似取值，不冒充精确3倍上取整，不自行改成4515。

试跑只选分片最少的父日志；均摊速率包含D2+D4和导入成本，不是逐片独立计时。全量存在冷暖缓存差异、父日志复杂度和T8争用，3倍量级余量**不是完成保证**。资源门禁等待和SSH传输另计；本次没有运行全量验证耗时。

## 新版本、身份和范围

旧BUNDLES_V3/full_draft_*原字节保留，k_read1_fup/k_read1_fur不复用。

- spec：`FULL_V2/full_v2_spec.json`，SHA `4ac7aea344a386de37d7df8e1b1a51c960b79b4944f94e7daa271e54d58dffe2`，352父日志/3295分片，reader_seconds=4500。
- upload plan：`FULL_V2/full_v2_upload_plan.json`，SHA `ab1a2f8cd3bbff0af9e176f872a574e6b8a0b2c11741cb57863f62b95465bfac`，entry=`k_read1_fv2up`。
- read plan：`FULL_V2/full_v2_read_plan.json`，SHA `ff585145868415c6987d5cc30811ee26fe6b0b347592e618313d20494363fad8`，entry=`k_read1_fv2rd`。
- 新唯一远端目录：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_read1_20261102_full_v2`。此目录从未由本轮连接或创建；若将来upload发现已存在则失败、不覆盖/复用/清理。
- 新gate：`k_read1_gate_v2.py`，SHA `a08c3337cfe2ae04b71e5570a6013ba47c60d43972172ffc727056dedacd4061`。
- 新runner：`k_read1_runner_v2.py`，SHA `f973923f681590bab4d2faa812fd6e966a9be704b1403ba0a7bc66a6aa94d532`。

角色固定D0=174父/1427片，V0=133父/1446片，A=45父/422片。D2只对307个D0/V0父，D4覆盖全部352父，不含B。路径、size、mtime来自固定SHA本地stat证据，DB仅限extracted根；不表示本轮已重新lstat服务器。

reader v2和8生产模块原字节不变。远端仍只上传这9个源码文件加spec.json共10文件，逐个SHA回读；新checker及certificate只在本地，不上传。D0/V0 D2会读取ego_pose.timestamp；A只做pose行存在性，不读取A pose timestamp。只在自己的新root写文件，不接触另一主线路径、环境、data/h5或runtime，CUDA_VISIBLE_DEVICES置空，不使用GPU。

## 新增逐父certificate验收（不得跳过）

certificate：`FULL_V2/full_v2_certificate.json`，SHA `ab4916bd9c8c79dd5bccf4dd4715e6978b9aeea550ce0c12b8087854466176cd`，307父日志、167476个网格。它由已有固定SHA certificate v1工具从4个既有固定timeline文件生成，动作及timeline pins保存到full_v2_certificate_action.json；不是从将来的真实D2报告反推。

新本地只读校验器 `verify_read1_d2_certificate_v1.py` 逐父比较真实报告D2网格数与certificate.extractor_grid_count，记录实际数、期待数和结果，并核对唯一网格身份和scope。报告和certificate不被改写。

runner v2在回传SHA/大小验证后强制执行这条验收，写D2_CERTIFICATE_ACCEPTANCE.json；gate v2在close之后的record-result再次计算和核对。命令可独立复核：

```text
python.exe -I -B verify_read1_d2_certificate_v1.py --report <真实回传report绝对路径> --report-sha256 <实际SHA> --spec <full_v2_spec绝对路径> --spec-sha256 4ac7aea344a386de37d7df8e1b1a51c960b79b4944f94e7daa271e54d58dffe2 --certificate <full_v2_certificate绝对路径> --certificate-sha256 ab4916bd9c8c79dd5bccf4dd4715e6978b9aeea550ce0c12b8087854466176cd
```

- reader exit0且逐父网格MATCH：才可登记PASS。
- reader exit0但任一父日志网格不符：runner exit4，登记D2_GRID_MISMATCH_REQUIRES_USER；保留原报告，停止交用户，不改网格、不改比较、不重试。
- reader exit3：仍登记MISSING_POSE_REQUIRES_USER，交完整逐父缺行和lidar时间戳，不能PASS或按失败重试；若同时网格不符，D2验收记录仍写明全部不符，交用户共同决定，不继续处理。
- 身份/格式/传输/超限/超时失败：FAILED_NO_RETRY，保留证据并交用户。

上述需用户决定或失败状态均不得自动推进读取二、K/A4/训练。hold如何释放以未来明确的动作批准为准，本请求不自行设定异常释放。

## 沿用的动作和门禁

upload/read分别全锁init→open→runner一次→**先close**→读证据→record-result。read需要同root/spec的upload已PASS。每动作单独用户批准，未启动close后也不得重开；无重试、清理、自动重连。

沿用evidence v1五字段并固定T8决定JSON SHA `7d2a41b15444397e08a16d88d9bda30cb6cb1ac23eae54bf29536de260e51f67`。未来批准绑定本request/plan/Claude复审SHA、当前hold/VPN/awake/真实时钟记录及local/server expiry。不得沿用已过期试跑批准；不自行新增时钟动作。

负载阈值原样：load1≤24、available≥8GiB；hard PSI some/full avg60≤10/5；start≤2/1。30秒采样、连续两次通过、等待上限1800秒，失败样本保留；不放宽阈值。

upload远端总上限1920秒、本地SSH1950秒；read远端总上限6360秒（1800+4500+60）、本地SSH6390秒。read批准的剩余有效期及T8之外下一动作窗口至少覆盖6660秒（111分钟；建议确认120分钟），同时按真实clock扣完整RTT、30秒漂移、300秒安全余量。最终执行时须重新确认具体日期、截止与占用窗口。

报告128MiB、SSH stdout180MiB、stderr1MiB、payload2MiB上限保持；回传后核大小/SHA、落盘再核SHA。每动作记录本地UTC与服务器原始UTC起止，缺失则明示不可得。

只为固定解释器Python3.9.13 -I -B的runner v2单条命令分别申请require_escalated并留方法记录；gate/preparer不提权。命令结构与试跑请求相同，将gate/runner换为v2，并分别绑定上述新plan/条目。真实policy SHA在未来用户批准时重新核对，不能凭此请求init/open。

## 测试记录

新测试条目使用保留前缀k_read1_test_，common v2自动把其动作记录路由到 `local_engineering_batch3/test-evidence/KR1/`，fixture在test-evidence/fixtures。生产fv2up/fv2rd记录仍在KR1。没有使用运行时mock修改路径或绕过验证；SSH真实入口测试仍只替换Popen。KR1里旧合成目录保持原样，不删除、不搬迁。
