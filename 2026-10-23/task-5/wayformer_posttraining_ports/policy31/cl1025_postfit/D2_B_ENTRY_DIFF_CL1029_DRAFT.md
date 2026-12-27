# CL1029 D2-B 入口差异草案（不可执行） [C01]
Tier 1 - 只列差异，不运行。[N01]
Action: none

对照 A 版 d2_dayseries.py 的行号，B 的拟议变更只在入口，不提供可执行 B 文件。[C01][C02][N01]
- 第 50、57–59 行：合成根准备替换为另行放行的 B 专用读取、输出和预留绑定。先验证阶段、负责人签字、配置和路径摘要、原访问记录的只读快照及预留字节；不得沿用 CL1019 的拟合授权。保留拒绝已存在的输出目录。[C02][C03][C04]
- 第 58、109 行：只用新批准且摘要锁定的显式解锁。从现有动作校验通过之后，仍用唯一 open_label_table 读出真实表，其既有表头和切片校验不变。无权限不进入，不允许环境变量作为回退。[C02][C04][C05]
- 第 65–108、110 以后：不改 Δ、动作身份、日级聚合、比较和 F1。B 的参考点必须来自另行核验的正式 own 点值；不得用 A 的替身参考或假定生产 P7 已带日级值。[C02][C06]
未读真实分数、标签头或数组，未执行草案。[N01]

```claims
C01 | sha | T5\cl1029_wf_nuplan_d2a_stop_ruling\RULING_CL1029_WF_NUPLAN_D2A_A03_STOP.md | 835abb384e5e0b341faf93a15db7878a77b459bb1da47c44579df0fb6d774695
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_dayseries.py | 3fe15465844e607280484c9a1c412cd46984a333a8cdc69d30c0c404812d96ea
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\wf_rehearsal_input.py | 152703d263c05a2ed337b7eee2a22cd6364eb486be309ccef940b12e684708f5
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\bound_launch_r4.py | d2798784bc6d3e3ea8eab9e85f2c305824b1ab10ce35df042877b195f780cf66
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\labels_r4.py | e0e2a60345a9d0ffc332d466ad117d8cf0039a1b48fd0ede6e87aae633add9be
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1025_D2_A_STOP_r2.md | 8a2ed8a8810628c26f23795c2cd7253d163698829ac366a219bccb4075f74871
N01 | nocode | 草案不构成代码或权限。
```
