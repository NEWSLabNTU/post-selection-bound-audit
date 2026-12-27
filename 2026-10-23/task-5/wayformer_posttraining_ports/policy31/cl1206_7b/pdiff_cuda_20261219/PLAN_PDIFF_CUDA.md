# 验收计划：Wayformer nuPlan 盲终拟合 P_diff 改 cuda:0 的备包
Tier 1 - 错了会让真实拟合绑到错误的设备设置；在真实启动前重出文件即可恢复。
Action: read-only

派单 `5f75284c…` [C01]。本计划只覆盖 PC 上的备包、241 的只读核实和替身演练的写法。替身演练等审查方按摘要批准后才运行 [N01]。

## 先说明两件事

1. 派单点名的三份绑定在 `fit241` [C02][C03][C04]。此后这条线又出过两版：已放到 241 的一版 [C05]，以及 CL1308 申请使用的 `wf1302b` 候选版 [C06][C07]。所以生成两套草稿：A 套以派单点名的三份为底，B 套以候选版为底。B 套没有现成的绑定文件，先按候选件拼出一份 cpu 对照，再改设备 [N02]。
2. `cl449/realbind.py` 写死了整份绑定内容，运行环境也在里面 [C08]。改设备时这个文件必须跟着改，它在绑定 `code` 表里的摘要也随之改变。因此每份绑定允许变的键是三个设备字段加这一个派生摘要，其余任何键变了都算不通过 [N02]。

## 验收表

| 编号 | 性质 | 脚本 | 期望值与出处 | 该过的例子 | 该不过的例子 |
|---|---|---|---|---|---|
| P1 | 新旧绑定逐键比，只有设备相关字段不同 [N02] | `check_pair.py` [C09] | 每份绑定的差异键为 `runtime/device`、`runtime/device_name`、`runtime/cuda_visible_devices`、`code/cl449/realbind.py`；`realbind.py` 内部每颗只差前三个键；派单第 2 节第 1 条 [C01] | 生成的六份草稿 | 线程数 4 改 8；一个输入摘要改一位 |
| P2 | 设备相关字段与 AutoBot 正式绑定逐字相同 [N02] | 同上 [C09] | 三份 AutoBot 已签绑定的 `runtime` 整段 [C10][C11][C12] | 六份草稿 | `cuda:1`；删去 cublas 设置 |
| P3 | 启动器拒绝 cpu 绑定，只认新设备 [N02] | 同上 [C09] | 新启动器对新绑定放行，对旧 cpu 绑定拒绝；派单第 3 节 [C01] | 新绑定；另用旧启动器配旧绑定作对照，证明检查能给出放行 | 旧 cpu 绑定；`cuda:1`；缺 cublas；卡号 1 |
| P4 | 替身在 cuda:0 上同一绑定启动两次，封存交接物逐字节相同 [N01] | `rehearsal/series.py` [C13]、`rehearsal/compare.py` [C14] | 两份公开回执的 `handoff_sha256` 相同，两份交接物字节相同；派单第 3 节 [C01] | PC 上两份相同的虚构交接物 | 末字节改一位 |
| P5 | 第 2 段的替身输出与原 CPU 替身逐字节相同 [N01] | `rehearsal/compare.py` [C14] | 所有不以 `pdiff.` 开头的封存字段与 CL1273 的 06 替身逐字节相同；派单第 3 节 [C01][C15] | 只换 P_diff 网络的虚构交接物 | `n6.tau`、`s.beta`、`cand_s.U_mm` 各改一位；少一个字段；换数据类型 |
| S4 | 第 4 节的无标签比较 [N01] | `rehearsal/compare.py` [C14] | 只报数，没有门槛：权重最大绝对差；五分位成员不同的窗数；前 10%、20%、50% 集合不同的窗数 [N03] | 同一网络给出全零 | 不适用，另写一套算法对同一虚构数据核对计数 |

另加三项，各写明防什么 [N02]：

| 编号 | 性质 | 防什么 | 该不过的例子 |
|---|---|---|---|
| E1 | 比较脚本只开本线三份替身交接物，读完恢复原权限；摘要须等于公开回执 [C14] | 封存目录留在可读状态，或读错文件 | 摘要不符时停下且权限已恢复 |
| E2 | 演练脚本遇到真实标签或 real 模式就停 [C13] | 替身流程误碰真实标签 | `labels.kind` 为 real；`mode` 为 real；cpu 或 `cuda:1` 的运行环境 |
| E3 | 卡 0 剩余显存不足 7,449 MiB 时不启动 [C16] | 与别人的进程抢显存 | 剩余 7,448 MiB |

`rehearsal/test_rehearsal_pc.py` 在 PC 上用虚构数据跑 P4、P5、S4、E1、E2、E3 的上述例子 [C17]。它不碰服务器、标签和研究数据 [N01]。

