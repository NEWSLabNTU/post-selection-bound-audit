# full_v2 B1唯一修复轮报告

合同SF-OBS-BOUNDARY-20261026-v1。状态：LOCAL_FIX_DELIVERY / CLAUDE_REREVIEW_PENDING。

Claude原回复SHA `70eef9172dd4ac1495cc554f6a005ced4e0659b6bd957111e4fd88f34d941856` 已核对。原结论BLOCK、1 blocking；身份Claude Opus5.5（claude-opus-5-5）、Anthropic、cross-family、非fresh。本轮只修B1及必要执行链绑定，没有修改其它工具。

## 原因和修复

旧验收器逐微秒要求D2提取器网格等于certificate理想网格，忽略了生产anchors取第一满足历史窗口实际帧而certificate用段起点+2秒的固定亚帧偏移。用户批准的修复仅沿用已有A匹配规则，不改K/过滤/统计方法。

新增verify_read1_d2_certificate_v2.py，以固定SHA filter v4（995c3f95…62be3，内部继续固定v3算法）调用已批准的_nearest_grid：

1. 每父数量等于extractor_grid_count。
2. 每条D2网格映射到最近理想网格，平局取早；完整一一对应，不能多、少、重复或跳过理想网格。
3. 父日志内偏移集合只有一个常数，绝对值严格小于150000µs。
4. 非null anchor相对该条映射后的理想网格也严格小于150000µs。

逐父记录offset_us/observed_offsets_us和检查结果，并追加逐行mapping_records（提取器网格、理想网格、偏移、原anchor、anchor差及mapping_error）。数据不合格返回exit4/D2_GRID_MISMATCH_REQUIRES_USER；格式/身份/资源错误仍非零。输入报告、原网格和certificate不改。

common/gate/runner v3只替换验收器模块与chain SHA绑定。runner回传后调用v2，gate record-result再次调用v2；exit3仍优先表示MISSING_POSE_REQUIRES_USER，同时保留独立D2验收记录。原reader、8生产模块、remote controller、门槛、动作/重试/回传限制均未改。

新plans在FULL_V2_B1_ROUND1，request另存READ1_FULL_V2_EXECUTION_REQUEST_V2_B1_ROUND1.md。仍使用原full_v2 spec、4500秒、未创建的远端root和未初始化的fv2条目；本轮没有为B1增添服务器读取或写入。

## 真实试跑报告CLI证据

正例使用KR1/k_read1_sur/ATTEMPT1/report.json原件，SHA `2543bd6bba311bfbf97d7bd55afa689af8c9fdc313be93f080846bb3f0d10826`。spec为固定BUNDLES_V3/sanity_spec.json；试跑certificate由真实certificate v1工具从原4个固定timeline、仅筛试跑D0/V0父日志生成，action与输出均保存。

真实新验收器CLI exit0/MATCH：

| 父日志 | 数量 | 唯一偏移µs |
|---|---:|---:|
| 2021.08.25.18.10.09_veh-28 | 34 | +182 |
| 2021.09.30.19.11.40_veh-44 | 336 | +49926 |
| 2021.06.14.13.29.49_veh-16 | 45 | +49743 |
| 2021.07.06.18.22.12_veh-35 | 242 | +49944 |

最大绝对anchor相对理想网格差51543µs，全部严格通过150ms。原报告SHA前后保持一致。

三个用户指定反例都在原报告的独立副本上构造、运行真实CLI，均exit4：某条网格+5秒；某条网格+1µs导致偏移不唯一；一个父日志所有网格偏移恰好+150000µs。额外同属B1的anchor边界反例也exit4：anchor相对理想网格恰好150000µs。每个副本运行前后SHA不变，不为过关改原报告。

输出和副本在local_engineering_batch3/test-evidence/read1_B1_cbe00db8，含CASE_SUMMARY.json及每例stdout/stderr。未创建新KR1合成目录。

完整脚本run_tests_B1_round1_v1.ps1实际执行：真实报告正负例组1/1通过（5次CLI）；新执行链10/10回归通过，其中全量307父几何的合成CLI正例及少行反例继续通过。脚本exit0，捕获B1_ROUND1_TEST_OUTPUT_V1.txt。gate/runner测试仅替换SSH Popen；全部测试policy/动作记录仍在test-evidence。

## 本轮范围以外的实现解释

Claude指出builder精确D2==certificate、assembler精确覆盖、D1 adapter提取器网格行键也会被同样偏移阻断。按用户要求已把Claude决定的“统一理想网格键、沿用同一A匹配规则、逐行保留理想/提取器网格”登记tracker，明确为实现解释和未来单独交付事项。本轮不改builder/adapter/assembler，不修改其比较语义，不自动推进读取二或组装。

## 边界与交回

没有服务器连接、真实DB/数组/排除文件读取、GPU、真实policy修改或真实条目初始化。仅使用本地已回传试跑报告及固定timeline元数据。真实policy仍为046f3c25095ddbb12f8fdbbbf295ea1d75c90928018c947b11946e8e99d915a5。

旧v1验收器、v2执行链、FULL_V2原plan/request/spec及所有已审旧文件按历史保留。新SHA见manifest。交回Claude重审；本轮为用户允许的唯一修复轮，若仍BLOCK则停下询问用户。
