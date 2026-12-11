# 全量读取一 full_v2 / v4 执行与验收：PASS

合同 SF-OBS-BOUNDARY-20261026-v1。2026-11-03，范围仅用户批准的 upload/read 各一次。

用户明确确认 d0b09 已收尾并解除 K 线互斥；原文保存在 USER_APPROVAL_VERBATIM_V1.md。Claude Opus5.5 / Anthropic / cross-family / 非fresh，交付复审PASS；回复SHA `d0a4f60ece7e885c9fb671062bbb056f6402bf7de26bb0e20c57b4ba43877648` 已核对。common v3 未绑定的non-blocking仅登记，未改代码。

两动作分别按全锁init→独立无参数rasdial提权检查→open→唯一runner提权→先close→本地验收→record-result执行；两次VPN检查输出均含NEWSLAB442、exit0。不重试、不重连、不清理，不设置宽泛提权prefix。read在15:20之前启动。

## 起止时间

| 动作/时钟 | 开始 | 结束 |
|---|---|---|
| upload 本机+08 | 2026-11-03T13:32:58.410186+08:00 | 2026-11-03T13:33:29.742122+08:00 |
| upload 服务器原始UTC | 2026-11-03T05:28:56.837335+00:00 | 2026-11-03T05:29:26.872177+00:00 |
| read 本机+08 | 2026-11-03T13:34:45.217069+08:00 | 2026-11-03T13:52:31.579921+08:00 |
| read 服务器原始UTC | 2026-11-03T05:30:43.898155+00:00 | 2026-11-03T05:48:24.768837+00:00 |

服务器时间为远端控制程序的原始时钟，未用本机时间替代；已存时钟offset=-242秒。

## 上传与读取验收

- upload=PASS，10/10文件逐个回读SHA匹配；payload 1,249,175 B < 2MiB，stderr0B。
- read reader exit=0，最终状态=PASS。
- 352父日志（{'A': 45, 'D0': 174, 'V0': 133}），3295唯一分片；D2/D4访问=2873/3295，合计6168。
- D2时间线14,173,470行，网格167,476；certificate=MATCH，307父、不匹配0父。
- checker v2逐父核数量、一一映射、唯一偏移严格<150ms及实际anchor偏差严格<150ms；原报告/certificate/网格均未改。逐父偏移在D2_PARENT_ACCEPTANCE_V1.json，完整逐行映射在KR1/k_read1_fv2rd/ATTEMPT1/D2_CERTIFICATE_ACCEPTANCE.json。
- 307父日志均数量一致且完整一一对应；父日志偏移范围1–50,019µs，最大实际anchor绝对偏差99,957µs，均严格小于150,000µs。
- D4覆盖352父，缺pose父=0，缺行总数=0；逐父计数/非零时的lidar时间戳在D4_PARENT_COUNTS_V1.json。
- 回传报告21,885,325 B < 134,217,728 B（128MiB），SSH stdout 29,182,135 B < 180MiB，stderr0B；远端SHA/大小、落盘SHA及gate再次复核通过。
- 报告SHA `c567cc90bff134d6341b33a0eff53719c9286a5e8c02cc44cc028d41279d01a5`；D2验收SHA `a13a942fca7c7108e9208e8a373dba5fbf4c97d567b02f96924669067466d3a6`。

## 耗时（工程均摊口径）

reader实际墙钟 1030.717709824 秒，上限4500秒；试跑按分片访问最大外推约1505秒、用户指定约3倍余量4500秒，仅为预算依据，不是完成保证。

- 每唯一分片均摊 0.312812659 秒。
- 每次分片访问均摊 0.167107281 秒。
- 每D2帧均摊 72.721621 微秒。

上述均摊分子包含D2+D4、导入和输出，远端没有记录独立逐分片/逐帧耗时，不能解释为每片或每帧的独立测量。

## 门禁、policy与hold

全部资源门槛保持原样：load1≤24、MemAvailable≥8GiB、hard PSI some/full≤10/5、放行≤2/1；30秒采样、连续两次通过、最多1800秒。原始样本保存在两动作stdout.bin，未删失败样本。

read放行两样本：load1=8.34/5.53，MemAvailable=51,174,856/51,228,644KiB，I/O PSI some=0.99/0.59、full=0.93/0.56，均按原门槛通过。

两动作attempts各1，结果已登记、授权开关全false，execution_forbidden=true；最终policy SHA `2117168c5d0b9ba5f52fcccbe5b0a5c122d96a0354a42c74cc51d275dd0d33f9`。与init前相比非目标条目逐项一致，8个gate审计原样保留。

按用户预设条件，在record-result及全锁核对后，hold `k-read1-full-hold-20261103` 于 2026-11-03T13:53:28.626095+08:00 释放，见HOLD_RELEASE_RECORD_V1.json。

服务器只在 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_read1_20261102_full_v2` 写入指定文件；DB只读范围为spec指定extracted下3295片。D2只D0/V0，A仅D4缺行存在性；未读B/地图/mini/数组/真实排除文件，不用GPU，未触及另一主线路径。未运行读取二、K、A4或训练，未改合同/预注册/K规则/统计方法。

本地记账曾遇到两次Python stdin源码编码解析失败，以及最终报告脚本直接启动时一次源码解析失败，均发生在脚本执行前；最终按显式UTF-8读入源码后完成记账，不涉及gate重复操作或服务器重试。
