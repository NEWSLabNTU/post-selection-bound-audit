# CL1025 第 5 节：L 切点常数扫描

Tier 1
Action: read-only

## 结果

这次盲终拟合移植包共扫描 **47 个文件，独立的 ASCII 数值字面量 26/52 命中 0 处**。逐文件路径、字节数和 SHA-256 见原始记录。范围是 blindfit_wf_a01 的全部文件，不限扩展名：包括运行代码、移入的依赖、替身和测量脚本、文件清单。压缩外壳及远端运行产物不是额外移植源码，不重复计算。[C01][C02][C03][C04]

这不是对未来套用入口的验收。CL965 底本仍有 26/52；Wayformer 登记为 19/44，开发档计数 655/636/624。本节没有改切点，没有移植套用入口，也没有读取任何真值或留出。[C01][C05][C06][C07]

## 验收计划、前提与操作范围

- 正则排除数字或标识符内的子串；逐文件按字节逐行扫描；计划是只列命中，不以零为通过阈值。运行前已记录脚本 SHA-256；原始输出由同一条本机命令保存。[C02][C03]
- 派发是范围前提，待扫包由第 4 节移植结束时产出，原始扫描记录支撑文件数和命中数。CL965 原入口和 L 登记只用于区分不在本次移植包里的套用工作。[C01][C03][C05][C06][C07]
- 本节操作：读取移植包装文件，新增扫描脚本、输出与本报告；未删除、未移动、未覆盖既有文件，未连接服务器。

```claims
C01 | sha | T5\cl1025_wf_nuplan_postfit_three_segments\DISPATCH_CL1025_WF_NUPLAN_POSTFIT_THREE_SEGMENTS_r3.md | 577b4dafa1c35afbce2eb15d574a911110282874213884499750a79d3dfc90f8
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\scan_cl1025_l_cut_hits.py | 8b02c56ebbaee1a12106eb061abd9bacf0ab1b6510ff10cefc2ca33e86ed7f12
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\CL1025_L_CUT_SCAN_A01.txt | 805fd708b8bafe23c4200ce2fd1cbb6a92201048f5c8189b4a5c6b534282e8b1
C04 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\CL1025_L_CUT_SCAN_A01.txt | regex ^HITS 0$ | exactly 1
C05 | line | T5\cl965_heldout7b_apply_entry\exec\actions.py | 91 | contains "np.searchsorted([26, 52], excess"
C06 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\l_contract.py | 2 | contains "CUTS=(19, 44)"
C07 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\l_contract.py | 3 | contains "COUNTS=(655, 636, 624)"
```
