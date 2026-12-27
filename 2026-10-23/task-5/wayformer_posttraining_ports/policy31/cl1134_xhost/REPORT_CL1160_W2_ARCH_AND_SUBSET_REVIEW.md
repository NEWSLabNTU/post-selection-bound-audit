# CL1160 交科研（8）｜生产逐文件核对与三件脚本送审

Tier 1
Action: read-only

**建议只审子集。** V-1 全同。V-2 有 13 个同路径文件确定不同，另 158 个 243 路径缺 142 同路径实物依据。V-3 的 165 个可编辑源码实物相同，均未晚于三次正式开始。已触发私有环境对齐要求。生产扩展为 aarch64，243 已加载扩展为 x86_64，原生环境无法同时满足生产二进制逐字节相同与本机可用。未建无效副本，未改公共环境。全量及分担仍阻断，子集等按摘要批准。未占卡、未挂等待程序、未做跨机数值前向。[C01][C03][C17][C33][C34][C35][C37][C38][C39][C45][C47][N01]

## 第 0 步

先核转发摘要和相邻回执，二者与正文一致，回执末行通过。11 条文件摘要和 3 条行绑定均核对。未见与先前停报、采集理由及并行准备安排冲突的已知证据。身份表绑定账本摘要，未列开始时间，时间另取生产记录。采集后确认能找回全部 15 份原表，但不能由此推断两个架构的每个文件都有同路径对应项。[C01][C02][C05][C06][C07][C08][C09][C10][C15][C33][C35][C47]

## 1．142 单次只读采集

SSH 2844，PC 与远端均为 UTC+8。包装器 2026-12-14 01:30:55 至 01:31:08，远端 01:30:55 至 01:31:07。首条仅取 GPU 序号，nice 19、禁卡、隔离解释器、禁字节码写入，三根存在，退出码 0。只在授权目录取包元数据、RECORD 和逐件实物。实际采集通过标准输出回到 PC。没有二次连接。[C04][C11][C12][C13][C14][C21][C22][C33][C47]

- **V-1** 15 份 RECORD 用生产探针的文本换行处理和 UTF-8 编码重算，15 份与 CL788 相同。records 内 record60_ 前缀为归一化原文，packages60.tsv 列出两份摘要。W-1 的 12 张 diff60_ 表按路径、同路径行序号对接上次保存的 243 原始行。共 646 行，含共享库 428、其他 184、包元数据 17、入口脚本 12、Python 源码 4、字节码 1。各表摘要和分类见扫描底单。[C05][C06][C16][C24][C33][C35][C47]
- **V-2** 对上次未决 2,686 项以三个安装根的相对路径逐一映射。2,350 项的 142 记录行和实物均等于 243 实物，165 项靠实物与时间佐证。另 13 项的 142 行和实物均与 243 不同。158 项未取得同路径实物且 142 的对应包表也没有这些路径，全部是共享库。上次核同的 306 项未重复采集。逐项见 files60.tsv。[C15][C17][C19][C24][C33][C34][C47]
- **13 项明确不同** 包括 NumPy 和 SciPy 各自的 __config__.py、SciPy 的 libsf_error_state.so，以及 torch/lib 下的 libc10.so、libc10_cuda.so、libgomp.so.1、libshm.so、libtorch.so、libtorch_cpu.so、libtorch_cuda.so、libtorch_global_deps.so、libtorch_nvshmem.so、libtorch_python.so。[C34][C37][C47]
- **158 项缺同路径依据** 含 scipy 96、h5py 29、numpy 15、pillow 13、matplotlib 4、torch 1。137 项仅把 x86_64 换为 aarch64 即可在 142 独有行中找到相应名字。这里只做表间名称匹配，未读取替代路径实物，未把缺项计成同或异。其余 21 项也未推断同一性。[C17][C34][C37][C47]
- **V-3** 06 取 formal_gpu 的 started，07、08 取 FULL02_STEP_START 的 formal 事件。三个开始时刻依次为 2026-11-30 15:32:04.920、2026-12-05 14:00:59.627、2026-12-05 16:32:45.994，均为 UTC+8。MetaDrive 163 项与 ScenarioNet 2 项有实物、无行摘要，依据是 142 现存实物加改动时间。495 次逐项时间比较均未晚于。158 项缺实物没有可比较的时间，不计为未晚于。[C08][C09][C10][C31][C33][C34][C47]
- **W-3** 19 项 CUDA 相关包版本全部相同，19 份 RECORD 整表摘要全部不同。142 列为本次采样。CL788 未绑定这批包的历史整表摘要。[C05][C18][C33][C36][C47]

## 2．身份裁定及待决事项

