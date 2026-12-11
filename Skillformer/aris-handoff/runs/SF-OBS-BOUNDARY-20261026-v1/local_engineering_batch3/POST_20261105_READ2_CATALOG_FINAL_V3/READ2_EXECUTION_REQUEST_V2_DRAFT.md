# 读取二最终执行请求 V2 草案（未批准）

合同：`SF-OBS-BOUNDARY-20261026-v1`。状态：`DRAFT / CROSS_FAMILY_REVIEW_PENDING / NOT_AUTHORIZED`。

本草案不授权服务器连接、上传、真实数组或排除文件读取、policy 写入、K 冻结、A4、GPU 或训练。

## 固定本地输入

- 完整 catalog：`REAL_COMPLETE_CATALOG_V3_ATTEMPT2/READ2_COMPLETE_CATALOG_V3.json`，SHA `4a3c9b2dc80f0509cb0e3ea9352681529502cd4644e6393d101b083e22029154`；D0/V0/A=`174/133/45`，共352父日志。
- upload plan：`READ2_FULL_BUNDLE_CANDIDATE_V3_ATTEMPT2/upload_plan.json`，SHA `aa317124077f87ca9d4ac9d1277ba557ee0783170e8b067ea50dd945c7729ecb`。
- read plan：`READ2_FULL_BUNDLE_CANDIDATE_V3_ATTEMPT2/read_plan.json`，SHA `1e5830debb4c22eeecaaf8de37d3851b2ffa362ea3d8df0923808ae99e3f5082`。
- worker spec：SHA `d81c97e311d600d194ac31627a0c621e7168c6e177d43ac92a0f6e9ec2007620`。
- 候选 budget：1,800 秒；payload 上界 1,623,434 B < 2 MiB。
- 工具链：原读取二 V1 固定工具；原 Claude 交付复审回复 SHA `26b64bebc1ce230d83879e36e25487e38834faaeb3c18b48fab7920cbd983419`。

## 动作顺序

未来若本精确包获得 cross-family PASS 和用户逐项批准：

1. 生成/绑定仍在24小时有效期内的时钟记录及具体服务器窗口。
2. 全锁初始化 `k_read2_fv2u`，检查 VPN 和资源门禁，执行一次 upload；返回后先 close，再验收并登记结果。
3. 只有 upload 登记 PASS 才能全锁初始化/打开 `k_read2_fv2r`；再次检查 VPN 和资源门禁，执行一次 read；返回后先 close，再运行完整本地比较并登记。
4. 任一失败、超限、超时、断线或状态未知：保留证据，停止，不重试、不清理、不重连。

两条 runner 的确切命令、approval JSON、时钟 SHA、policy before SHA 和 gate audit 路径必须在最终批准前生成；本草案没有填入伪造的运行时事实。

## 范围

upload 只上传352份回执、3个固定源码和spec；不读取数组。read 只按固定白名单读取 D0/V0 的身份数组及排除文件、A 的排除文件，以及读取一已存的固定 D2 JSON；不重开 DB，不读 B、地图、feature/target/pose/agent数组、`data/h5`、`runtime` 或另一主线路径，不使用 GPU。

无论 comparator 差异数是否为0，读取二终态均为 `COMPARISON_REQUIRES_USER`。用户解释并明确决定前，不得冻结 K。
