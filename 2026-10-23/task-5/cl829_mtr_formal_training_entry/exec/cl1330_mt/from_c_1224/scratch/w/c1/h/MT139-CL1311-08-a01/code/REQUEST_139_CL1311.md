# CL1311 · 139 两颗 MTR WOMD 提前生产条件申请 [C001][C002]
Tier 3 - Unverified evidence could invalidate a one-time comparison. Preserve originals and hold the affected stage.
Action: none

科研（10） · 2026-12-16 20:40 台北 · CL635 research-core 与 research-analysis · v6 [C003][C004]

## 一次批准范围

申请由原 MTR WOMD 执行会话在 139 GPU0 原域依次执行 MT139-CL1311-07-a01 和 MT139-CL1311-08-a01，各一次无标签 F、C 生产和原回读。包含科研（10）与原端、Review WOMD launcher changes 交接和本机独审，原端现场核验、必要代码部署、两颗原件限定读取、落盘、同机核验及行政收货。未签不得启动。[C001][C005][C006][C007]

07 获批后可与 241 的 06 并行。用 20261007 正式 a0008，08 用 20261008 正式 a0004，均只用第 40 轮。逐颗严格绑定 CL1308 BINDINGS.tsv 第 3、4 行全部权重、配置、成员、顺序、锚点和源码摘要，原身份取 AFTER06.tsv 第 3、4 行。08 全部在 139 重算，含过去跨机的 2,213 窗，不拼接旧片。[C007][C005][C006][C008]

08 仅在 07 两臂生产、原回读、退出和下述核验完成，已排除影响共同方法的问题后自动接续。提前生产条件与 06 实际验收分记。06 尚未通过，不能写成通过。若任一颗揭示共性程序、动作或科学错误，暂停受影响阶段并保留原证据。06 后续发现须在 139 对外报数前核清。[C001][C009][C005][C010][C011]

签署 B 第 8 行、Annex W 第 263–267 行和设计第 293–298 行要求逐颗先 F 后 C，未见要求 06 先验收的冻结条款。旧顺序是 OWNER_CL1308 第 738–756、945 行及 control.py 第 4–8 行。按新令独立修订控制器和真实调用处，核变动后才签发。[C012][C013][C014][C009][C010][C001]

## 实施及停止条件

原卡 GPU-e60def5c-10c0-7af4-fe88-85515bcea7f6。只读 pair139.py 第 8–14、32–55 行两根下原运行代码、既有无标签 full_inputs、原绑定、权重、环境及所需身份凭据。两臂同机同卡同构建，实记 Torch、CUDA、驱动、实际加载库及 UUID，highest、两处 TF32 关、全局确定性开、cuDNN benchmark 关。核实际资源、进程、隔离、绑定、配额、整套容量与未签发状态后才逐颗预记。[C005][C010][C006][C007]

新件限原账户独立非覆盖目录，以执行号命名，位于 /var/tmp、本人 /home 或 /mnt/wd 下本组获准目录，按臂独立，含必要控制、临时件、日志、账、索引、诊断和回读。优先 NVMe 留输入、环境及 F，C 可同机分盘。逐颗主要数组约 107.84 GB，另核临时峰值、索引和诊断。空间不足先分批，不移动在用件，不改保管边界。[C001][C015][C006][C016]

每臂各 5,858 窗、3,150,786 动作。F 按窗连续 128 及真实尾批。F 生产与原回读退出均为 0，核 RUN_IDENTITY、HEADER、LEDGER、READBACK 四摘要和分母后再做单行 C。C 同验，两臂逐窗对齐、实存 64 查询与实际 NMS 六路。按原 30 帧首选、六路按位、64 同号严格超 1 mm 三类分别计数，并集逐动作留证，另核首选、次序、集合变化及 A、W。超线调查，坐标线失败未定位不得科学读取。冲突或退出不明锁定原号，不自动重发。[C005][C010][C006][C016][C017][C014]

保留 medium 原账，新账独立。三颗用途待证据齐备后统一决定，不按收益择账。本次不准读真值、评分、改源、重拟合、另加噪声、更新训练或更改登记。F 的固定选择与支持约束后续 C，C 不重拟合。[C001][C013][C014][C005]

以批准及实际就绪较晚者起算，07 约 30.83、08 约 29.42，共约 60.25 卡时，另计搬运、读写和验收。若 12/17 00:00 起算，纯计算到 12/19 12:15。提前计算可与 06 并行，共性错误可能造成返工，返工不在本申请内。[C001][C005][C008]

```claims
C001 | sha | T5\cl_mainline_next_20261216\NEXT_KEYAN10_20261216.md | 0d4b4e8a6b60f4edae265effae0c823439cde2800847507a70ceeb2d07e52cb8
C002 | sha | T5\cl_mainline_next_20261216\CLAIMS_NEXT_KEYAN10_20261216.txt | 831891092143a9b53dc7b5d6b8d013a1792503deda8e5c4f226d751790ce38cb
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C004 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C005 | sha | T5\cl1307_keyan10\mtr\AFTER06.tsv | aba579e4785d636af4fd66bd4d9547916ef2fe80fa6c3846a0cd50a9e25e1af4
C006 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1308_mtr\pair139.py | c865aa33b1cb0502b3a4358283a7aec7d1885222e6a83945bbc1ddf640393050
C007 | sha | T5\cl1308_keyan10\mtr\BINDINGS.tsv | 9bcc1d57cc7d5b704651687eb2eae8ba33bf601d972384db406d50621ed57600
C008 | sha | T5\cl1266_mtr_womd_highest_139\REPORT_CL1266_READOUT_139.md | 76aae6f046a7db8a091414cd3942dbe8c7cec9c7779ffdd09429d1f81937d134
C009 | sha | T5\cl1308_keyan10\OWNER_CL1308.txt | ae0aa51dd8ac06502a26aa8df6302dc400c6f911c236d065b699e79657aee394
C010 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1308_mtr\control.py | d5101a214b76299c38379fb8d232825a0f4d37c505a6ceca6a2459998834fe76
C011 | sha | T5\cl1310_keyan10\SHARED_PROGRESS_CL1310.md | dde5674cce4ddecb1952584c2d4610f41203e0221d3065d9f28c935046905e87
C012 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md | 4736ff5a01541999178b98d6b0212f87e9f5d42d524908ffc3bb010093124f26
C013 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C014 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C015 | sha | T5\cl_mainline_next_20261216\OBS_20261216.txt | 94a9ad75eac7d9f55a6ed568a94cfb2c6fb017bc87eb5eaa7a873f56b4dfcd1d
C016 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1308_mtr\metrics.py | c923345a3c6ab211bca4dba33e05765594bb2e862333f6ae78d6a018f732f173
C017 | sha | T5\cl1286_mtr06_highest_certificate\RELEASE_CL1286_C06.md | adb2bcabe01be703c3097a8ff81fe337471e8380c6716865c27965bb87e015fa
```
