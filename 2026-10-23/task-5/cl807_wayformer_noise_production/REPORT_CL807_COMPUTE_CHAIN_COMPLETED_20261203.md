# CL807 当前计算链完成核对

Tier 2 - 若把计算链完成误写为生产放行，将越过派发范围；本记录区分运行终态、门回执与仍需交付的材料。
Action: none

台北时间 21:45:50 只读核对：本次接续链总退出码为 0，zero、rehearsal、access 三阶段退出码均为 0，三阶段完成标记齐全。[C01]

已完成六份正幅演练及一次已提交份额续跑。续跑复用了四个窗口。预测文件清单共 64 个文件，清单摘要记录在原始输出中。[C01]

演练和生产范围的 R、V、B10、RANK 八份回执状态均为 pass。生产 R/V 覆盖 2,915 窗；生产 B10 有 12,800 个有信息置换，演练有 515 个；生产名次检查覆盖 2,915 个原生、75,574 个删除和 2,484,681 个替换动作，合计 2,563,170 个动作。[C01]

本次 nvidia-smi 计算进程查询没有 GPU0 上的本作业进程，原 GPU1 作业仍在。[C01]

这里完成的是已启动的无标签门与演练计算链。全量成本估算、差异表和启动前材料的最终汇总交付尚未在本记录中验收；第七闸的其余分析子项也不据此宣称通过。三颗全量正幅生产没有由此获得启动放行。[C02]

闭合前提为本次服务器原始终态、八份门回执和演练清单摘要，工具为原只读检查器。未执行新的计算任务，未打开后续标签或真值；本记录未对 B10 明细和 64 个文件逐个作新的独立复核。[C01][C03]

```claims
C01 | sha | cl807_wayformer_noise_production/records/CL807_POSTZERO_STATUS_05_20261203_RAW.txt | a5d4737834b9bdd08f700d6dc72163182bc1e1262123f92a48964837c7dc6c2e
C02 | sha | cl807_wayformer_noise_production/DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 143778a5fafe028377aaa36e15b9494dffb70c3f5a6f35d28684c12e6513c2c0
C03 | exec | cl807_wayformer_noise_production/records/read_cl807_postzero_compact_r2_142.sh | c3914a4b0963851b70f6f68485e4e683e7fdaa11dd6a50df3f93c455aab0e11f
```
