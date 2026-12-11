# CL812 补充 08 · 生产准备验收计划

Tier 1 - 真实访问前须把生产输入对错和日志续号分别验清。本次合成访问在一次性根目录进行，生产 A1 只组装评估输入。
Action: run [cl812_wayformer_s06_dev_scoring_prelaunch/exec/s08_prepare_241.py]

四行检查均由 `exec/s08_prepare_241.py` 执行，SHA-256 为 `f2c12a84940a23ac7b972d4155e5f9f399948c2a120ac1341fab10b1fa1b9983`。本机原件和独立期望取自 `exec/s08_packet.py` 生成的输入表。计划在 241 首次运行前记录摘要。[C01][C02][C03][C04][C05][C06]

| 属性 | 正例与期望来源 | 单项反例与期望 |
|---|---|---|
| 1 登记文件 | 241 生产副本摘要等于本机 Wayformer 计划 v1.0 原件。依据补充 08 和已绑定计划。[C03][C05] | 对试验副本只改一个字节，向入口所用的 CL131 过门函数传入合成负例参数，预期按登记文件摘要拒绝。[C01][C05] |
| 2 生产 A1 | 生产拆分、完整 20261006 正式账本及其真实缓存走 a1 命令行，评估身份和 795 窗与 CL149 A1 原件相等。[C01][C03][C05] | matched 副本改一字节，沿用原件登记摘要，A1 在生成回执前应报 matched 来源错误。[C01][C05] |
| 3 组映射 | CL447 S14 构建回执及产物清单同时绑定 H5、来历文件和写入器；241 复核构建回执和来历文件摘要。正式窗号和组名各 2,915 个，皆唯一。[C01][C02][C03][C05] | 从生成器输入移除一条必需的来历记录，预期按缺窗拒绝。[C01][C05] |
| 4 日志试编号 | 独立取本机快照索引表及条目标题的最大编号；在同字节的 241 副本上运行合成 F3，新增标题及两条事件均应为最大值加一，旧前缀逐字节核对。[C01][C02][C03][C05] | 在独立副本仅将一个最高标题号提高一，重走相同合成访问，新增标题和事件的编号应再提高一。[C01][C05] |

生产资产写入 241 的 /home/thsxw/cl812_s06_production_01。试编号及所有变更输入只写演练根目录的 s08_trial_01。对共享日志只作快照、计算摘要并核对编号；运行后复查本机原件。[C01][C02][C05]

```claims
C01 | exec | cl812_wayformer_s06_dev_scoring_prelaunch/exec/s08_prepare_241.py | f2c12a84940a23ac7b972d4155e5f9f399948c2a120ac1341fab10b1fa1b9983
C02 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/exec/s08_packet.py | 90f702121dc4c877eb183bff79bbf4fe9630e434d75519215ba5a9eb570dc9a0
C03 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S08_INPUTS.json | a7e35206d16979930a7afb2c1233ccf68b2bd600cd1c33e74fde3ca4f1cfc9d2
C04 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S08_PREPARATION_241.sh | cf1d62a6ab443963c91961b30ad96b73f57d4ecec6047804f2d7bd89906e3618
C05 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/SUPPLEMENT_08_CL812_PRODUCTION_PREPARATION.md | d5ba1d879792885e58ba0d614462458b0f91c51ebc64d085183c0c09b4d2587b
C06 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/GATE_CL812_DELIVERY_S06.md | 87adfb5248a3fbcb3d2121db9c08cb1c2ddfac1aa2586c2f7679f183afd568fd
```
