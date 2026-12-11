# 读取一试跑 upload 唯一动作：PASS

日期2026-11-02，合同SF-OBS-BOUNDARY-20261026-v1。范围仅k_read1_sup upload；read未授权且未初始化。

## 审批、执行和闭锁

- Claude执行链回复SHA `6e6946033dbad6b1a124c8d4f4001f462d283b5928b5da009d2980604c154c20` 已核对并登记tracker。审查者Claude Opus5.5 / Anthropic / Claude，cross-family，非fresh；三项non-blocking仅登记。
- request/plan/gate/runner/clock SHA逐项匹配用户指定值。实际用户批准保存在USER_APPROVAL_V1.json，SHA `f6f974807b3f7794bc0d48ec2b408092c701ee08e2b4f7ee336cc2a8caf132af`；固定T8 evidence v1五项，hold/VPN/awake/60分钟窗口、local expiry23:58、server expiry23:53:58均按用户原文填写。
- 真实policy全锁init→open→唯一runner→先close→离线核验证据→record-result PASS。仅runner一条固定命令使用require_escalated，未设置宽泛prefix_rule；gate命令均在默认权限执行。
- 最终状态PASS，attempts_started=1，active_action=null，全部授权开关false、execution_forbidden=true。read条目k_read1_sur不存在。

| policy阶段 | SHA-256 |
|---|---|
| 初始 | d80e087eb43a505f4c73f81633299f492151fb8876994dfc1ab28ca45df34265 |
| init全锁 | 284fe9c7df52ae5b5cd85c35499d36ccc78ca69bf659824dad8b4d3e5c45f837 |
| open | f82962623c10e05dc4e7255b523ee016a35cb2e6a7985263bb2d5b82107861a4 |
| close | 754c0148a0f25eace41b01a874fcc1f52457411fe0c91848b8938ce2979357cd |
| record-result PASS | cce3a984afa4ef8c99d8f6f8917c1c6108c817952389ac8e6b997f608f59c1db |

四份gate audit均保存；record-result审计确认74个非目标条目保持不变。原已审代码、spec、plan、合同、预注册、AMENDMENT和K规则均未改。

## 本地与服务器起止（供转另一主线）

| 时钟来源 | 开始 | 结束 |
|---|---|---|
| 本地runner动作包络，北京时间 | 2026-11-02 23:06:58.929587+08:00 | 2026-11-02 23:07:30.504089+08:00 |
| 同一本地记录，UTC | 2026-11-02 15:06:58.929587Z | 2026-11-02 15:07:30.504089Z |
| 服务器原始时钟，UTC | 2026-11-02 15:02:58.194103Z | 2026-11-02 15:03:28.311179Z |
| 同一服务器时钟，按+08显示 | 2026-11-02 23:02:58.194103+08:00 | 2026-11-02 23:03:28.311179+08:00 |

本地包络31.574502秒，含SSH传输、远端门禁及上传；服务器控制程序30.117076秒。服务器时钟本身较慢，保留其原始回执，不用本地时钟伪造。启动在用户23:21截止之前。

## 写入与验收证据

唯一一次SSH只运行upload控制程序，自己的新目录为：
`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_read1_20261102_sanity_v1`。

payload 112833字节，SHA `061eb886489f37d9a71474d90ba4ea6fff5dd1313c11aca5a56b0fe60e9a7d59`，shell=false，单次Popen，无重试/清理/重连。

远端结果UPLOAD_VERIFIED；reader_exit=null、report_size=0。正好10个文件：reader v2、8个固定生产模块、spec。每文件上传后在服务器重读并核对SHA、plain file/single-link约束，10/10与固定plan相符。stdout 1623字节，SHA `55f453955d0b5f920e5d43c7c6aec1ea8c564bebd582dc33b3c23c7f51302c8d`；stderr 0字节。没有报告数据回传，因为reader根本未运行。

门禁样本两次、间隔约30秒，hard与conservative均通过：

| 样本 | load1 | MemAvailable KiB | IO PSI some/full avg60 |
|---|---:|---:|---|
| 1 | 10.01 | 48156864 | 0 / 0 |
| 2 | 12.66 | 49370580 | 0 / 0 |

runner返回exit0后先执行close，再读取SUMMARY/stdout/stderr并用真实runner.validate_result做独立离线复核；核验10文件、stdout SHA、stderr为空、payload上限、policy全锁和read条目不存在均通过，之后真实gate再次校验原始结果并record-result PASS。没有为验收再次连接服务器。

真实原始证据目录：`local_engineering_batch3/KR1/k_read1_sup/ATTEMPT1/`。
SUMMARY SHA `51ccc70c52d174bab51f98a50117c8ee73f1d3250db92eac60614964eb27435f`；runner METHOD SHA `89a18db12e7119e1605da1d65ef0108e742599e2e46e9756e1b87b0a5700bed2`。

## Hold与后续边界

满足用户预定的PASS+证据核对条件，`k-read1-sanity-upload-hold-20261102` 已于北京时间2026-11-02 23:08:13.521220自动释放，记录为HOLD_RELEASE_RECORD_V1.json。没有修改或联系另一主线的任何路径/环境。

没有打开任何DB、地图、mini、数组、真实排除文件或B；未使用GPU，未运行reader、K、A4、过滤器真实数据或训练。read仍须明天用户另行批准，不能凭upload PASS自动打开；全量继续草案状态。