decision60.json 以 incomplete 记录尚缺同路径实物，保留 13 条 changed 和 158 条 unknown。compare60.py 读取该结果，已知差异触发 private_required。当前没有 V-1 漂移或可核 V-3 晚于的实证，不能自行启用只凭全量逐位相同分担的例外。原始证据完整程度与执行分支分别留在结果和演练中。[C01][C19][C20][C24][C33][C38][C39][C45]

生产 RECORD 明列 torch/_C.cpython-310-aarch64-linux-gnu.so，243 进程实际加载对应的 x86_64 扩展。两侧 libtorch_cpu.so 的记录大小分别为 259,986,369 和 451,209,425 字节。仅更换虚拟环境目录无法让两种原生机器码逐字节一致。未复制、重命名架构文件或回填历史摘要。请科研（8）单独裁定跨架构情形的对齐目标或新的全量前提。没有据此修改数值标准。[C01][C17][C34][C37][C47][N01]

## 3．待按摘要批准的脚本

以下三件取代 41 版供审查。上版留存。当前仅提请审查 subset，入口不自动挂起。身份结果应同时绑定。[C38][C39][C40][C41][C42][C48][C49][C50][N01]

|文件|SHA-256|依据|
|---|---|---|
|compare60.py|ab312f8b4cce1edc860b9bf7eb3fb4b3c1a48c9e4f2776bc992cb5d25acea55d|[C39]|
|start60.py|558101e867e65f92e11eeb4e6673cb976d9242a8433a69460e4bcf90eb621053|[C40]|
|wait60.py|0282b22ba2c60c184f46d3e81ff506406ca1a6c94b709faf68c44dad796b5997|[C41]|
|decision60.json|65545b831c306ddb5647d0b94a8d78e2194ca31908f6920d32129b05c10b866d|[C38]|

按 CL1160 分开子集和全量。子集可在身份待定时单独获批，绝不据此宣告分担。启动时校验 243 真实源码合成摘要、2,992 项实物、三颗配置、权重和账本实现。沿用 31 窗、每批 128、双遍独立进程及两读间隔 15 秒，保留资源门。全量是独立入口，另须适用的身份结果和 241 补取权限。分担须双遍和三颗各 2,915 窗全部逐位相同且身份分支允许。[C01][C03][C07][C17][C39][C40][C41][C42][C51][C54][C55][C56]

双遍全同则全量逐字节补比所有差异窗，任何一位不同仍按全量逐窗摘要统计差异，原数组留 243。子集外每颗按固定 SHA 排序最多抽 32 个差异窗补数值。分布标明覆盖范围。PC 新增中转上限 60,000,000,000 字节，按计划保守预扣，下一组放不下即停，记录缺窗并禁止通过。预算保守度可能使实际用量低于上限。尚无真实中转和全量结果。[C03][C39][C40][C41][C42][C45][C52][C53]

## 验收计划与工程记录

V-1 至 V-3 见 PLAN_V60.md 及 r2 补正。单字节、单摘要位和晚 1 ns 反例均按预期检出。初版 verify60.py 在本机 Python 3.9.13 解析星号下标时失败，未发远端。原值诊断后仅加元组括号，另存 verify60_r2.py，先记原因再重新构造，原输出、诊断、差异和复跑输出均留存。没有更改预期值。[C19][C20][C21][C22][C23][C24][C25][C26][C27][C28][C29][C30][C31][C32][C57]

三脚本验收见 PLAN_X60.md 和 testX60.txt。PC 离线演练 50 项通过，自有短进程在场时等待，自然退出后两读通过只触发本机标记。演练含身份阻断、零符号位、全量缺窗、固定抽样、预算少一字节及截断汇总。未调用实际等待入口、未做真实传输或服务器起跑演练。验证范围不含 GPU 运行表现。[C39][C40][C41][C42][C43][C44][C45][C47]

## 前提文件与破坏性命令扫描

Codex 自扫会话第 2583 至 2847 行工具请求，原样见 scan60.txt。P0 为派发绑定，P1 为生产身份、时间、W-1 和 W-3，P2 为身份决策，P3 为脚本演练。其余候选时间资料与早期方案为背景。采集、核验、测试和扫描程序为工具。扫描不展开变量或工具返回。手补变量所指文件以文末各项为准，旧 12 张原行表与本轮生成文件摘要另列在扫描底单。142 未取到的 158 个同路径项见 files60.tsv 的 physical 为 unknown 的行，查询方式是 collect60.sh 逐路径检查，未遍历其他目录补找。[C12][C17][C22][C24][C34][C46][C47]

