# CL807 r4 补充 01 部署停步记录

Tier 2 - 恢复时须确保部署的候选代码、预定窗集和工具拒绝的范围都有原始回执。
Action: none
写于 2026-11-30 21:25（台北时间）。r4、补充 01 与同摘要 PASS 回执。[C01][C02][C03]

## 1 已完成的本机工作

补充 01 放行在 `/tmp3/thsxw_wf/cl807/` 下建立独立 WORK 和 DATA，写后余量保留 1 TB。候选目录写定为 `/tmp3/thsxw_wf/cl807/r4_20261130_a01`。本轮完成本机候选代码、逐项验收计划和演练清单，启动真实门前停在部署。[C04][C05][C06][C07][C08]

| 候选生产代码 | 沿用底本与本轮替换 |
| --- | --- |
| 冻结函数及前缀 | 按摘要加载 CL286 原始取角、位移和抽次函数。前缀模块绑定同一 CL286 选择函数。[C09][C10][C11] |
| R/S 前向与存取 | 套用 Wayformer 的动作构造、输入摘要、formal 装批和适配器。在 S 稳定重排后进入共用前向。头、分片与索引保存版本和方法身份。[C12][C13][C14] |
| 无标签门与进程入口 | 独立的 ID 参照、标记读回、零幅比对、构造打分、B10 和全账本名次检查入口。运行器按单份身份调子进程，正幅入口校验门回执和 R/S 份额。[C15][C16][C17][C18][C19] |

[验收计划](ACCEPTANCE_PLAN_CL807_R4_20261130.md)在首次替身前经提交检查。已跑的替身有 23 个预期拒绝，实际逐条拒绝 23 个。构造打分得到 +3000 和 −1000 mm，最高概率并列取模态 1，含假掩码的构造窗标作不可评分。替身的 CPU 路径记录了一条 PyTorch 广播数组只读警告。实机门的覆盖与结果待后续采集。[C20][C21][C22][C23][C24]

[演练清单](records/package_r4_a01/WAVE.json)绑定补充 05 的四窗，并加入一个实际 k=2、L=0 窗。B10 顺序清单绑定演练输入和正式的 100 窗测速名单。归档含 32 个文件，其中 29 个路径和摘要列在[包内清单](records/package_r4_a01/BUNDLE_SHA256.txt)。本机逐成员读回与源字节一致。[C07][C25][C06][C26][C27][C28][C29]

## 2 真实部署触发的停步

首份[原始输出](records/CL807_DEPLOY_142_RAW.txt)为 `REFUSED: denied word`。包装器在建立远端调用记录之前执行此判断，因此这次部署向 142 发出的 SSH 调用数为 0。[C08][C30][C31]

只读诊断用原包装器同一规则检查原脚本。唯一命中是脚本第 9 行 Base64 归档字面量里的 `su`，可执行文本命中 0。解码字节与本机 `cl807.tar.gz` 一致。此拒绝属于核对纪律 v4 A.6 的执行方工具拒绝。r4 引用的常设许可明确覆盖提交检查及引用格式错误，本次按工具拒绝先停。[C32][C33][C27][C34][C35]

## 3 请求裁定

请确认是否批准把[已核验归档](records/package_r4_a01/cl807.tar.gz)以原样文件经 SFTP 传入已批准的独立运行目录，再用原 SSH 包装器提交独立、可读的 SHA-256 核对与解包脚本。恢复前复查写后 1 TB 余量。142 上的真实 CPU 门、全批 R/V、B10 和 GPU 正幅演练仍待执行。[C27][C28][C05][C01]

## 4 前提与原始记录

| 作用 | 证据 |
| --- | --- |
| 前提 | r4 与写入卷裁定、验收计划及计划回执。[C01][C02][C20][C21] |
| 试验边界 | 本机替身 stdout、五窗清单、B10 顺序与归档。[C22][C06][C26][C27] |
| 停步 | 部署请求、原始拒绝、包装器及本机字面量诊断。[C36][C08][C37][C32] |
| 工具 | 打包器、字面量核对器、会话扫描。[C38][C33][C39] |

