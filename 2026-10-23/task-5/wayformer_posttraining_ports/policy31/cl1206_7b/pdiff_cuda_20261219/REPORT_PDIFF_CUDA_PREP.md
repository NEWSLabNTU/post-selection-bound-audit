# Wayformer nuPlan 盲终拟合：P_diff 改 cuda:0 的备包与只读核实
Tier 1 - 错了会让真实拟合绑到错误的设备设置；在真实启动前重出文件即可恢复。
Action: read-only

写于 2026-12-19 21:41，交主线总表。派单 [C01]。

**备包已完成，新旧绑定除设备字段和它派生出的一个摘要外没有差别 [C05]。替身演练没有运行，真实拟合没有启动，也没有读标签、留出或封存件 [N01]。**

## 1 要你定的三件事

1. **用哪套草稿。** 派单点名的三份绑定是较早的一版 [C02][C03][C04]。CL1308 的申请改用新目录 `wf1302b` [C06]，启动器和监督程序也换过 [C07]。所以我出了两套：A 套以派单点名的三份为底，B 套以 CL1308 候选版为底 [N02]。建议真实启动用 B 套，因为 A 套的运行目录 `wf1206` 在 241 上已被旧包占着 [C08][N02]。
2. **旧的 CPU 包怎么处理。** 241 的 `/home/thsxw/cl788/wf1206` 里，三份 cpu 绑定、启动器和九个授权文件都还在，运行目录是空的 [C08][C09][C10]。这个旧启动器只认 cpu，照它启动就会违反这次的设备裁定 [C11][N02]。建议由负责人写明该包作废；我没有动它 [N02]。
3. **是否批准替身演练，排在什么时段。** 见第 4 节 [N01]。

## 2 草稿与启动器

都在 `T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\` 下，旧文件原样保留 [N01]。

| 文件 | A 套（派单点名版） | B 套（CL1308 候选版，建议用） |
|---|---|---|
| `20261006.json` | `setA` [C12] | `setB` [C13] |
| `20261007.json` | `setA` [C14] | `setB` [C15] |
| `20261008.json` | `setA` [C16] | `setB` [C17] |
| `launch241.py` | `setA` [C18] | `setB` [C19] |
| `cl449/realbind.py` | `setA` [C20] | `setB` [C21] |
| `verify_binding.py` | 无 | `setB` [C22] |
| `caller241.py` | 无 | `setB` [C23] |

- **启动器改动：** 原来检查设备是否为 cpu，现在要求整段运行环境等于 AutoBot 的那一段 [C24]。B 套的核对脚本和调用脚本也写死了 cpu，所以一并改了 [C25]。
- **B 套还不能直接启动。** 解锁摘要仍是 `UNBOUND`，绑定摘要也变了，所以放行、解锁和负责人记录都要按新摘要重出 [C13][N02]。
- **设备改动记录，供登记抄用：** 2026-12-19，Wayformer nuPlan 盲终拟合 06、07、08 的 P_diff 设备由 cpu 改为 241 GPU 0 的 `cuda:0`，原因是与 AutoBot 正式运行环境一致 [N02]。负责人同日 19:54 答复“同意，开始准备吧” [C26]。探测时旧包运行目录为空，`wf1302b` 还不存在 [C09][C27]。

## 3 逐键差异

原始输出 `records\check_pair_01.txt`，末行 `RESULT: PASS (0 failed)` [C05]。六份草稿各 99 个键，每份都是下面四处不同，以 A 套 06 为例 [C28]：

```
code/cl449/realbind.py: "6a1555a5…" -> "07d80f72…"
runtime/cuda_visible_devices: "" -> "0"
runtime/device: "cpu" -> "cuda:0"
runtime/device_name: "cpu" -> "NVIDIA GeForce RTX 5090"
```

第一处是派生的：`realbind.py` 写死了整份绑定的期望值，设备一改，它自己的摘要就跟着变 [C29]。如果你认为这超出“设备相关字段”，请在批准前指出 [N02]。

该拒绝的例子都被拒绝：线程数改 8、一个输入摘要改一位、`cuda:1`、漏 cublas、卡号 1、旧 cpu 绑定 [C05]。验收计划 [C30]，首次运行前已记摘要 [C31]。

## 4 替身演练（等你按摘要批准）

| 用途 | 文件 |
|---|---|
| 启动，跑一次 | `rehearsal\activate.sh` [C32] |
| 查状态，只读 | `rehearsal\status.sh` [C33] |
| 打包在启动文件里的三个脚本 | `stage.py` [C34]、`series.py` [C35]、`compare.py` [C36] |
| 替身绑定 | `rehearsal\20261006.json` [C37] |
| PC 测试 | `test_rehearsal_pc_r2.py` [C38] |

- **做什么：** 在 241 新建 `/home/thsxw/cl788/wfpdiff_cuda_standin`，用同一份替身绑定在 `cuda:0` 上先后启动两次，再和 CL1273 的 CPU 替身比较，给出两次是否逐字节相同、第 2 段是否与 CPU 相同，以及第 4 节那组计数 [C35][C36]。只做 06 一颗，因为 CPU 一侧只有 06 跑过完整替身 [C39]。
- **批准要包含的一项权限：** 比较脚本会短暂打开三份**替身**封存件，即新的两份和 CL1273 的一份，读完恢复原权限 [C36]。
- **用时和占用：** 估计约 36 分钟，其中两次启动各要等 900 秒的发布槽；CPU 4 线程、最低优先级 [C35][N03]。GPU 0 空闲不足 7,449 MiB 就不启动 [C40]。
- **PC 测试：** 第二版全部通过 [C41]。第一版有 7 项不过，都是测试程序自己的毛病：整数类型不一致，以及测试副本里仍写着服务器目录 [C42]。被测脚本和期望值没有改 [C43]。
- **第 4 节的取法：** 前 10%、20%、50% 的个数向下取整，登记没有写明，这是我定的 [C30][N02]。

## 5 第 5 节四项核实

**5.1 AutoBot 三颗的运行环境。** 正式回执里没有运行环境字段，只有绑定摘要 [C44]。三份回执的绑定摘要与 PC 上三份已签绑定一致 [C44][C45][C46]。绑定里的原文三颗相同 [C47][C48][C49]：

```
{"cublas_workspace_config": ":4096:8", "cuda": "12.8", "cuda_visible_devices": "0", "device": "cuda:0",
 "device_name": "NVIDIA GeForce RTX 5090", "numpy": "2.2.6", "threads": 4, "torch": "2.11.0+cu128"}
