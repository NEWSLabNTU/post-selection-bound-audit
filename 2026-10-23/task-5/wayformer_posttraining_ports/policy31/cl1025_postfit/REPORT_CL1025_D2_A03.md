# CL1025 D2-A：获准重演一次的结果 [C01]

Tier 1 - 本机 CPU 替身演练，正式路径未动。[N01]
Action: none

## 范围和第 0 步

前次停报过闸。按负责人确认，只把生成器改用同包 `policy31.labels`，保留 `labels_r4` 读取路径、判据和已封存的旧运行，另建 synthetic_a03。r4 验收计划在执行前过闸。[C01][C02][C03][N01]

## 结果

- 31 槽合成特征和替身标签已生成。三颗、25 窗、5 车日走完 D2 日级计算并写出日表；比较件 16 项均通过。这是 synthetic=True 的正向链路，不是完整验收。[C04][C05][C06][N01]
- D-5 的重复输出确实被入口拒绝，系统返回 WinError 183。演练脚本把 Windows 转义过的路径文本与未转义的路径比较，误判了拒绝。脚本总退出码为 1，未跑到后续变异和第 2 步；D2-A 不能交 PASS。不再重演，不改验收判据。[C04][C07][N01]
- D2-B 输入草单沿用上一次停报，未开启真实标签；未读取生产拟合输出、正式打分或留出，没有 SSH 或占卡。乙、丙、丁没有宣告完成。[C01][C04][N01]

## 前提和范围

本轮只读前次报告与回执、绑定包和合成输出；仅在本任务新代的脚本、验收计划、合成根与原始输出写入。未删除、覆盖既有生产文件或修改已冻结计算。合成日表和比较件保留在 synthetic_a03/d2_good；未读范围为全部生产数据、标签与正式 fits 内容。[C01][C02][C05][C06][N01]

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1025_D2_A_STOP_r2.md | 8a2ed8a8810628c26f23795c2cd7253d163698829ac366a219bccb4075f74871
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\rehearse_d2_r3.py | 5d74d39208efe9c1194fa37ebfb922a1c1bfeb757b3c5380df9b1d8c13d17f4a
C03 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CLAIMS_ACCEPTANCE_D2_A_r4.txt | regex ^RESULT: PASS$ | exactly 1
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\D2_A03_OUTPUT.txt | a2b61a4bd0621a82831784eae93b5edde21f845331532cf855473263477bc0d4
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\synthetic_a03\d2_good\compare.json | df01392603052e7242c812a054a901ee68f8fe37461b8c9294e1e3173ac841cf
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\synthetic_a03\d2_good\day_table.csv | dd1de1dfbdc4ea0d9a4d55fb5f0897a3d922f05fcd9149aa9de9d1265a0f26f5
C07 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\D2_A03_OUTPUT.txt | 21 | contains "FileExistsError: [WinError 183]"
N01 | nocode | Disposition and task scope; not experimental or production approval.
```

