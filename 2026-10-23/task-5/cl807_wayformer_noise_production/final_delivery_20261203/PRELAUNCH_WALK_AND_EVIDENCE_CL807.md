# CL807 正幅生产启动前步骤走查与证据清单

Tier 2 - 错误入口或未放行身份可能耗费数日卡时或混淆预测；本材料只交候选和走查，正式运行另行放行。
Action: none

## 0 身份与状态

原负责审查会话：**Wayformer装批修订审查(2)**，派发 r4 与补充 04 的文件头均如此署名。本材料交该会话审阅，不代替其生产放行。[C01][C02]

源运行：/tmp3/thsxw_wf/cl807/r4_scopefix_a03。种子 20261006，末轮 150；checkpoint、正式账本、缓存及 B10 顺序均随源 WAVE 绑定。完成门的代码清单和源 WAVE 的 SHA 由本材料的声明绑定。[C03][C04]

已验证入口 run_cl807_r2.py 明确只接纳演练身份。生产候选是另外一个文件，依赖原源包的相同内核，覆盖 20 份与全部窗；不能把原命令的 rehearsal 改名后假称生产。[C05][C06]

候选已落在目标机 /tmp3/thsxw_wf/cl807/final_prepare_20261203/，实际计划验证列出 2915 窗、20 份，未创建生产输出目录。未放行模板调用 parent 时，在启动子进程之前拒绝。[C07]

## 1 真实父子进程顺序

| 步骤 | 输入/来源 | 执行与写入 | 身份与失败处理 |
|---|---|---|---|
| 0 放行前核对 | 本交付、原派发、另出的批准文件及摘要 | 审查生产候选和控制身份；把模板另存为 approved 版本，填写批准文件路径/摘要 | 当前模板为 DRAFT_NOT_RELEASED，不是批准；不得原地冒充已批准 [C08][C09] |
| 1 目标机只读预检 | 当时 GPU0/MIG、任务卷、登记训练、CL788 证书记录 | 再读实际资源状态；确认写后 1 TB 和原占用互斥；若新训练出现，重取护栏基线并报原审查会话 | 过去一次空闲读数不作未来准入；原护栏继续生效 [C01][C02] |
| 2 父入口绑定 | 批准版 release 的命令行摘要、本候选摘要、源 WAVE/代码清单 | 核身份和全部源代码；重新读取演练/全量正幅前置门 | 模板及 9 个字段反例已在本机验证，拒绝未批准、错种子、错范围、错摘要、缺份额和旧目录 [C07][C09] |
| 3 创建/核对目的地 | 模板目的地 production_s20261006_r1 | 新目录写 PRODUCTION_RELEASE；已有目录须有相同 release 字节才能续跑 | 原目录、源门、缓存和正式账本不改；未提交配对不完整时沿用原 Share 拒绝 [C10] |
| 4 每份独立子进程 | N1 四幅、N1b 四幅、N2 两幅，各 R/S；按模板顺序串行 | 子进程再核门、进入原 GPU 护栏、加载同颗模型；每窗经 Draws → Prepared → produce；写 data_production/份额 | 非零退出传播到父层，后续份额不启动；版本、入口和 release 摘要进入输出头 [C10][C11] |
| 5 全窗提交/续跑 | 源缓存、原动作键及输入摘要、已有匹配分片 | 原 finish 核确切窗口和文件集合；续跑重核原键、输入摘要、批偏移后复用 | 不自动删除不完整或身份不同的产物；停止后保留现场 [C10] |
| 6 独立清单工作者 | 全部 20 份的真实头、索引、分片 | 独立进程重新核份额，生成生产预测清单及逐文件摘要 | 演练清单不作生产清单；这一步生成清单，不执行正式封存或读取标签 [C12] |

控制脚本、模板是新候选；源计算清单、动作与存取函数是既有已测字节。原冻结 CL286 不改。真正的生产身份还要绑定经审查的本候选及批准版 release；当前模板和此 WALK 均不表示已冻结或已放行。[C03][C06][C08]

## 2 命令与环境（准备记录，未执行正式前向）

已在 142 执行的只读计划命令：[C07]

```bash
ROOT=/tmp3/thsxw_wf/cl807/final_prepare_20261203
/home/thsxw/cl464/venv310/bin/python -B "$ROOT/run_cl807_production_candidate.py" "$ROOT/PRODUCTION_RELEASE_TEMPLATE_CL807_S06.json" <本材料绑定的模板摘要> plan
```

将来的正式命令形状如下，批准版文件和摘要由原审查会话另行绑定；本材料没有给出有效批准版文件。[N01]

