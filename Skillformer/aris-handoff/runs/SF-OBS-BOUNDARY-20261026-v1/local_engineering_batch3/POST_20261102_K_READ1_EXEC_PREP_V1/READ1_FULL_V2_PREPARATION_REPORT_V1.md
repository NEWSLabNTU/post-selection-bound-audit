# full_v2 本地准备报告

合同SF-OBS-BOUNDARY-20261026-v1。状态LOCAL_PREP_ONLY / CLAUDE_REVIEW_PENDING。

用户转述的Claude独立核对已登记tracker：试跑四个D2父日志网格34/336/45/242逐个匹配certificate，timeline帧3020/33600/4500/24220匹配冻结帧数，六个父日志缺pose均0。该次转述未给单独回复原件/SHA、具体Claude模型或freshness，登记为未提供，不作推定。

## 新原件

FULL_V2下新增spec、upload/read plan、scope、certificate及生成certificate的action。352父日志/3295分片，D0/V0的307父对应certificate167476网格。原BUNDLES_V3/full_draft_*、旧请求和全部已复审旧源码原字节保留。

新条目k_read1_fv2up/k_read1_fv2rd；新远端唯一目录k_read1_20261102_full_v2。reader4500秒由本次用户决定明确设置，reader v2与8生产模块不变。预算取试跑三种外推最大约1505秒，再采用约3倍量级保守余量；4500是用户明确最终值（精确三倍约4514.29，未冒称精确上取整）。冷缓存、少分片样本选择偏差、T8争用及资源等待仍可能导致失败，预算不是完成保证。完整过程写入READ1_FULL_V2_EXECUTION_REQUEST_V1.md。

## 必要执行链版本

旧chain没有certificate验收或测试路径路由，因此新增common/gate/runner v2，保留remote controller v1和固定reader原件。

- common v2将test前缀条目记录路由到test-evidence/KR1；生产记录仍用KR1。新plans固定certificate pin及checker源码SHA（在chain_sha256中）；上传白名单仍仅10文件，certificate/checker不上传服务器。
- 新只读checker逐父核对D2数量、唯一性、scope和固定网格身份；输出实际/期望数及mismatches，不改report或certificate。原证据有界读取，最多128MiB报告、200万D2行、600秒本地验收。
- runner v2回传后强制验收，保存D2_CERTIFICATE_ACCEPTANCE.json；gate v2的record-result重新核验。网格不符不能PASS，保留报告并exit4 / D2_GRID_MISMATCH_REQUIRES_USER交用户。
- 缺行非0仍保持exit3 / MISSING_POSE_REQUIRES_USER；若同时网格不符，验收记录独立保留该问题，两项一起交用户，绝不自动推进。

负载/等待阈值、evidence v1/T8、只读DB根、上传10文件SHA、回传限额、单次动作、无重试/清理/重连、先close后读证据等旧门禁均保留。预算4500使完整read需要6360秒远端、6390秒SSH，未来批准余期和共存窗口至少6660秒（111分钟，建议120分钟）；未填任何实际批准/hold/expiry。

## 验证

固定Python3.9.13 -I -B，真实run_tests_v2.ps1执行：10/10 PASS，exit0，完整输出FULL_V2_TEST_OUTPUT_V1.txt。

真实gate/runner的policy副本测试只替换SSH Popen，覆盖正常、闭锁、未启动终态、upload前置、timeout、exit3、回传超限，以及网格数不符不能PASS、缺行与网格不符同时出现仍exit3但保留验收不符。

另外以全部307父的真实certificate几何生成**合成D2报告**（不是实际全量D2数据），通过真实checker CLI exit0；删去一条网格后，真实CLI exit4，逐父不符被完整输出，report SHA保持原样。这验证全量验收规模和失败入口，没有读取DB。

新测试动作记录只在local_engineering_batch3/test-evidence/KR1，fixtures也在test-evidence。旧KR1/k_read1_t*合成目录原地保留，本轮没有删除、移动或改写它们。10个新测试未调用旧v1测试脚本。

两份真实full_v2 plan经load_plan具体预算校验通过；新条目在真实policy中均不存在。真实policy SHA在本轮前后均为046f3c25095ddbb12f8fdbbbf295ea1d75c90928018c947b11946e8e99d915a5。

旧full_draft spec/upload/read plan SHA仍分别为e5efdbd9…0982 / 143d7296…cb65 / c3519e8d…d1e0，未改草案原字节。新code/spec/plans/request等SHA见manifest。

## 范围和交回

没有服务器连接、真实DB/数组/排除/地图/mini读取、GPU、真实policy写入或真实条目初始化。只读了已有本地parents/stat/固定timeline等元数据来准备certificate和bundle。未运行读取一全量、读取二、K、A4或训练；合同/预注册/K规则/统计方法/AMENDMENT均未改。

Claude交付复审请求另存。本地测试通过不等于Claude PASS，也不授权upload/read。未来每个动作仍需用户分别批准。若Claude给blocking，依用户三级规则修一轮再交回；修完仍BLOCK则停止询问用户。
