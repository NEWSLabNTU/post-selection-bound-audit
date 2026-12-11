# CL807 GPU 范围切换修正、重新绑定与接续记录

Tier 2 - 如果生命周期修正或证据绑定错误，会使 GPU 门与后续演练脱离已核验的计算；通过保留原始目录、分离新运行与逐份核验回执恢复。
Action: none

## 1 结果

按本聊天“请立即修正然后重新绑定入口后接续”的授权，修正、部署、重新绑定和启动已完成。当前运行目录是 `/tmp3/thsxw_wf/cl807/r4_scopefix_a03`，启动父进程为 439309。原始运行目录及其失败输出保留。[C01][C02][C03]

新入口重新完成五窗 R/V，R 为 7,409 行、61 批，V 为 7,540 动作；R 的最大轨迹坐标差为 0.0000152587890625 m，Top-1 改变数为 0，两份门回执状态为 pass。[C04]

演练子进程 442927 已退出，独立的全量子进程 518357 已通过入场并开始实际前向；状态快照里全量已完成 6/2,915 窗，R 为 5,115 行、42 批，V 为 5,270 动作，Top-1 改变数为 0，未产生退出文件。由此确认已经越过原先范围切换时的占用拒绝位置。全量门尚未完成，不能将五窗回执当作全量通过。[C04][C05]

## 2 修正和验证

新入口为 `code/run_cl807_r2.py`。演练和全量范围各由一个顺序执行的独立子进程处理，前一个进程退出后再开始后一个；子进程错误向上抛出。[C06]

本机验证确认原有 11 个非范围调度方法的 AST 相同，R/V 与 B10/名次检查的范围内计算主体 AST 相同。零幅和访问检查的夹具分别观察到两个不同子进程；首个子进程返回 7 的反例阻止第二范围启动。服务器上重新核验旧计算依赖逐文件字节相同、CPU 方法相同后才接纳旧证据。[C07][C08]

GPU 占用、磁盘、训练和证书护栏沿用原包的相同字节；差异文件记录了调度方法与 CLI 的变化。[C09][C08]

## 3 CPU 证据重新绑定

源运行 `/tmp3/thsxw_wf/cl807/r4_s04_a02` 的 CPU 任务以退出码 0 完成 2,915 窗、29,150 个窗/方法/幅度组合；九份全量及九份演练回执此前逐份核过身份与覆盖数。[C10]

本次再核验原 CPU stdout 摘要及上述 18 份源回执摘要、种子、checkpoint、账本、缓存、窗集和旧代码绑定。新回执仅变更 `binding.code_sha256`，证据内容、门名、范围与窗集保持不变。重新绑定前后的摘要和源路径逐项写入新目录的 CPU_RECEIPT_ADOPTION 记录，原回执未改写。[C08]

新代码清单摘要由下列文件绑定，WAVE 同时绑定新入口名称；checkpoint、缓存、正式账本、登记窗序与 B10 顺序未变。[C11][C12][C08]

## 4 已启动的顺序与范围

启动前核验第三颗训练完成 150 轮、无其他登记训练在跑，CL788 证书完成、四窗抽验相同、compare ready、access settled/include，任务盘余量约 2.88 TB。GPU0 入场前空闲，随后计算进程为新的全量子进程；GPU1 的既有作业保持原进程号。[C03][C04]

已启动的链依次执行：零幅门、六份正幅演练及清单、B10 与全账本名次检查。任一阶段返回非零就保存失败阶段和退出码并结束，不进入下一阶段。[C13][C17][C18]

这条链遵守 r4 的 20261006 无标签门与演练范围。三颗全量正幅、正式封存及标签读取不在本次启动内；第七闸尚待的分析子项仍依原派发保留，不能写为全部门通过。[C14][C03]

## 5 前提闭合与审计

按角色闭合的文件：计算与消费入口为新旧 runner、原 GPU admission、GPU monitor；工具为构建器、本机验证器、安装与采纳脚本、启动器和只读状态脚本；观测为 CPU 原完整读回、33 文件安装核验、18 回执重新绑定、启动前核对及两范围状态。上下文文件为 ENVIRONMENT；自身旁支闭合为此前的范围切换停步记录。后续阶段尚未产出的回执未读，原始数据标签未读。[C01][C07][C08][C09][C10][C03][C04][C15]

