# CL436 WOMD · 正式读取签前核验

Tier 3 - 正式读取会占用种子机会。统筹核验本包，负责人签发一次。
Action: none

## 未签署的一页放行单

| 项目 | 签署范围 |
|---|---|
| 主机、入口 | 241，dev35。候选外入口 `formal_evo_entry.py` SHA-256 `604a5dbc74adc67453be7521f88836491fd727a03ac2bc8bfa5718badb8aabee` [C06]。[C01] |
| 控制器 | `formal_serial_controller.py` SHA-256 `8775e2267bc12f00f8ba36c68493f88793cf46a85f2b1f425758982371079006` [C07]。[C01] |
| 正式配置 | `FORMAL_CONFIG.json` SHA-256 `1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1` [C08]。[C01] |
| 正式 release | 签前正文 SHA-256 `6ecee8caf7da4666a0b1017a72955c4e9ea3366c4cccd3a23aab0349dfc93f37` [C09]。签署对象为下列包；签后按包内生成器填入真实裁定与时间戳，记录生成的 RELEASE、issuance 和启动计划摘要。[C01][C02] |
| 精确签署对象 | `FORMAL_RELEASE_SIGNING_PACKET.json` SHA-256 `4dd8a3fbb629f3ef68dec1e2713d75ea765052ece82c333e47390e978dfe919b`。[C01] |
| 运行根 | `/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root`；首次准入时须为新根。保留既定普查目录至正式读取结束。[C01][C05] |
| 预算 | 磁盘 8,500,000,000 字节，内存 25,769,803,776 字节；每个子进程的 EVO 门槛 20,000,000,000 字节，原 Writer 生效。[C01][C05] |
| 顺序与停步 | 20261006 → 20261007 → 20261008 → joint，串行。首颗已读后，后续拒绝、异常或外部终止即整轮停步；保留占用与产物，不换根、不续种、不重启 joint。[C01][C05] |
| 预计耗时 | 约 9 小时。全规模演练首颗启动至 joint 退出为 9 小时 4 分 8 秒。正式源 I/O 与同机负载会改变用时。[C03][N01] |

## 正式 WALK 定稿

1. 负责人签署包摘要及运行根。时间戳会话推送真实裁定，返回提交号、裁定摘要、包摘要及真实推送时间。签发器校验这些绑定，生成正式凭据、release、issuance 和启动计划。按输出索引部署精确字节，在原包约定的路径复核摘要。签前材料本身不触发运行。[C01][C02][N01]
2. 首颗启动前按来源方案执行 S4，对 S1 点名的对象重做 S2，与已绑定基线核对。仅取元数据；保留本次回执。有差异即停在首次访问前。核准当时容量、设备归属、控制器身份、新根与准入状态。使用新签发启动计划的外部摘要准入。[C01][C05][N01]
3. 按表中顺序启动，每个子进程保留独立 PID、历史、容量覆盖与退出记录。正式种子进程在第一次受保护查找或打开前持久化登记，在获准的单次扫描内复核场景字节摘要。joint 正常结束后再做 S4，与签前同一基线核对并随终态归档。末次核对有差异则保留产物并暂停结果判读。[C01][C05][N01]

## 正式 EVIDENCE 定稿

S1、S2 绑定 5,867 个场景的路径、场景和 SDC 身份、Track ID 计数及文件状态。S3 经合成验证后按该名单逐文件求摘要，完成数 5,867，退出码 0，前后 stat 均与 S2 相同。摘要登记表 SHA-256 为 `09154626d404f0a6fd7498ff701bcc9b3ffb0e197c163416102ba4d8b064ac34` [C10]。[C01][C04]

审查方从签前正文和已绑定普查映射独立调用 dev35 原 check_source_metadata，5,867 条通过。签发器 check-ready 核对 18 个固定文件及 5,867 条定位。已通过的短演练与离线分段验收继续有效；现场签发后的真实进程状态按 WALK 取证。[C01][C02][N01]

日志回执显示同一次 S3 写了意图与结果两个编号条目，第二条回指第一条。负责人要求一条行政记录；实际为两条，保留原状供披露。按本次负责人裁定，该次摘要计算不占正式读取次数。[C01][C04][N01]

## 负责人签署后可转 CL298 的文本

负责人确认下列精确绑定时，将时间占位替换为真实签署时刻（含时区），保留下列单一结构块。签署文本随真实时间戳回执交 CL298，按本单 WALK、S4 与停步规则执行一次。统筹复核前本节为未签模板。[C01][C02][N01]

```cl436-approval
{"review_reference":"[C01]","decision":"approved","scope":"CL436 one formal WOMD read sequence","signing_packet_sha256":"4dd8a3fbb629f3ef68dec1e2713d75ea765052ece82c333e47390e978dfe919b","run_root":"/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root","approved_at":"<负责人实际签署时刻，ISO 8601，含时区>"}
```

```claims
C01 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/FORMAL_RELEASE_SIGNING_PACKET.json | 4dd8a3fbb629f3ef68dec1e2713d75ea765052ece82c333e47390e978dfe919b
C02 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/ISSUE_CL436_FORMAL_RELEASE.py | 2ad544615bcd13c573faf1529a2acc5d41c47eaafddd17eba24fc8ff75ea2599
C03 | sha | cl436_womd_reader_implementation/s12/records/REPORT_CL893_A_ON_241_FINAL_R2.md | 563e94a6d47d5ec8dcf21a466ab16a3dfbc95fb804af429840af1360889feed6
C04 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/S3_RESULT_FOR_LOG.json | 7e447a63528d3b53f1ea77569f6f3c73b6fb9df0169285f28c700073379a1354
C05 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_deployment/WALK_CL436_FORMAL_DEPLOYMENT_241_R2.md | ed1357c57ba9108f67245b38d81005204738abc2c4ce3bb1d00a25519b5eb501
C06 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_preaccess/formal_evo_entry.py | 604a5dbc74adc67453be7521f88836491fd727a03ac2bc8bfa5718badb8aabee
C07 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_short/formal_serial_controller.py | 8775e2267bc12f00f8ba36c68493f88793cf46a85f2b1f425758982371079006
C08 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/FORMAL_CONFIG.json | 1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1
C09 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/FORMAL_RELEASE_PRESIGN_BODY.json | 6ecee8caf7da4666a0b1017a72955c4e9ea3366c4cccd3a23aab0349dfc93f37
C10 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/SOURCE_S3_SHA256_REGISTRY_241.json | 09154626d404f0a6fd7498ff701bcc9b3ffb0e197c163416102ba4d8b064ac34
N01 | nocode | 负责人既定条件、当前审查实测、基于全规模演练的耗时估计与未签文本。
```