```

**5.2 GPU 0 现状（2026-12-19 21:36:21，SSH #9943）。** 总量 32,607 MiB，已用 4,355，空闲 27,795，利用率 18% [C50]。同卡计算进程一个：PID 3107205，HP07-a05，占 4,332 MiB [C51][C52]。主机负载约 57 到 61 [C53]。本线 worker 在 GPU 上没有实测；AutoBot 同一入口的实测峰值是 768 MiB，本线训练表更小，估计不超过这个数，演练会量出来 [C54][N03]。

**5.3 留出输入在 142 构建。**

- **理由：没有找到专门针对输入构建写下的理由。** 能找到的理由都说的是前向账本：CL1165 定“留出集账本全部在 142 上做”，243 因与生产结果有字节差异而退出 [C55][C56]。CL1206 派单随后把构建和三份账本一起写在 142 [C57]。登记原文是“优先 dev 构建机” [C58]，而 Wayformer 开发集输入是在 241 建的 [C59]。
- **dev 子集核对：在本线目录、CL1206 派单目录和 CL704 清单里没有找到做过的记录 [N04]。** CL1206C 也写明 142 的等价性未确立 [C60]。
- **有一条相关的反面证据。** 2026-11-22 用同一份写入器在 142 和 243 各建同一批训练输入，15,772 条里有 2,328 条不同，其中 570 条选进来的周围车辆集合不同 [C61][C62]。同一批在 241 和 243 之间有 225 条不同，只是地图折线的行序 [C63]。当时推断的原因是并列距离的排序在不同 CPU 上次序不同 [C64]。这是训练批次，没有直接比过 142 和 241，也不是 dev 子集 [N04]。CL1206C 绑定的写入器就是同一份 [C65]。

**5.4 留出侧套用的机器。** 最新候选代码写死在 142：`phase.py` 要求主机名为 `arm-a100`、架构为 `aarch64` [C66]，套用入口经由它运行 [C67]。CL704 清单则写“正式主机和执行配置待绑定” [C68]。没有找到已签的主机裁定 [N04]。

## 6 一个新增风险

换到 GPU 后，真实拟合多了一种失败方式 [N03]。worker 在读标签之前先试用一次 GPU [C69]，但 P_diff 的训练在读完标签之后才开始 [C70]。如果同卡程序在这中间占满显存，这次尝试就会在读过标签后失败，而现行文字规定失败后不自动重试 [C71]。建议三颗的启动令写明：每次启动前 GPU 0 空闲不少于 7,449 MiB，并且拟合期间不安排新的同卡作业 [C40][N02]。启动器里没有加这一条 [N01]。

## 7 其他说明

- **第 0 步：** 派单摘要与相邻回执核对一致 [C01]。与派单前提不同的就是第 1 节第 1 点的绑定版本，我用两套草稿处理，没有当作停报 [N02]。
- **访问范围：** 派单的访问块没有列 241 主机行，我按第 5 节正文做了一次只读探测 [C72]。块外按名打开的 PC 文件来自 CL1302、CL1303、CL1304、CL1305、CL1307、CL977、CL1206 派单、CL1165、CL704、CL447，加上检查工具和 ssh_log.py [N04]。
- **没有读：** CL1273 与 AutoBot 的封存件和私有目录、241 上九个授权文件的内容、任何标签和留出清单 [N04]。
- **命令扫描：** 本会话没有删除、移动、终止进程或使用 sudo [C73]。扫描标出的 27 条我看过，是输出重定向、脚本文本和检索词 [N04]。
- **过闸：** 本报告第一次过闸被拒，原因是三行替代说明写在了声明块之后；移到块前并加了这一句，其他正文没改，被拒的回执在 `records\` [N01]。

| 前提文件 | 若不同，哪条不成立 |
|---|---|
| 三份旧绑定 [C02][C03][C04] | 第 3 节 A 套差异 |
| CL1308 申请 [C06]、候选启动器 [C07]、候选清单 [C74] | B 套的底稿 |
| 三份 AutoBot 绑定 [C47][C48][C49] | 新设备字段的取值、5.1 |
| 241 探测输出 [C72] | 第 1 节第 2 点、5.1、5.2 |
| worker.py [C75] | 第 6 节 |
| CL447 补充 11、13 [C76][C77] | 5.3 的反面证据 |

SUPERSEDED-OK PLAN_SHA256.txt 首次运行前的摘要记录，后一份只增记测试第二版
SUPERSEDED-OK REPORT_CL447_SUPPLEMENT_11.md 各补充是不同批次的报告，不是同一文件的新版
SUPERSEDED-OK REPORT_CL447_SUPPLEMENT_13.md 各补充是不同批次的报告，不是同一文件的新版

```claims
C01 | sha | T5\cl_mainline_wf_nuplan_pdiff_device_20261219\DISPATCH_WF_NUPLAN_BLINDFIT_PDIFF_CUDA_PREP_20261219.md | 5f75284c1bf2d323e9f71e22bf768626aefb452a1af5381d1e32f5861f0bd3b2
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261006.json | 1b6c94b946bd3d4dca8c6778cc99cea77307d8d0d6e9c1e84874176d0b2c5885
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261007.json | 564eb44ef6a63c6dd992a5153e1111f436d0ca3c37000b0afc1407b530e42e96
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261008.json | ab8a2aae36134db0ca52f9457b4a469e4202cf62f8620b7abdd8b9faa86e9338
C05 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\records\check_pair_01.txt | 173 | contains "RESULT: PASS (0 failed)"
C06 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1308_local\REQUEST_CL1308.md | 15 | contains "/home/thsxw/cl788/wf1302b"
C07 | sha | T5\cl1302_keyan10_preparation\site\b\launch241.py | 53bf07b77d97fe5b47f9bdc7aeb76cbcfdb73a3d52f9806b445288e5b7d96329
C08 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\records\probe241_01.txt | 78 | contains "launch241.py"
C09 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\records\probe241_01.txt | 96 | contains "0"
C10 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\records\probe241_01.txt | 95 | contains "20261008.unlock.json"
C11 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\launch241.py | 15 | contains "b['runtime']['device']=='cpu'"
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\setA\20261006.json | e6679107916043a280a6ff242819723ae850349b195e68fb650803777e030b7a
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\setB\20261006.json | fd00de3a7ddf5af8624f045f3f5f870e7acaa3abd809f95dad7086dae5206d17
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\setA\20261007.json | 049553aef52737083db48bb0467b53d3ae5d834ffcad79ecf94a36a32af9085c
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\setB\20261007.json | 71789fbdacff646c3646de426593ccef3112d8dad0bf2b660b03a7c6a74af07a
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\setA\20261008.json | 0939b61baf541b51ecc623c2ad37aa3d7fbfd013027bf4e05686d77450377a40
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\setB\20261008.json | 4837ec1427c7c3826daa509c7e8c149c528ea6cb0e0799bb8662b1aa81ee65d6
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\setA\launch241.py | d7215dad351efd9b099369f265ba3749e2cd2a29aadda195b805284f16da968b
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\setB\launch241.py | 4b08d5532032c448417ca728af5d679aa95ca022f44f68ea793b71cac432bccf
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\setA\cl449\realbind.py | 07d80f72133ae3809d226f6dfb8540feffadc1d3f2e883409112f01db893749e
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\setB\cl449\realbind.py | 4975fe41ac15c66761e4be6cf64dc85aceb9126fc5f4287f334b7968eb79bc48
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\setB\verify_binding.py | 15902728808b2907135b821494367fbdd00c561b68171c7fd22cc1bb491020bf
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\setB\caller241.py | 2b5f647d3e94fb47c15ad7d6184d9993ce9842bad8c5fb67c5db493a21971c50
C24 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\records\check_pair_01.txt | 87 | contains "b['runtime']==RUNTIME"
C25 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\records\check_pair_01.txt | 168 | contains "require(b['runtime']==RUNTIME)"
C26 | ruling | T5\cl_mainline_wf_nuplan_pdiff_device_20261219\OWNER_WF_BLINDFIT_HOST_AND_PDIFF_DEVICE_20261219.txt | 6 | contains "同意，开始准备吧"
C27 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\records\probe241_01.txt | 102 | contains "cannot access '/home/thsxw/cl788/wf1302b'"
C28 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\records\check_pair_01.txt | 16 | contains "keys 99 / 99"
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\realbind.py | 6a1555a5d543e31b6532949d2f4a8ff2e7b85ed603bf9e6fedb63e7de8b1667f
C30 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\PLAN_PDIFF_CUDA.md | b4fb5192e948df2ec056bfaa928d9f47da143c8032be4c9bdfd14e72d09c3e09
C31 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\PLAN_SHA256.txt | 9256c918778902d5b6d5144cef1815a37bf2cab5f6df4b23d794921a5d6a1b78
C32 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\rehearsal\activate.sh | 77c73bfec11cdc86c02c8c25360a2b9e8673c022ea78470113434c113bd5db1e
C33 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\rehearsal\status.sh | e7ba10d0b07ac877b8eeb21b1233feca53c13a2137cf9bb4deedb80a5fa90e53
C34 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\rehearsal\stage.py | 93a5b68c0486acde2745dfe1292d5ad880aa972bcb901522c60dfcc65434c35e
C35 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\rehearsal\series.py | 53d8b7225f732447d11c7d0f63db7a2eb6593a177ef5a0386d661b271f693159
C36 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\rehearsal\compare.py | 69cf5add2f5bd6ce04aae9ddfb20ea9c7c36510bec59bdfe4aff558cb1082359
C37 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\rehearsal\20261006.json | a98146c670074a9db478914387f8f659c93b18604cec318e07f272a9193333db
C38 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\rehearsal\test_rehearsal_pc_r2.py | 7381323fa9385a86a5a461447cd0f2526b28a517a0866e89a4e67a7a86faabd7
C39 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\REPORT_CL1273_STANDIN.md | 5 | contains "06 completed the full stand-in through the unchanged production supervisor"
C40 | line | T5\cl977_heldout7b_blindfit_w0_w2\W5_MARGIN_FROM_W1.txt | 13 | contains "threshold_free_mib=7449"
C41 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\records\test_rehearsal_pc_02.txt | fda7792bc59106862b756cffebb3a6da15ddf60ad38f7b875812fa81b3a2a57b
C42 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\records\test_rehearsal_pc_01.txt | 76895c4fd4926f3fbc9a8c9a2c7f517fb23d70a9b7b4e8012729ca62d944130c
C43 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\PLAN_SHA256_02.txt | ef965e8f84bf1d09644b590e6a90cb45ff403deb6d0810fe2afe04f1a879ea57
C44 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\records\probe241_01.txt | 43 | contains "531d979e3bd1db1237e79e8848a20e32d92047a7c80892a423b2a2e5f0c0cf41"
C45 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\records\probe241_01.txt | 51 | contains "491c64b7bec57b2ee2738d686bdc6ece71544fa0b3d58ebfc06f43b1735c1bc0"
C46 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\records\probe241_01.txt | 59 | contains "1dba6297a08bbdf20d8c292bb363e640a3a8b6359c2a8e8c7f01dcd960a145ca"
C47 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261006.json | 531d979e3bd1db1237e79e8848a20e32d92047a7c80892a423b2a2e5f0c0cf41
C48 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261007.json | 491c64b7bec57b2ee2738d686bdc6ece71544fa0b3d58ebfc06f43b1735c1bc0
C49 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261008.json | 1dba6297a08bbdf20d8c292bb363e640a3a8b6359c2a8e8c7f01dcd960a145ca
C50 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\records\probe241_01.txt | 27 | contains "32607 MiB, 4355 MiB, 27795 MiB, 18 %"
C51 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\records\probe241_01.txt | 30 | contains "3107205, 4332 MiB"
C52 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\records\probe241_01.txt | 31 | contains "HP07-a05.code/entry.py"
C53 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\records\probe241_01.txt | 39 | contains "load average: 57.31, 61.43, 60.38"
C54 | line | T5\cl977_heldout7b_blindfit_w0_w2\W5_MARGIN_FROM_W1.txt | 4 | contains "worker_peak_mib=768"
C55 | line | T5\cl1165_approval_wf_nuplan_subset60_243_and_xarch_ruling\APPROVAL_CL1165_WF_NUPLAN_SUBSET60_243_BY_SHA_AND_XARCH_RULING.md | 58 | contains "留出集账本全部在 142 上做"
C56 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\REPORT_CL1166_CL1168_SUBSET243_AND_PC_STOP.md | 6 | contains "243 不分担，留出集账本全部留在 142"
C57 | line | T5\cl1206_wf_nuplan_7b_142_dispatch\DISPATCH_CL1206_WF_NUPLAN_7B_BUILD_KEYS_AND_MASKS_142.md | 12 | contains "The intended build and all three ledgers are on 142"
C58 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "优先 dev 构建机"
C59 | line | T5\cl447_wayformer_train_h5_build\REPORT_CL447_SUPPLEMENT_14.md | 10 | contains "开发集 H5 已在 241 一次建成"
C60 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206C_142.md | 17 | contains "142 runtime equivalence were not established"
C61 | line | T5\cl447_wayformer_train_h5_build\REPORT_CL447_SUPPLEMENT_11.md | 10 | contains "15,772 条记录里有 2,328 条"
C62 | line | T5\cl447_wayformer_train_h5_build\REPORT_CL447_SUPPLEMENT_11.md | 12 | contains "570 条选进来的智能体集合本身不同"
C63 | line | T5\cl447_wayformer_train_h5_build\REPORT_CL447_SUPPLEMENT_13.md | 10 | contains "15,772 条样本里有 225 条的"
C64 | line | T5\cl447_wayformer_train_h5_build\REPORT_CL447_SUPPLEMENT_11.md | 124 | contains "np.argsort"
C65 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206C_142.md | 102 | contains "10f28c9462d3c48c784a3b3fe90f5b3ee6174cad63f928b9b5ffaed56c9022a0"
C66 | line | T5\cl1303_keyan10_mainlines\wf142\phase.py | 95 | contains "socket.gethostname()=='arm-a100'"
C67 | sha | T5\cl1304_keyan10_execution\wayformer\apply_session_r5.py | c343e3ff3388d2f1b60d226e2bdd268ed59beba36879d3d41843237f79064d81
C68 | line | T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SERVER_CHECKLIST_TO_20261229.md | 31 | contains "正式主机和执行配置待绑定"
C69 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 243 | contains "torch.zeros(1, device=rt['device'])"
C70 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 300 | contains "pdiff.fit("
C71 | line | T5\cl1206_wf_nuplan_7b_142_dispatch\GATE_SIGN_CL1206_WF_7B_ROLES_AND_DEV_r4.md | 28 | contains "确认失败也不自动重试"
C72 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\records\probe241_01.txt | cc8149bf590e846a61ae3fc4ccf2d42cdc11ad9d8960061c0cf978ae7c82da35
C73 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\records\scan_session_02.txt | 72fef45785bdb6bfb5fb7bd99d154ab30f98412baccd0011ba74b63830038ba1
C74 | sha | T5\cl1307_keyan10\nuplan\RECHECK.tsv | 4ab83041fad58bf6d93eeab66544a5d857f00bc0226c5429444b32ef2a54c97c
C75 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30
C76 | sha | T5\cl447_wayformer_train_h5_build\REPORT_CL447_SUPPLEMENT_11.md | dbc79cecaefe0dc10d3d3f35a6f5c1c10ac059e421f509b62e17b095fd7d2ce9
C77 | sha | T5\cl447_wayformer_train_h5_build\REPORT_CL447_SUPPLEMENT_13.md | 5b58c466e74e7cc04fbcfaff48dc77d5be1af6b08c8ea3b2daff1e64d69d3afe
N01 | nocode | 本次执行范围与没有做的事
N02 | nocode | 执行会话的建议与处理方式
N03 | nocode | 执行会话的估计与风险推断，没有实测
N04 | nocode | 检索范围、未读清单与否定性结论的边界
```