[会话扫描原件](records/CL807_S1_CODEX_SCAN_RAW.txt)自第 7,405 行收到补充 01 至第 7,691 行，覆盖 29 次父层调用。两处删除关键字命中来自候选 V 分片取证后删除临时件的代码文字。进程信号命中数为零，编辑和重定向来自本机候选代码及核对记录。扫描截点后的输出为本机停步报告与提交检查回执。[C40][C39][C41][C42]

```claims
C01 | sha | cl807_wayformer_noise_production/DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 143778a5fafe028377aaa36e15b9494dffb70c3f5a6f35d28684c12e6513c2c0
C02 | sha | cl807_wayformer_noise_production/SUPPLEMENT_01_CL807_r4_DATA_VOLUME.md | 3deaf073ccec6ff6985a6e5f265815269c1157849b69982dfe7f7706ecbae3a3
C03 | sha | cl807_wayformer_noise_production/CLAIMS_SUPPLEMENT_01_CL807_r4_DATA_VOLUME.txt | 01cce742b09b457449e43bd56b10c47fae40149fca864117c29240d91e95aa5e
C04 | line | cl807_wayformer_noise_production/SUPPLEMENT_01_CL807_r4_DATA_VOLUME.md | 15 | contains "DATA 与 WORK 都放在"
C05 | line | cl807_wayformer_noise_production/SUPPLEMENT_01_CL807_r4_DATA_VOLUME.md | 16 | contains "每个分片提交前"
C06 | sha | cl807_wayformer_noise_production/records/package_r4_a01/WAVE.json | 7f386439d2a860f411686b9c66eca46e391aab066d387a40ed069bb4e146edb1
C07 | sha | cl807_wayformer_noise_production/records/CL807_PACKAGE_RAW.txt | 58fd8238712533225cdad6550b66e92af285e8556ec798bb8e637f43feef9aad
C08 | output | cl807_wayformer_noise_production/records/CL807_DEPLOY_142_RAW.txt | regex ^REFUSED: denied word$ | exactly 1
C09 | exec | cl807_wayformer_noise_production/code/cl807_frozen.py | 8c117da7112aa53bcbf3a0bd423e0b6940f74932e6b4d70f0a6a90d5ac5d27ca
C10 | exec | cl807_wayformer_noise_production/code/cl807_selector.py | 1e62b5511a3a83316c0495e4b63b37f1e36542f7c365a054d5f98aa85005e779
C11 | sha | cl286_noise_controls_execution/stageB/code/cl286_forward.py | 713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2
C12 | exec | cl807_wayformer_noise_production/code/cl807_forward.py | 2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d
C13 | exec | cl807_wayformer_noise_production/code/cl807_artifacts.py | c73aaa4f75ba9afbee505a574c73f73cf2da162a734e8d1dfddf7e3719f9000e
C14 | sha | cl788_wayformer_ledger_stage_b/records/s20261006_formal_first_readback/formal_header.json | 147e91e16a8f9c088a6388e3d7c236513ba743dfbffdc497620aa2707d294d7b
C15 | exec | cl807_wayformer_noise_production/code/cl807_gates.py | 0ae12f788d8f9d0d5065a931a978a11fa32466948808d36ddf09bc1e761db0e4
C16 | exec | cl807_wayformer_noise_production/code/cl807_reference.py | e3bc5b58c3c0bb99ce42671d7865f7152803dc81fcae709babc5d51a4e8d4368
C17 | exec | cl807_wayformer_noise_production/code/cl807_gpu.py | 95040b976ce95334e4af002abbb6440702356816bb4bcb5a4a8dfd5a8e0923e1
C18 | exec | cl807_wayformer_noise_production/code/run_cl807.py | 1d3daf719b049ca00a2ce4dfeab642dca78d9d352cfec52b8e2d24a4a360c057
C19 | exec | cl807_wayformer_noise_production/code/cl807_gpu_admission.py | 2c11185d75f614c75baf27c9677149b8be6102068d242529fb684442b6b19a7b
C20 | sha | cl807_wayformer_noise_production/ACCEPTANCE_PLAN_CL807_R4_20261130.md | dfa75e94702b5fd2dd1f7e218807bb13488633b0d07e30aa6bd4fcb9abe4f09d
C21 | sha | cl807_wayformer_noise_production/CLAIMS_ACCEPTANCE_PLAN_CL807_R4_20261130.txt | 07b323d718fe1e2c41d6b948a0d8da2c97b6123731236dca6923c2c33c424519
C22 | sha | cl807_wayformer_noise_production/records/CL807_FIXTURE_V1_RAW.txt | 1d35cb8999a69913ce43ae076dedbb035a4fc6774b16bb3cf6ce849510a18f75
C23 | output | cl807_wayformer_noise_production/records/CL807_FIXTURE_V1_RAW.txt | regex ^CL807_FIXTURE_REJECT  | exactly 23
C24 | output | cl807_wayformer_noise_production/records/CL807_FIXTURE_V1_RAW.txt | regex ^CL807_FIXTURE_PASS  | exactly 1
C25 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/readback_174/WINDOW_COUNTS.json | ecf98a45cc1835f3000748692dc2054d13296e6387a6223444b68cebb0f222d7
C26 | sha | cl807_wayformer_noise_production/records/package_r4_a01/B10_ORDERS.json | f24504915c7e316937a41d7c9450a6c74de3d9ad0c16acd906c77f45d2ad39d6
C27 | sha | cl807_wayformer_noise_production/records/package_r4_a01/cl807.tar.gz | f964659bc4cb2ce91fcec16e1060edd7de181557df0255a484b7aa5dde02d7a9
C28 | sha | cl807_wayformer_noise_production/records/package_r4_a01/BUNDLE_SHA256.txt | 76833ba60dfcea089346f73f8bd60f182b504f085f0f330d5e54d072f3b33f88
C29 | output | cl807_wayformer_noise_production/records/CL807_DEPLOY_DIAGNOSIS_RAW.txt | regex ^CL807_LOCAL_PACKAGE_READBACK_PASS files=32 sha_rows=29$ | exactly 1
C30 | line | cl471_wayformer_training/remote/ssh142.py | 36 | contains "REFUSED: denied word"
C31 | line | cl471_wayformer_training/remote/ssh142.py | 40 | contains "LOG.mkdir"
C32 | output | cl807_wayformer_noise_production/records/CL807_DEPLOY_DIAGNOSIS_RAW.txt | regex ^CL807_WRAPPER_DIAGNOSTIC .*"executable_text_hits": 0, | exactly 1
C33 | exec | cl807_wayformer_noise_production/records/diagnose_deploy_cl807.py | 921813b2aac45e7e61dfb8f72d0774deb95669c214ca249f3882a935b2f8f66f
C34 | line | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 19 | contains "先查清它为什么拒绝"
C35 | line | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2.md | 48 | contains "提交检查拒收"
C36 | sha | cl807_wayformer_noise_production/records/package_r4_a01/deploy_142.sh | 8cb98ffbedac0a6fd248de0a2f490a74fbf6c63787fc4c3cd24ee5b489d3a634
C37 | sha | cl471_wayformer_training/remote/ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C38 | exec | cl807_wayformer_noise_production/records/package_cl807.py | a5e9442731254f43030bca26617da4171ee13aa631bb1fa1860e91370ee4c1ba
C39 | exec | cl807_wayformer_noise_production/records/scan_cl807_s1.py | f9d384ecc3cff975af1d0053cc68ab99a8c4071e9562281761688dd4ecd9a107
C40 | output | cl807_wayformer_noise_production/records/CL807_S1_CODEX_SCAN_RAW.txt | regex ^User marker line 7405; snapshot through line 7691; tool calls 29$ | exactly 1
C41 | line | cl807_wayformer_noise_production/code/cl807_gpu.py | 116 | contains "record['file']).unlink()"
C42 | line | cl807_wayformer_noise_production/code/cl807_gpu.py | 117 | contains ".unlink()"
```
