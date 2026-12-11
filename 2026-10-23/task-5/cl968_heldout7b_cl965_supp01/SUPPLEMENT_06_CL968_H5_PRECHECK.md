# 补充 06（CL968 前提）：固定哈希种子、用复制出来的地图，把同一批 55 个锚点再转两遍，看字节能否重现

Tier 1 - 只在 243 的 `cl968_rehearsal/` 里写，可重做；写错的代价是 7b 第 9 项绑定了一个再造不出同一份留出场景的环境；恢复途径是按记录重跑。本件不放行任何留出输入。[N01]
Action: run
写于 2026-12-05 19:21，会话「留出线7b」。收件方：交付了 `T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP05.md` 的会话「留出H5前提」[C01]。补充 05 已验收，把关记录见 [C02]。本件补充派发与补充 01 至 05 [C03][C04]，其余不变。[N01]

## 0 为什么做

补充 05 的 55 个锚点字段全同、字节不同，差在字典键的插入顺序 [C05][C06]。你推断原因是每个进程的哈希随机，这一条还没验证。另外，原地读共用地图改动了一个版本子目录的时间 [C07]。这一轮同时回答两件事，回答结果直接写进 7b 第 9 项：固定 `PYTHONHASHSEED` 后字节能否重现；复制出来的地图能否给出同样的字段。补充 05 第 1 节第 5 条“不改参数重跑”的禁令，对本件第 1 节解除。[N01]

## 1 要做的

1. 只读复制地图：把 `data/raw/nuplan/maps/extracted/nuplan-maps-v1.0` 整棵树复制到 `cl968_rehearsal/maps/nuplan-maps-v1.0/`，用 `cp -a` 或同等方式，逐文件核对大小与摘要。复制之后，源树各层目录的时间与复制前一致（复制只读源）。[N02]
2. 两遍转换 A、B：同一批 3 段录制、同一个 dbroot（补充 05 解开的那份，不再解包）、同一个入口与环境、同一个驱动 `s05_drive.py`（摘要 36d05ea4，见 [C08]）。`--map-root` 指向第 1 条的副本，两遍都设 `PYTHONHASHSEED=0`，输出分别写 `cl968_rehearsal/out_h0_a/` 与 `out_h0_b/`。其余参数与补充 05 第 12 轮打印的命令行相同 [C09]。两遍串行，`nice -n 19`，只用 CPU，脱离终端，留开始、结束与返回码文件。[N02]
3. 对比，用 `s05_compare.py`（摘要 59bca7f3，见 [C10]）：
   - A 对 B，逐字节；
   - A 对现存 dev 场景，逐字段；
   - A 对补充 05 的 `out/`，逐字段。
   报告每组的计数。A 与 B 字节不同时，用你补充 05 第 13 轮的诊断报出差在哪里。不要为了凑相同去再改参数。[N02]
4. 转换后，重新查一遍源地图树和现存 dev 场景目录各层的时间；X1 那一行照补充 05 的写法执行。[N02]

## 2 验收性质（写进验收计划，摘要在第一次运行前记下）

- P1 两遍都用了种子 0：A、B 两遍各自在运行时打印 `PYTHONHASHSEED`，都等于 0。应失败的情形：其中一遍未设种子 [C11]。[N03]
- P2 地图来自副本：运行时 map_root 解析后在 `cl968_rehearsal/maps/` 之下。应失败的情形：map_root 指向共用地图 [C12]。[N03]
- P3 复制没有改源：源地图树各层目录的时间与文件摘要，复制前后相同。应失败的情形：快照之间改动一个目录的时间 [C13]。[N03]

## 3 约束

1. 写入只在 `/mnt/disk1/thsxw/unitraj_av2_v1/cl968_rehearsal/` 之内；不删除任何东西，包括补充 05 留下的文件。[N04]
2. 不解开任何新成员；不打开切分清单；输出继续经录制名过滤，按服务器端自检的规则 [C03]。[N04]
3. 账本仍用补充 05 的空壳，产物不登记。共用账本问题我另报负责人，不由你处理。[N04]
4. SSH 经包装器 [C14]，先执行 `nvidia-smi` 与 `free -g`；转换期间不占卡。[N04]

交付：报告带声明块并过提交检查，放 `exec_h5pre\`，交付后停下。工程问题在第 3 节约束内自行解决，记进报告；A 与 B 字节是否相同属于结果，照实报告。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同补充 05
```access
READ   | pc  | T5\cl968_heldout7b_cl965_supp01\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\*
READ   | 243 | /mnt/disk1/thsxw
WRITE  | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/cl968_rehearsal
FORBID | 241 | *
FORBID | 142 | *
FORBID | 118 | *
```
```claims
C01 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP05.md | 7bc402d7aad18181e405ece59a3c0a8e5b55366815c2d38d8298310e81657784
C02 | line | T5\cl968_heldout7b_cl965_supp01\GATE_CL968_SUPP05.md | 1 | contains "补充 05 交付"
C03 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL968_H5_PRECHECK.md | eeca5674399e4ea62673f2c488cdad15b843d573044db61884bf293e56466b0a
C04 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_05_CL968_H5_PRECHECK.md | d93a8d6a8f2303eafb173f00d7915fb7415a27126b3fca176c5861e36463dd94
C05 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r12_243_console.txt | 154 | contains "main comparison: {'DIFFERENT_BYTES_SAME_FIELDS': 55}"
C06 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r13_243_console.txt | 73 | contains "order: files affected 55, instances 241"
C07 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r14_243_console.txt | 23 | contains "2026-12-05 19:00:14.952853627 +0800"
C08 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s05_drive.py | 36d05ea454a71ed835cc24d38c715ba5353174a10cc7fa371306aa91b5c0294c
C09 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r12_243_console.txt | 38 | contains "PYTHONPATH=/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet CUDA_VISIBLE_DEVICES="
C10 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s05_compare.py | 59bca7f3df91a4d5f36a71ef494a2148d2f685c502a8d0cf083d81a9013b4c2f
C11 | plan | CL968S06.P1
C12 | plan | CL968S06.P2
C13 | plan | CL968S06.P3
C14 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 本会话的安排、理由与交付要求；不是对代码行为的断言
N02 | nocode | 要做的步骤，由执行方写脚本
N03 | nocode | 验收性质，由执行方的验收计划落实
N04 | nocode | 约束
```