```bash
ROOT=/tmp3/thsxw_wf/cl807/final_prepare_20261203
export CUDA_VISIBLE_DEVICES=MIG-1f985427-c4d5-5325-8248-9d6294931ce8
export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID
export PYTHONHASHSEED=20261006 PYTHONBREAKPOINT=0 PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
mkdir "$ROOT/formal_launch_s06_r1"
export TMPDIR="$ROOT/formal_launch_s06_r1"
export TEMP="$TMPDIR" TMP="$TMPDIR"
export XDG_CACHE_HOME="$TMPDIR" TORCH_HOME="$TMPDIR/torch" MPLCONFIGDIR="$TMPDIR/matplotlib" CUDA_CACHE_PATH="$TMPDIR/cuda"
nohup /home/thsxw/cl464/venv310/bin/python -B "$ROOT/run_cl807_production_candidate.py" "$ROOT/PRODUCTION_RELEASE_APPROVED_CL807_S06.json" <APPROVED_RELEASE_SHA256> parent </dev/null >"$ROOT/formal_launch_s06_r1/stdout.txt" 2>"$ROOT/formal_launch_s06_r1/stderr.txt" &
printf '%s\n' "$!" >"$ROOT/formal_launch_s06_r1/pid.txt"
```

这里的 06 候选不接受 07/08。其它种子应在其正式账本及各自全量门获接受后，按同一程序的单独身份准备与验证；不得挪用 06 回执。[C01][C13]

## 3 证据和剩余边界

- 全部原派发内真实门及演练、CPU 来源采纳、B10 明细、26 个预测分片和 64 文件清单的独立复核在证据包内。[C14]
- 验收计划、原 23 个拒绝例、补足 4 个反例、范围切换修复证明及生产候选 9 个反例分别保留；本候选没有接受新的真实全量正幅计算。[C09][C14]
- 单颗、三颗成本外推与写后余量见成本文件；排期先按 06 单卡串行，未来新训练或证书调度以启动时读数为准。[C15][N01]
- 第七闸分析依赖子项仍待后续派发，期限是冻结及读真值前；原裁定允许演练和长跑先行，放行记录须披露次序偏离。跨种子核对仍在封存前完成。本材料不新增或执行标签访问。[C01][C16]

```claims
C01 | sha | cl807_wayformer_noise_production/DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 143778a5fafe028377aaa36e15b9494dffb70c3f5a6f35d28684c12e6513c2c0
C02 | sha | cl807_wayformer_noise_production/SUPPLEMENT_04_CL807_r4_RESTART_AFTER_THIRD_SEED.md | 01144a8ea7f052b824ca9c701e31e105edaf082bc1535d4092a6b7ab122a3247
C03 | sha | cl807_wayformer_noise_production/records/package_scopefix_r2/BUNDLE_SHA256.txt | cf19c196b68c41521d037c19abaa5f71982ff756860e10215fe757761ec1c8bf
C04 | sha | cl807_wayformer_noise_production/records/package_scopefix_r2/WAVE.json | 46b3ad57e28ae9006cc328195465a5c5ebeda946e75d6938bf5c65d23afa3f7c
C05 | line | cl807_wayformer_noise_production/code/run_cl807_r2.py | 83 | contains "doc['scope'] == 'rehearsal'"
C06 | exec | cl807_wayformer_noise_production/code/run_cl807_production_candidate.py | eb379df5989d6f95401852b07887527ab343db79d472d8422915f6c287bda6f2
C07 | sha | cl807_wayformer_noise_production/records/CL807_FINAL_CANDIDATE_PLAN_RAW.txt | 3764a8b2398de33f9c54eb91ce132ded2d6aeeac3b84b1969b496c61c65fff91
C08 | sha | cl807_wayformer_noise_production/PRODUCTION_RELEASE_TEMPLATE_CL807_S06.json | 0321a6340067d1b7f502f96da2ba5ca25e78a4e93d04a6401ddcda172d8131d1
C09 | sha | cl807_wayformer_noise_production/records/CL807_PRODUCTION_CANDIDATE_TEST_R2_RAW.txt | 99ad648d07ee7558e2e7299195e45b248670aea18e6c1e6d0f3dded90769b533
C10 | line | cl807_wayformer_noise_production/code/cl807_artifacts.py | 160 | contains "if saved is not None:"
C11 | line | cl807_wayformer_noise_production/code/run_cl807_production_candidate.py | 113 | contains "subprocess.run(command+['share'"
C12 | line | cl807_wayformer_noise_production/code/run_cl807_production_candidate.py | 114 | contains "subprocess.run(command+['manifest']"
C13 | line | cl807_wayformer_noise_production/code/run_cl807_production_candidate.py | 15 | contains "doc['seed']!=20261006"
C14 | sha | cl807_wayformer_noise_production/final_delivery_20261203/FINAL_EVIDENCE.json | 1895ae799d500c75665d586f5293ec09aa5ae27a381d367c9f13f95977e210c1
C15 | sha | cl807_wayformer_noise_production/final_delivery_20261203/COST_ESTIMATE.json | 039978282fb01d5bc7ddeb96d2b00ddb0b8b12989a116259c844bed91d4c3879
C16 | sha | cl807_wayformer_noise_production/RULING_CL807_STAGE_ORDER_20261130_ADDENDUM_01.md | a476bd8068ccb0124e7098b32934c12369c9076c42ca35463ee7410f97affce4
N01 | nocode | 本段是供原审查会话填写的未来放行步骤、命令形状或排期建议，不是当前授权或当前执行状态
```
