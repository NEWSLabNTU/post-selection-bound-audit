# CL1029 D2-A 本机 CPU 替身交付 [C01]
Tier 1 - 仅本机合成演练。[C01][N01]
Action: none

**D2-A 通过，退出码 0。** 三颗、25 窗、5 车日，16 项对账全过。A03 与 A04 的日表、比较件摘要一致。D-5 验明 FileExistsError / EEXIST 指向同一已存在目录；D-2 拒绝错误 Δ 摘要，D-3 拒绝外部路径，D-4 单槽破坏以 rc 4 停，D-1 重复车日权重以 rc 3 停且没有日表，D-6 自检通过，F1 退出 0。F1 保留合成繁体层名，未覆盖简体“城市未知组”分支，不推断生产折表。[C06][C08][C09][C10][C07][N01]

- A01 原始输出第 2–12 行：缺 score_store，在生成前停；A02 只补同包文件并换新合成根，差异附后。[C03][C11]
- A02 原始输出第 4–11 行：特征构造通过，生成器相对导入失败；A03 改用同包顶层合成生成器并换根，读取实现保持不变。[C04][C12]
- A03 原始输出第 13、18、21 行：入口拒绝成功，演练脚本误比 Windows 错误文本；A04 只改 D-5 的异常路径判读并换根。r5 计划运行前过闸，仅更新脚本名和摘要。[C05][C13][C02][C14]
- A01–A04 保留。没有修改七个被测文件，没有 SSH、占卡或读真实打分和开发/留出标签。B 段只交不可执行的差异草案，未运行。[C01][C06][N01]

```claims
C01 | sha | T5\cl1029_wf_nuplan_d2a_stop_ruling\RULING_CL1029_WF_NUPLAN_D2A_A03_STOP.md | 835abb384e5e0b341faf93a15db7878a77b459bb1da47c44579df0fb6d774695
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\ACCEPTANCE_D2_A_r5.md | 098ef5d0380580cc87db72afef23d4ad044ab00a57e93f9489627a8ca52f8242
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\D2_A01_OUTPUT.txt | 9972d1647df8c7fe31e2a63716796e96f4494ed1f7dc09e92244fe85794ffa6d
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\D2_A02_OUTPUT.txt | e5eb9efa04a94302f0334af541555201412a2f263bb834aee32c6f477dd9301b
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\D2_A03_OUTPUT.txt | a2b61a4bd0621a82831784eae93b5edde21f845331532cf855473263477bc0d4
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\D2_A04_OUTPUT.txt | fde32a2e3c5d880959bf7a49ba28f2b71389fe7def22ffe5f01f07168ae379a0
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\synthetic_a04\f1\f1_results.json | 7d3067ed870c4fb2e3a9c76486006798823a56c27e244e1b2338e8c3179900c6
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\synthetic_a04\d2_good\compare.json | df01392603052e7242c812a054a901ee68f8fe37461b8c9294e1e3173ac841cf
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\synthetic_a04\d2_good\day_table.csv | dd1de1dfbdc4ea0d9a4d55fb5f0897a3d922f05fcd9149aa9de9d1265a0f26f5
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\synthetic_a04\D6.txt | eb178b807f024ba8f9ce74c923c3c4fc983d0248f6c93d253477d8b3d89804a7
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\D2_A01_TO_A02.diff | 027f86a46c4a6b3d239ffadf83de39c987b93b53fd61356f2282e5acddc0eefc
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\D2_A02_TO_A03.diff | db5d29f5a9c7f1589be2040cd70ad300eea1faa3609402408ff15fd461465dcd
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\D2_A03_TO_A04.diff | 416c9bcb6b45501b3f487581ba27d4a228e7191c97e9de649dc37c9290c2ebb8
C14 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CLAIMS_ACCEPTANCE_D2_A_r5.txt | regex ^RESULT: PASS$ | exactly 1
N01 | nocode | 范围与结果边界。
```
