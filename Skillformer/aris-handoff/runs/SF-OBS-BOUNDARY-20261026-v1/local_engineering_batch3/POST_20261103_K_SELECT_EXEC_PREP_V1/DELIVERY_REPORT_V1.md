# K 选择执行链本地交付

第1项，LOCAL_SYNTHETIC_PASS / CLAUDE_REVIEW_PENDING；真实请求为未完成草案。新 common/gate/runner/remote/worker 五个文件，旧 K adapter v2、boundary v6、run v6、select v3、math v2 均未改。worker 内置实际复用依赖的SHA，验证后导入；未来upload按依赖lock逐文件回读SHA。

范围差异已明示：旧 general input loader 会读取 exclusions，旧 run 会读时间线计算筛选。本轮新worker保留原K gate/select/report，单独接入不打开排除文件的生产store input stream，并读取已存代理判定。这是读取接线的新实现，待本次独立复审；不声称旧复审覆盖新接线。真实代理产物及D4旧schema衔接尚未完成，草案列为阻断，不伪造真实可执行plan。

实际执行 test_k_select_execution_v1.py，最终证据 `D:\Codex\Skillformer\test-evidence\KS1_5e35eb49`，exit0。生产 pack_inputs/write_group/manifest_bytes 创建合成 NPY；adapter v2 验证合成时间线、filter v4 分类得到代理；真实worker CLI通过原K gate/select产生完整 selection 和 completion，actual_K_frozen=false。未创建排除文件，证明新接线没有借读它；未来flag、缺proxy、B角色、非法上限4个负例在同一真实worker CLI非零。真实gate在policy只读快照副本上init/open，互斥未解除和false夹字段两例拒绝；真实runner只替换SSH Popen到边界1次，payload/clock/原transport/环境均真校验，然后先close。已消耗条目再次open exit2。Popen边界中断不提供服务器成功证据，不冒充完成了真实执行或验收。

先前 fixture 创建了生产write_group要求不存在的目录，首个本地 harness 因此失败；已修为仅创建父目录，原失败证据 KS1_729d6ad6 保留，未触及工具规则。后续开发测试目录亦保留。只使用合成数组、已存控制文本和真实policy的只读快照，不连接服务器、读真实数据或用GPU，不写真实policy、不init/open真实条目。v0b04期间禁令继续有效。

本包独立交Claude；身份/家族/fresh待实际回复登记。当前没有新Claude结论。manifest绑定所有新代码、文档和最终测试证据。执行请求列出全部未满足前置条件，不改合同、预注册、K规则或统计方法。
