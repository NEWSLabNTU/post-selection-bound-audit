# Claude 交付复审请求：K理想网格重键、proxy builder v2、bridge v4

合同 SF-OBS-BOUNDARY-20261026-v1，第2级工具交付，只审本地原件。请记录实际审查者身份、模型家族、相对Codex的cross-family属性及是否fresh；分别列blocking和non-blocking，给出PASS/BLOCK。不把本地交付PASS当作服务器动作或K冻结授权。

请先读本目录 DESIGN_V1.md、DELIVERY_REPORT_V1.md、MANIFEST_V1.md，以及三个新增工具及builder/bridge diff。原assembler v1、D1 adapter v1、builder v1、bridge v3均保留未改。读取一工程证据复审SHA `25987b4963f06b30afdeaf22c4328e743dc63dd931c80ceac08707b1e452f60e` 已核对登记tracker；其PASS不替代本次审查。

重点核对：

1. rekey严格使用SHA固定checker v2 MATCH映射，对D2及D1都只换grid_timestamp_us，anchor/eligible/reason一律不改；映射不是一一对应、行缺多、非MATCH或摘要不一致必须失败；输出固定原输入/映射/certificate和工具SHA，可逐行反查原提取器网格。真实报告含A的352父和D2仅307父的视图区分是否准确。
2. builder v2和bridge v4是否重新认证rekey、拒绝同步更新下游输入SHA后的改行；certificate逐网格覆盖、lidar_decision_sha256和原assembler v1核对是否完整保留。不得修改规则、过滤语义、anchor选择、历史/未来零点、合同、预注册或统计方法。
3. 对D1历史数组/排除来源和D2历史元数据来源的声明是否准确；兼容v1的内部metadata视图是否和外层追溯证据配套。不得把合成FULL_TIME_RULE当成真实读取二。
4. 实际重跑真实CLI链，307父/167476行全部通过；合成D1必须用真实store/canonical/adapter/checker入口生成，并带49926/50019µs偏移；三项用户故障及额外缺多行、判定/anchor篡改、SHA/限额故障均在真实CLI失败。检查commands.json中每条stderr，不能只看总计。
5. 只读、非零失败、资源上限、原版本字节不变；不连接服务器，不读真实DB/数组/排除文件，不改真实policy、不init/open，不触碰主线V0。V0批次从init到收尾的K线互斥保持。

复跑命令（EvidenceDirectory应选一个尚不存在的新目录，禁止清理或覆盖旧测试证据）：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File "D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261103_K_IDEAL_GRID_ALIGN_V1\run_tests_v1.ps1" -EvidenceDirectory "D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\test-evidence\KG1_CLAUDE_A1"
```

本轮已实跑同一PowerShell入口，27条真实CLI调用符合预期；主证据在test-evidence/KG1_20261103_SHELL_A1，A1夹具失败和A2完整通过也保留。请求只允许本地复审；请把回复另存为本目录CLAUDE_REVIEW_RESPONSE_V1.md。若BLOCK，按用户三级规则只修一轮blocking后交回Claude；修后仍BLOCK则停下询问用户，non-blocking只登记。