唯一服务器命令见 2844 号请求第 1–43 行、输出第 1–6 行、标准错误第 1–3 行和元数据。包装器按自身设计读取已知主机文件并写 PC 审计底单。扫描命中含拒绝词正则和送审源码文字。扫描后仅复读底单、取摘要、撰写和审查本件。无删除、无其他主机操作、无标签或留出访问。[C04][C11][C12][C13][C14][C46][C47][C57]

```claims
C01 | sha | T5\cl1160_ruling_wf_nuplan_w2_production_file_digests_142\RULING_CL1160_WF_NUPLAN_W2_PRODUCTION_FILE_DIGESTS_142.md | f208cce316a7e5c1e15eded2ffbae95c0d97ee257080477c715b8aa1e6e24114
C02 | sha | T5\cl1160_ruling_wf_nuplan_w2_production_file_digests_142\CLAIMS_RULING_CL1160_WF_NUPLAN_W2_PRODUCTION_FILE_DIGESTS_142.txt | dca382ffec49773347d147e217ad3a5638b6ed89894a75e10e7e8e9f14890433
C03 | sha | T5\cl1151_ruling_wf_nuplan_243_env_identity_and_relay\RULING_CL1151_WF_NUPLAN_243_ENV_IDENTITY_AND_RELAY.md | a1b9b440502c3bbb59274c2b93a099a6e1f6e55d18a95a9c75bd127766264981
C04 | sha | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C05 | sha | T5\cl788_wayformer_ledger_stage_b\PRODUCTION_BINDINGS_CL788.json | d23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac
C06 | sha | T5\cl788_wayformer_ledger_stage_b\probe_142_launch_bindings_r2.sh | 99e1f946d9757537273282e2f9d33a96cbc830f94d698419008e467f2befcaa3
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1116_xhost\STEP1_FORMAL_LEDGER_IDENTITY_A01.tsv | 84bf45e3fc3afb7d2ead2cf377bcaf07903c6c9f1dce167c89da093fc6492579
C08 | sha | T5\cl788_wayformer_ledger_stage_b\records\s20261006_formal_first_readback\formal_gpu.json | 454abe58bee86252fa9da18dc5c5849aa22b258539d76b551051d8c9c76d866b
C09 | sha | T5\cl788_wayformer_ledger_stage_b\records\S07_PROGRESS_20261205_03_RAW.txt | 5475605e17891f9a27a0751e1b27b39d7e3dcdf7d4930df766cc44299465869d
C10 | sha | T5\cl788_wayformer_ledger_stage_b\records\S08_SEGMENTED_PROGRESS_20261205_02_RAW.txt | 2b83f42eda1de505266ecdc1f24c02bd1648b8dad3f0f2d09a2971420a6be3fc
C11 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2844_10.2.15.142\meta.json | 71fcf55bd4a091cd9550bc925b4df68ef0c5af8347f75dc29281f1cb97c3e4be
C12 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2844_10.2.15.142\request.txt | 1cb9fbd1a6b2e55012f746a594f5817d060dedea2c96200c2247d324e3e2ad96
C13 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2844_10.2.15.142\stdout.txt | b274be7096dfabba74104260a0a251d72219c465b4d7a2b14a02c3a81c871e3b
C14 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2844_10.2.15.142\stderr.txt | 3b0cabcb16cdc2163b609e34ea8af3191e5adf2f75c22464c7f49fb839565549
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\REPORT_CL1151_W2_STOP.md | efe034b5520ae778654e2486429dfe3f2c793f31c91727f8fb4a21ce589eecde
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\RECORD41.tsv | c1e509c5f2728f8b2628f6576fd6033d97afb714476db52ec55028a715d74a51
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\loaded51.tsv | 47379b29071d709b82b7591b7c58b79dac1b62c2ed62d54978811017498e48bd
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\cuda51.tsv | 33e5b317c12f2e22345ff9475ad78d8999359b2e3d1ac0b523bc36be9a8e4ca5
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\PLAN_V60.md | e70b495de045f4b4f3c35e34d423695ba23a3e597a63950b695236f0d495e11d
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\PLAN_V60_r2.md | 45056ea9f8ab6f0d67e364e341c714c73051e668d5134760f4137213b00c1394
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\read60.py | d5e120abcbf1ecc3ffc53cc55a50310291636cfbebc0f0aa4537ef9c402f11ac
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\collect60.sh | bc917e2cb8e9a6d8361ba6abd4f12177b6c0327ba6dbdcecbfe5b8de644dac55
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\verify60.py | 4e31420126a917fa2d88016947f08d2eb5491ea7b33a4db568106afc5cda51d3
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\verify60_r2.py | 073c41a6a6ab9e30e2aeb4e5d12f357172d4a4e8d59583c921ef9f24003f10c0
C25 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\syntax60.py | 1ac27d94ec106c0243d412d5a37c4f4a0166ebec58004553ff0d0c9a74f112ad
C26 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\beforeV60.txt | 16c061402aa67e8f52b04c76858d2fb5b1d6e5428591d42f399d43994baec378
C27 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\prepare60.txt | 505a468a86f155bdc160e009aebe574ac188c7cc73c98d8e639fcc8d07d03e12
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\syntax60.txt | 7e4304b330c1bdf1794b1faffa15d4a9570de65c9aa6ad0f14b5c4ad6e8ef19e
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\change60.txt | 4602eb4268a5b8d03369b4e14a9c975fba74506456b68b9c85007bfd719811a2
C30 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\change60.diff | ed1d17531727f274b2e251fc71ec1abcf01b66be35866e682ee6c6f052c44905
C31 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\prepare60_r2.txt | e2b2de3827096e59e6f809434874064281e0d13b118cd2dead99498d5b8f505c
C32 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\testV60.txt | b737cfa7c70d9e0ff3fd14c1dd3024fbe8e580bde0cbeb4f700fdf3f0316dcf7
C33 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\result60.txt | 3b889f24af9b8386cb618d0f48f7773e7ed22079c8fe79c6f4128c1291243fab
C34 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\files60.tsv | a3ccd381998befff37373a769fedf8fe44820ad32313e0656904320230795d55
C35 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\packages60.tsv | 2f4f2b5ba4300092da12b9e22cd4988d1e26a26da47cbae61d3e058e4f9a94b9
C36 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\cuda60.tsv | 67585c7bc4b877e4ee188b3ef3c8141817fad11f29382082095d2a614291a4e8
C37 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\diff60_torch.tsv | 99954a69446e52e87eb95034ef850af7246a3dbdc8451c41f0380beafaa13ab8
C38 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\decision60.json | 65545b831c306ddb5647d0b94a8d78e2194ca31908f6920d32129b05c10b866d
C39 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\compare60.py | ab312f8b4cce1edc860b9bf7eb3fb4b3c1a48c9e4f2776bc992cb5d25acea55d
C40 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\start60.py | 558101e867e65f92e11eeb4e6673cb976d9242a8433a69460e4bcf90eb621053
C41 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\wait60.py | 0282b22ba2c60c184f46d3e81ff506406ca1a6c94b709faf68c44dad796b5997
C42 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\PLAN_X60.md | 6d63f7da8397a3b5bb228db022b26cc365c8ee5b0fae467a6d3f31f2bf5ecbbe
C43 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\test60.py | c0840021731dd810ba6c4a182b039875dc8fc6223c38d24e8f5c1383b2326211
C44 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\beforeX60.txt | e2afe98ffa298fc6035b88ef13cc33a4f220f050cf3e6f667dfc3ea322cd520d
C45 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\testX60.txt | 902edea94e009e943367b9080c1e0ce14b593ae1404ad7485104e62bd13cab81
C46 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\scan60.py | cc5ad0b1c376fd6cfacc2f7e4572e2cb87d2c90fa5125fc746f6a5c7e1b6f351
C47 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\scan60.txt | 835ea3ca503a53d91c3702cf4aa32d31cc432e9e1d4ae77fce2c02681dad6d57
C48 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\compare41.py | ef591273b1ee5fa2f33973e3d426501221c786bd002169ad90f725340c562e8f
C49 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\start41.py | aef55d5f99e5de20a3f169ed839a5028fd5158867a701d71a85fec8ddeb41b1c
C50 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\wait41.py | 68a27ab896ba947bb6ed32d627e59fa830e3dd9c84eb31d399477b8fa55f405a
C51 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\PLAN_CL1141_A01.md | 231e3fb9b224334d2fcf7cc95a0b869c2fdc98f2d3fde714fd3b4b424609f91c
C52 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\put41.py | 62b941a5ef58d2009ca2fc8c83a8785ab15a9eb02a7be1ef61efd816a8eb491e
C53 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\reference41.py | 682f722372148abfcdccb07ec8819d306db86a3c35a6e7b05c14724ecda7800b
C54 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\refs41.json | 5f6f20f21511a36312864bd66fe227e49e9cced4b1781807867d6f9b1bc14296
C55 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\subset41.json | d05d409a2a011e1f6e81ae22d40f0ffb8e6a72645afdc7553167fde5ec751026
C56 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\inputs_audit41.txt | a071eaa42b72658273cf4dcb8105297e2f81f5fb3b79c28b31997b3916264d61
C57 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 架构兼容性判断、请裁定事项、执行和提审范围
```
