# Claude读取二执行链交付复审请求V1

请只读本地复审，记录实际审查者身份、模型家族、cross-family及fresh与否，分别列blocking/non-blocking并给PASS/BLOCK。本轮是第2级工具交付；不得连接服务器、读真实DB/数组/排除、改真实policy、init/open真实条目或查询GPU。v0b01收尾前K线互斥仍有效。旧理想网格PASS不能替代本次复审。

先读本目录DESIGN_V1.md、DELIVERY_REPORT_V1.md、READ2_EXECUTION_REQUEST_V1_DRAFT.md、MANIFEST_V1.md及源码/diff；PRIOR_REVIEW_AND_R203_PROVENANCE_V1.md记录上一轮PASS与两条non-blocking。请保留R203，exit1是主线合法policy变动导致旧harness末尾断言，不是27条CLI失败。本次不改旧测试。

重点：

1. D1 adapter v2是否仅兼容含A/D4的D2报告，保留D1全部身份、manifest、排除鉴别与覆盖；新原因计数对A只计数、records标input-only，不读A数组、不进入比较。
2. 远端scope是否只D0/V0两身份数组/manifest/exclusion、已验收A exclusion及回执、自己的读取一report JSON；只在自己新root写。生产必须全部307个D0/V0（含历史首个D0），A按完整45父状态快照取全部当前已验收者，不额外要求全部A完成；拒绝partial D0/V0、未知A状态和遗漏已验收A。未来格式不兼容不得降门槛。
3. gzip仅传输原回执，payload2MiB、解压32MiB、报告128MiB/stdout180MiB/stderr1MiB、逐文件SHA、只读数组与single-link是否可达且失败非零；没有自动拆包、重连、重试、清理。
4. 真实gate/runner/remote是否保留读取一v4的单次init/open/close/record-result、clock/evidence/hold与负载门槛；read先有同root/spec上传PASS，runner返回先close，批准事实模板默认false、不能init/open真实条目。记录本机及服务器原始起止。
5. 本地read2_local_pipeline_v1是否使用固定SHA的rekey、builder v2、bridge v4/未改assembler v1和comparator v2，并在record-result无写入重算、逐字节验所有产物；比较为0也必须COMPARISON_REQUIRES_USER，不得自行决定materiality或freeze K。三角色诊断不改记录加权/父日志重采样，不代替cell披露。
6. 检查tests每次真实runner仅SSH Popen被替换，实际worker/count CLI与合成数据写法，超时/超限/改行/改A计数/前置/互斥/验收/共存/回执SHA/partial scope/payload/解压故障确实在真实入口拒绝。非目标policy副本合法更新不误报真实policy变更。
7. 尚缺真实完整catalog和budget这一事实是否如实保留，当前没有真实full plans、没有占位值可误执行；未来请求需用户分别批准upload/read并明确复用读取一JSON这项metadata读取。

复跑（请选择尚不存在的证据目录，禁止清理旧证据）：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File "D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261103_K_READ2_EXEC_PREP_V1\run_tests_v1.ps1" -EvidenceDirectory "D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\test-evidence\KR2_CLAUDE_A1"
```

已实跑同一入口，最终KR2_FINAL_POLICY_COPY_A1为exit0/31项事件符合预期（含遗漏已验收A被拒、真实policy只读快照副本的非目标条目保留）。请重点对照决定V2的D3：不额外等全部A完成，scope必须包含全部D0/V0和截至快照时全部已验收A；A快照未决不能变成可执行计划。回复请另存本目录CLAUDE_REVIEW_RESPONSE_V1.md。若BLOCK，按用户三级规则直接修一轮blocking后交回；仍BLOCK停止询问用户，non-blocking仅登记，不混入修复轮。
