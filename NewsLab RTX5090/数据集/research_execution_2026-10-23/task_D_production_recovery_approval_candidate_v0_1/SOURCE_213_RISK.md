# 213 场景来源边界（待确认，未接受风险）

本文件只汇集已有证据，不批准生产复用、不修改原记录。

- 批次：train-s02-batch-0006；首 recording：2021.05.21.11.47.54_veh-27；213 场景。
- 原 token：560a406f2fa64e5bb5cda5bd2aced0ca；原 artifact：e0f76ce88bf842b9b6a76e53b536ddec。
- 原提交 allocated：937721856 B；原树 SHA：153e6d76ec5f51b11248f7184b372a5d1b0a68eaad713ed8404497abe3c0848f。
- 当前核验树 SHA：afa2b0fe28684895d55c2640b39e70072b77267ca55abf2051a1ab0f0d5f472c；分配量较原提交减少8192 B。
- 原提交时逐辅助文件基线不存在；不能追补删除文件名称，不能把隔离复现的 atexit 清理归因当作历史逐文件证明。
- 213 场景 SHA 的已有期望来自 v0.33 退出后基线/旧部分索引，当前与该基线一致。不证明从原提交时刻到现在一直不变。
- 另外23 recordings /3319场景，已有执行证据表明当前整树摘要及分配量等于原账本提交。sha256_manifest包含排序相对路径、NUL及完整文件内容；不含目录/元数据/分配量、无长度分隔。该约束的具体边界见 SHA256_MANIFEST_SOURCE_CHECK.json，不扩展为绝对历史证明。

重验证通过“registry 路径+SHA -> record-6.json 路径+SHA”关联。原 token 仍是原 token，不是新 revalidation 提交：
- registry SHA：785809e53a0b4f95509fbf20b168502b182a5557e0a5e4a65beb2db83ffc4bd6
- record-6 SHA：abf9504a44a8d22622149c7a9a3d13d82b0dd2eb3b5835663fa58b7c69d6062e
- 上述 registry 的 approved:true 仅为 ISOLATION 夹具，production_authorized:false，不提供生产权限。
- 本机实际路径及完整哈希在 EVIDENCE_INDEX.json 和 SOURCE_SHA256_MANIFEST.json。没有新生成生产 registry。

第2–5批首 recording 同类漂移仅引用现有 record-2..5：96/47/59/91场景，均保留原提交/PASS/金额和历史辅助基线缺失限制；不重新计算、不追查不存在的历史文件。

父会话倾向复用，但需对这213场景来源边界显式风险接受。当前 risk_accepted=false；该同意准备候选包不等于接受风险。

另一项独立边界：v0.46的151对场景 raw SHA 全不同；v0.47全量结构诊断记录151对深度内容相等，六类字典键顺序差异。顺序对正式H5/训练输入的影响仍未解决；v0.48仅可行性方案。CL51b索引 summary 语义/键顺序一致不替代场景预处理一致，AutoBot样本历史通过也不替代此新旧对照。
