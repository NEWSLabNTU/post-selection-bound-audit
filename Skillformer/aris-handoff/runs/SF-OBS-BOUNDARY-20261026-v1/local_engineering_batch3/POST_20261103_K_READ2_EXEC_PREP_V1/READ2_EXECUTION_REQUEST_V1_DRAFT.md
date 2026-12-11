# 读取二执行请求草案 V1：未授权、不可直接执行

合同 SF-OBS-BOUNDARY-20261026-v1。当前仅第2级本地工具交付，等待Claude复审。v0b01收尾前K线不得init/open任何真实条目。本请求、模板、测试和旧工具PASS均不解除禁令或批准服务器动作。

## 真实计划生成前必须齐备

1. 全部D0含历史首个D0、全部V0的307份ENGINEERING_ACCEPTED回执，父范围与读取一full_v2的D0/V0完全相同。另计截至scope快照时全部已验收A的N份回执；不要求全部45个A完成。A验收快照须列全45个冻结A的状态、时间及来源，并在批准时确认包含全部当前已验收A，不能遗漏、把unknown当未验收，或把deferred/NOT_STARTED/部分V0填成已验收。
2. 回执及D1输入必须满足既有schema/manifest_v5/nearest_grid_v3鉴别。历史首个D0的“已验收”不能替代格式兼容证明；不兼容则停止交用户，不自动改格式、重提取或降低鉴别。
3. 用户批准具体预算和窗口：**reader上限待完整catalog与预算决定后填写**；合成测试600秒不是生产预算。本机/服务器expiry、时钟SHA、时钟全程24h覆盖、下一主线窗口、hold及VPN/awake均须重新填写。
4. 本执行链Claude交付复审PASS及其回复SHA；理想网格工具的030b4709…c4dd不是本执行链的交付复审。

preparer `prepare_read2_bundle_v1.py` 接收固定SHA的完整catalog（含A_acceptance_snapshot）、local_inputs和具体seconds，生成worker_spec/upload_plan/read_plan及NOT_AUTHORIZED标志。它校验回执status/SHA/父范围；真实模式强制全部307个D0/V0、完整45个A状态快照，计数范围必须恰好为快照中全部已验收A。没有真实catalog时不生成冒充生产的full plans。

拟采用新条目 `k_read2_fv1u` / `k_read2_fv1r` 和新唯一目录 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_read2_20261103_full_v1`；目前均未初始化或连接检查。目录若已存在必须失败，不覆盖、复用或清理；新版本另行决定。

## 上传动作（以后单独批准）

在真实policy全锁init；open前按D0B08_VPN_CHECK_METHOD_USER_VERBATIM_V2.md，对无参数rasdial单独require_escalated，输出含NEWSLAB442且exit0才继续，否则不open、停下等用户。approval按本目录未授权模板填写，running=false时五项全null；若true仍仅固定T8决定。还须明确all_D0_including_historical_first_and_all_V0_accepted_and_all_currently_accepted_A_enumerated_user_confirmed=true、K_mainline_mutex_released_user_confirmed=true。随后真实gate open。

仅固定Python3.9.13 `-I -B k_read2_runner_v1.py --policy <真实policy> --plan <最终upload_plan> --plan-sha256 <完整SHA>` 单条命令申请require_escalated，写方法记录，不设置宽泛prefix。只运行一次。返回后先close，再读取证据，最后record-result。

只上传3份源码（worker、D1 adapter v2、reason counts v3）、spec和307+N份原字节回执，共311+N个平面文件，N为已验收A数（0–45）。gzip只是传输编码；解压总JSON上限32MiB，每上传源文件4MiB，stdin payload仍2MiB。preparer事先给payload上界；超限停止，不能自动拆动作、裁回执或放宽上限。新root内独占创建，逐文件回读SHA、single-link/非symlink核对，mode400。上传不打开数组、排除文件或DB。

## 读取动作（upload登记PASS后，另批）

同一root/spec的upload必须已经record-result PASS。读取动作也独立全锁init/open/一次runner/先close/验收/record-result；open前再次独立VPN检查。只有本动作runner单条命令提权。

远端只读：

- 已上传回执；D0/V0回执指明的inputs_manifest.json、record_id.npy、anchor_timestamp_us.npy、排除JSON；A回执及其排除JSON。
- 读取一自己的 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_read1_20261102_full_v2/report.json`，SHA固定c567cc90…01a5，只读JSON，不重新打开任何DB。未来批准须明确包含此项。
- 所有store根限定自己的WORK，禁止B、data/h5、runtime、另一主线路径/环境、地图、feature/target/pose/agent数组。不读取A身份数组。

远端只在新read2 root写report.json和reader.stderr，不使用GPU，CUDA_VISIBLE_DEVICES为空。报告128MiB、SSH stdout180MiB、stderr1MiB，传回后核大小/SHA、落盘再核SHA。记录本机UTC/+08及服务器原始UTC起止，未知时明确未知。

回传后本地真实链：D1 rekey、D2 rekey→builder v2、两侧bridge v4/固定assembler v1→comparator v2，加三角色原因计数诊断。A仅在count报告出现，不进inventory/比较；A records标为input-only候选，ratio为exclusions/(records+exclusions)，零分母写null，不改变记录加权/父日志重采样，不替代未来cell层披露。

## 门槛、窗口及结果

load1≤24、MemAvailable≥8GiB、hard I/O PSI some/full≤10/5，放行≤2/1；30秒采样、连续2次通过、等待1800秒上限。clock年龄≤24h、expiry换算及完整RTT/30秒漂移/300秒安全余量沿用读取一v4。若reader预算b秒，则远端总上限1800+b+60，本机SSH再加30秒，approval/下一主线窗口至少再加300秒，且用户确认分钟数≥60；请求应覆盖整个上界，不据平均速度保证完成。

read exit0仅表示比较及计数报告完整，**终态COMPARISON_REQUIRES_USER**，无论difference_count是否0都交用户解释，不能自动freeze K或启动A4/训练。gate在close后的record-result重新跑本地转换、判定及比较，逐字节核对全部本地产物。非零、超时、超限、未知均FAILED_NO_RETRY，证据保留；hold释放条件须由未来动作批准明确，本草案不自动释放。

权限申请被拒或未启动也须按实际记录close/NOT_RUN_NO_RETRY，不能重开或偷偷改用其他shell/连接方式。任何失败不自动重试、重连或清理。读取二真实报告、K、A4、训练当前均不存在新的执行授权。