## S4 的取法

- P_diff 打分与五分位函数从 `apply/actions.py` 逐字取出 [C18]。两边都在 CPU 上打分，输入为同一份开发集无标签特征；特征表摘要须等于交接物里记的摘要 [N03]。
- 取前 10%、20%、50%：分数从高到低，同分按窗口 ID 的 UTF-8 字节序 [C19]；个数为可替换窗数乘百分比后向下取整。登记文本没有规定这三个比例的取整，向下取整是我定的 [N03]。
- “不同的窗数”报两个数：只在一边出现的窗数，以及两边合起来不同的窗数 [N03]。

## 241 只读核实

`probe241_01.sh` [C20]：第一条命令是 `nvidia-smi`；读卡 0 的进程和剩余显存、三颗 AutoBot 的公开回执与放行文件、本线目录的元数据。不进 `private` 和 `sealed`，不开标签、留出和 H5 [N01]。

## 次序

先记本计划的摘要，再依次运行：`probe241_01.sh`；`build_pair.py` [C21]；`check_pair.py`；`rehearsal/test_rehearsal_pc.py`。每次输出原样存入 `records`。脚本不通过就停下看差异，不改核对脚本去迁就 [N01]。

```claims
C01 | sha | T5\cl_mainline_wf_nuplan_pdiff_device_20261219\DISPATCH_WF_NUPLAN_BLINDFIT_PDIFF_CUDA_PREP_20261219.md | 5f75284c1bf2d323e9f71e22bf768626aefb452a1af5381d1e32f5861f0bd3b2
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261006.json | 1b6c94b946bd3d4dca8c6778cc99cea77307d8d0d6e9c1e84874176d0b2c5885
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261007.json | 564eb44ef6a63c6dd992a5153e1111f436d0ca3c37000b0afc1407b530e42e96
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261008.json | ab8a2aae36134db0ca52f9457b4a469e4202cf62f8620b7abdd8b9faa86e9338
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\20261006.json | a94915972f50fcebf7bfc64a605ded7ce1a45c1aa17e5b9b3088087bb9ecc85f
C06 | sha | T5\cl1302_keyan10_preparation\site\b\launch241.py | 53bf07b77d97fe5b47f9bdc7aeb76cbcfdb73a3d52f9806b445288e5b7d96329
C07 | sha | T5\cl1307_keyan10\nuplan\RECHECK.tsv | 4ab83041fad58bf6d93eeab66544a5d857f00bc0226c5429444b32ef2a54c97c
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\realbind.py | 6a1555a5d543e31b6532949d2f4a8ff2e7b85ed603bf9e6fedb63e7de8b1667f
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\check_pair.py | 6522889d2873c020b0b418ea36e3498d166dcb2d093cfc23dd28f124d57e5fc0
C10 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261006.json | 531d979e3bd1db1237e79e8848a20e32d92047a7c80892a423b2a2e5f0c0cf41
C11 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261007.json | 491c64b7bec57b2ee2738d686bdc6ece71544fa0b3d58ebfc06f43b1735c1bc0
C12 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261008.json | 1dba6297a08bbdf20d8c292bb363e640a3a8b6359c2a8e8c7f01dcd960a145ca
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\rehearsal\series.py | 53d8b7225f732447d11c7d0f63db7a2eb6593a177ef5a0386d661b271f693159
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\rehearsal\compare.py | 69cf5add2f5bd6ce04aae9ddfb20ea9c7c36510bec59bdfe4aff558cb1082359
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\PUBLIC_20261006.json | 1bfafeca026ca61cd6c7e7d903241f26563db8675379fb96f683edcad7818c5f
C16 | line | T5\cl977_heldout7b_blindfit_w0_w2\W5_MARGIN_FROM_W1.txt | 13 | contains "threshold_free_mib=7449"
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\rehearsal\test_rehearsal_pc.py | e23e4c0c5493907820a8a125e1afac860c0cf2a8885ca08c8b146a2d18dc87d4
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\apply\actions.py | 6508c241e17ee653b075fc59e12d2042260ffe1d332ae12757aae3a280657e68
C19 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 139 | contains "同分按窗口 ID 的 UTF-8 字节序"
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\probe241_01.sh | 701f775946107d98f8dd20f108ee52583b4abcb92b8e855f2c4eabf36db69edf
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\build_pair.py | 5a85fd8e084f74ecca1e8ed4c472470902cc07827e2525dd4f227c7504d77a5d
N01 | nocode | 执行范围、次序与停点
N02 | nocode | 执行会话写的性质说明与两套草稿的安排
N03 | nocode | 第 4 节各计数的取法，由执行会话写定
```