会话扫描覆盖本次授权消息至包装器第 1944 号状态输出，共 24 次父层调用。扫描的 4 个进程信号词和 5 个删除移动词均来自扫描器自己的正则定义；未执行相应操作。检索限于本任务 records、已绑定的 SSH 包装器、技能文件及本聊天精确文件名的分段日志。未使用子代理。扫描结束后的本地操作为报告写入、摘要计算与提交检查。[C16]

执行中的 launcher、脚本与证据摘要如下；正式全量完成结果须以本运行后续回执为准。

```claims
C01 | sha | cl807_wayformer_noise_production/REPORT_CL807_ZERO_SCOPE_TRANSITION_STOP_20261203.md | 97c7ca669d0a093285be607071a9229efde80ee2898fd309e81df285d2d690d2
C02 | sha | cl807_wayformer_noise_production/code/run_cl807_r2.py | 41dddca1cc74eca8e116aa0bfa19a36c2c4fe6e54bcbb756746e37c019c5bc32
C03 | sha | cl807_wayformer_noise_production/records/CL807_SCOPEFIX_LAUNCH_20261203_RAW.txt | db587fee7bdd4c222cf6897dc1e23ca5fc0a7d855362e6d2700ec68c115e7310
C04 | sha | cl807_wayformer_noise_production/records/CL807_SCOPEFIX_STATUS_04_20261203_RAW.txt | d3da5a555beadc258daa38d4b7d71680f4845447c7a03b9ea37cc13988917378
C05 | sha | cl807_wayformer_noise_production/records/CL807_SCOPEFIX_STATUS_03_20261203_RAW.txt | cb338e668e558896d060f7128faaa52fd4d36d6fe26278d8ec95f5aa7536a76c
C06 | line | cl807_wayformer_noise_production/code/run_cl807_r2.py | 193 | contains "subprocess.run(command + [scope], check=True)"
C07 | sha | cl807_wayformer_noise_production/records/CL807_SCOPE_REPAIR_TEST_RAW.txt | 991855c918a580b59a76e669c7a5ecc1050a12bb9cf6a42ccdab7c70b40581cf
C08 | sha | cl807_wayformer_noise_production/records/CL807_CPU_REBIND_20261203_RAW.txt | 2096117d77a7a4ba7399c29e879c84d4fe7f763bb7f2a4c017e46576059abf67
C09 | sha | cl807_wayformer_noise_production/records/RUN_CL807_SCOPE_PROCESS_R1_TO_R2.diff | ae1ac34e89f380a223afa003be359c936d256f60e6a789eddbc790fa626efed6
C10 | sha | cl471_wayformer_training/remote/ssh142_log/1926_10.2.15.142/stdout.txt | fa93b53e84bbf19774c71ecb987f312bd559b99dcb9dbdc414fd864a42a0a301
C11 | sha | cl807_wayformer_noise_production/records/package_scopefix_r2/BUNDLE_SHA256.txt | cf19c196b68c41521d037c19abaa5f71982ff756860e10215fe757761ec1c8bf
C12 | sha | cl807_wayformer_noise_production/records/package_scopefix_r2/WAVE.json | 46b3ad57e28ae9006cc328195465a5c5ebeda946e75d6938bf5c65d23afa3f7c
C13 | line | cl807_wayformer_noise_production/records/start_cl807_scopefix_chain_142.sh | 64 | contains "for phase in zero rehearsal access; do"
C17 | line | cl807_wayformer_noise_production/records/start_cl807_scopefix_chain_142.sh | 69 | contains "-ne 0; then"
C18 | exec | cl807_wayformer_noise_production/records/start_cl807_scopefix_chain_142.sh | 33f62eb267b2c25fb52d042f186d411cbf0a7b76937bb2a449cc8e1538d47e5a
C14 | sha | cl807_wayformer_noise_production/DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 143778a5fafe028377aaa36e15b9494dffb70c3f5a6f35d28684c12e6513c2c0
C15 | sha | cl807_wayformer_noise_production/records/CL807_SCOPEFIX_INSTALL_20261203_RAW.txt | ee3d4bda4790632c43d41ff10b113e948f996fdef9d09df7ebb3fddaa6622b60
C16 | sha | cl807_wayformer_noise_production/records/CL807_SCOPEFIX_SCAN_20261203_RAW.txt | a655cb5e7d9e1775c531fb91e92868abcb12d3e3a1a28dfed3fcb16372b56e91
```
