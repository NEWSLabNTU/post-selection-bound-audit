# CL1039：D2-B 本机候选与替身演练
Tier 1 - 可重做的本机演练；本件不放行正式读取。[N01]
Action: none

## 结论及验收

CL1039 原件与相邻 PASS 回执相符；接受 D2-A。B 段本机全合成第二次演练退出 0，覆盖 25 窗、5 个车日；正常路径完成逐日比较及 F1。未连 241 执行 B 段；未碰真实标签、开发真值、正式日志或显卡。[C01][C02][C03][C04][N01]

| 项 | 本机证据及边界 |
|---|---|
| B-1 | 比较了 A 入口第 110 行后科学计算路径，排除移到前面的参照、统计模块加载；比较、聚合、日表公式不变。其余六个文件按派发 SHA 核对通过。入口差异由脚本生成。[C05][C06][C03] |
| B-2 | 即使环境变量为空串也被拒，未读数组；错表头摘要的显式校验用内存数据验证，未写解锁文件。本机演练不证明完整正式分支。[C07][C08] |
| B-3 | 预先占用目录被拒且未进标签边界；边界前写中立的 intent，不宣称读取完成；异常不自动重试。[C09][C07] |
| B-4 | 动作摘要错误、指向绑定范围外的动作目录均在数组边界前被拒；包含六份动作、六份选择、特征清单、参照、统计模块、Δ、表头和运行模块。正式模式另验新签字、预留快照与显式解锁摘要。[C10][C07] |
| B-5 | 删除一个参照点、其余 SHA 如实绑定，rc 2，阵列打开次数 0；动作身份重建及摘要核对在打开之前。[C11][C06] |
| B-6 | 本机产物记录的是请求打开的边界而非读成，未写正式访问日志；将来须先有负责人签署又经摘要及偏移实证绑定的新预留。[C07][N01] |
| B-7 | 单改一个参照点，比较器 rc 3，无日表及 F1；正常路径的 F1 读日表与折组事实，不再开标签，启动脚本提供独立 f1-only 分支。[C12][C13] |
| B-8 | 本机 CPU 线程环境上限 4、CUDA_VISIBLE_DEVICES 为空；Linux nice 19 与四线程设置是脚本检查，未当作 241 实测。[C14][C13] |

首轮仅停在替身标记：Windows 写出 CRLF，而 B 入口要求精确 LF；未打开 B 的合成数组。原因查得后仅在新合成根用二进制写 LF，原判据、入口和科学代码未改。保留 PC01 原输出和换行差异。[C15][C16][C17]

## 241 输入清单及来源

- 代码运行包：`/home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015`；`RUNTIME_SHA256.txt` 绑定于 CL1019 部署命令，内容包括标签模块、统计模块及其余入口依赖。D2 加载的标签模块源文件摘要与包清单一致；拟合日志里的同次实际加载摘要行没有找到，查过 CL1019 本机记录与启动包装；不能把清单来源当实际装载回执。[C18][C19][C20][N01]
- 同一 Wayformer 特征来源：`/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/MANIFEST.json` 摘要取已核 profile 的 `features_sha256` 字段 [C21]；`/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/folds.csv` 为 `7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf` [C22]；F1 车日与 city_stratum 来自特征 `eval_windows.csv`，无标签。合成五层的名称据同摘要本机折表第 2、6、29、32、38 行；末项是简体「未认证」，合成正例进入「城市未知组」。[C23][C24]
- 统计模块：运行包内 `inputs/stat_inference.py`（使用清单中的副本，不改统计代码）；Δ：把已经锁定的本机 Δ 文件原样放入新 B 包，核摘要后用，值 2.4881979157507845。[C20][C25]
- 正式 own 输入 13 项（各自 SHA 待拟合退出）：`/home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/fits/own_base/` 内 `actions/{P_del,G_direct}_s{20261006,20261007,20261008}.csv` 六份、`selection/{P_del,G_direct}_s{20261006,20261007,20261008}.json` 六份、`report_P7.json` 一份。生产行分别为 run_pipeline_r4.py 第 160、167、257 行。第二步只用现成无标签动作和选择，参照点由合成标签重算，不用正式 P7 数值。[C26][C27][C28][C29]
- 真实表头、解锁、批准与日志预留：仅正式草稿的独立输入。真实表在正式根的 `labels/HEADER.json`，本次未读、未列；新授权、快照和解锁均待正式走查及用户签字，不能用 CL1019 批准替代。[C01][C07]

## 三个回答与后续

1. 拟合的 own 预留写在 PC 原 `DEV_TRUTH_ACCESS_LOG.md`，CL1019 转移的快照中条目 88、时间 13:25:44.757626（台北）、定位偏移 396441 与 1237 字节；快照脚本只复制原件，worker 只核预留，记录未标明执笔者，未找到。拟合 13:33:32 放行器已武装，武装不等于读表；不把它当读取时刻。[C30][C31][C32][N01]
2. 真读多久：暂估不了。已有本机替身仅 25 窗，正式特征登记 2,915 窗及 2,484,681 替换行；还缺 241 对同规模特征、六份动作重建、标签数组验证、比较器和 F1 的分段可用耗时。拟合耗时不是 D2 耗时；用第二步的 CPU 实跑估预检和后处理，真标签读取与验证单独列不确定。[C04][C21][N01]
3. F1 分层车辆：特征 `eval_windows.csv` 的 `vehicle_day,city_stratum` 组对，原折表校准拼写；F1 冻结函数从 vehicle_day 首个下划线拆日期与车辆，使用简体未知组规则。[C23][C24][C33]

正式启动命令草稿（不可运行，尖括号尚未签核）。仅示意经审核后的参数绑定，不创建任何授权： [C07]
~~~sh
D2_PY=<approved-python> bash run_d2_b_cl1039.sh --mode formal --code <bound-runtime> --features <bound-features> --labels <formal-label-table> --actions-dir <own-actions> --selection-dir <own-selection> --reference <own-report-P7> --stat-inference <runtime-stats> --delta-lock <bound-delta> --out <fresh-output-under-D2-root> --f1-out <its-fresh-_f1-sibling> --config <signed-input-roster> --config-sha <sha> --authority <new-D2-B-authority> --authority-sha <sha> --access-snapshot <new-bound-pre-open-reservation-snapshot> --unlock <new-explicit-unlock>
~~~
签字文件字段：stage=wayformer_d2_b，approved，config_sha256，label_header_sha256，unlock_sha256，access_snapshot_sha256，reservation.byte_offset/byte_count/record_sha256。显式解锁沿用标签模块 schema：format、accept_real_labels、label_header_sha256、顺序绑定的三颗 slice_header_sha256。配置还应先验固定正式点值和模块文件摘要。上述均不是现有签字，也不是本件放行。[C07][C19][N01]

第二步使用新目录及合成参考生成器，明确检查 CL1019 EXIT.returncode=0 才开始；启动脚本先取显卡状态、负载、可用内存及 /home 空间，再用 CPU / nice 19。单独回执。不开放正式读取。[C34][C35][C01]

## 文件及范围

本轮前提为 CL1039/相邻回执、原 A 科学入口及源清单、CL1019 启动与预留证据、实际折表（不含标签）、Δ 锁、PC01/PC02 原始输出。工具为本机生成、差异、合成演练；未读正式标签目录、留出、模型分数、生产 P7 数值。无删除、覆盖已交付文件、控制远端进程或真实访问日志写入。[C01][C03][N01]

```claims
C01 | sha | T5\cl1039_gate_cl1029_d2a_and_d2b_entry_build\GATE_CL1039_D2A_ACCEPT_AND_D2B_ENTRY_BUILD.md | 1786331251cc923d9a30651ac10d65af27c36f3252ad4f4d441cf746f60973bd
C02 | output | T5\cl1039_gate_cl1029_d2a_and_d2b_entry_build\CLAIMS_GATE_CL1039_D2A_ACCEPT_AND_D2B_ENTRY_BUILD.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\CL1039_D2_B_PC02.txt | 71a97d248956d3debabe7bd332a92222a8c84b5b52eb093f3dee5b4b89788aa0
C04 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\CL1039_D2_B_PC02.txt | 11 | contains "features verified: 25 windows, 5 days"
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\DIFF_CL1039_D2A_TO_D2B.diff | 659349bffdc97b6baccc7a9d79570f5ff87f834364066fc7ec812448fb0635fd
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_dayseries_b.py | 0b72c4173a2474228020a67d6c40d2221bef75eff82b4a0e8d8c7264260d4bf5
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_b_entry.py | 332e84f026adcbed278b69094a7de40807a0ad980d7d1e9211bd789734e7df8e
C08 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\CL1039_D2_B_PC02.txt | 38 | contains "wrong header in memory refused"
C09 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\CL1039_D2_B_PC02.txt | 18 | contains "B3_exists observed 1 0"
C10 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\CL1039_D2_B_PC02.txt | 39 | contains "B4_digest observed 1 0"
C11 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\CL1039_D2_B_PC02.txt | 63 | contains "B5_missing observed 2 0"
C12 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\CL1039_D2_B_PC02.txt | 67 | contains "B7_compare observed 3 1"
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\run_d2_b_cl1039.sh | a5e99183e8e37926037be777b87065c5c7822a76655d375d0ffdfa19bb862ed7
C14 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\CL1039_D2_B_PC02.txt | 74 | contains "nice=19 shell checked statically only"
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\CL1039_D2_B_PC01.txt | 8563025fcbb7f36514b5fc7191d852344a902db53c8b6624b353e684d97993a8
C16 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\CL1039_D2_B_PC01.txt | 17 | contains "not a local B synthetic fixture"
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\ACCEPTANCE_D2_B_CL1039_PC_r2.md | b84d582f9138773451f6923ea8752ee677d9134124b2d7ccd5e3ce59abd79cc1
C18 | line | T5\wayformer_posttraining_ports\policy31\cl1019_fit\deploy_wait_cl1019_r2.sh | 7127 | contains "cc34e4ca16b3"
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\labels_r4.py | e0e2a60345a9d0ffc332d466ad117d8cf0039a1b48fd0ede6e87aae633add9be
C20 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\CL1012_RUNTIME_SHA256.txt | 3 | contains "inputs/stat_inference.py"
C21 | sha | T5\wayformer_posttraining_ports\policy31\bindings_20261211\FORMAL_PROFILE_CANDIDATE.json | d576452a7cad5de61ebfc5860a0052b1716a1d1ff23ca68f2887d0f72aba1cd0
C22 | sha | T5\cl162_policy_pipeline_code\code\inputs\folds.csv | 7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf
C23 | line | T5\cl162_policy_pipeline_code\code\inputs\folds.csv | 38 | contains "未认证"
C24 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\CL1039_D2_B_PC02.txt | regex ^F1 unknown-city branch observed$ | exactly 1
C25 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\delta_wf_lock_real_01\DELTA_WF.json | de864fdda84cf37d0a26027d393a39b78ed9cd83cd56395117c4e17c273a751e
C26 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\run_pipeline_r4.py | 160 | contains "write_actions"
C27 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\run_pipeline_r4.py | 167 | contains "selection"
C28 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\run_pipeline_r4.py | 257 | contains "report_P7.json"
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\prepare_d2_b_host_synthetic.py | a93640eb606d8af89a70fd19f02bdff1e1707a88122226cee9761c721826de9a
C30 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\prepare_pc_access_snapshot.ps1 | 7 | contains "DEV_TRUTH_ACCESS_LOG.md"
C31 | sha | T5\cl1019_wf31_fit_release\ACCESS_SNAPSHOT_CL1019_FIT.bin | bcfab7953882bd2d0b8d9ccf70e2e3f1e6bf3e25fd61364c260bea5e2a09eaa7
C32 | line | T5\wayformer_posttraining_ports\policy31\cl1019_fit\records\SSH_6914_stdout.txt | 6 | contains "CL1019_WAIT_ARMED"
C33 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_f1.py | 03de7b7f54462eea32d46540de4442c8c569fe88fd8efb574e8a81208d31a1a7
C34 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\run_d2_b_host_synthetic_cl1039.sh | df4df53696a438b9e7d285b1df2967de92f53f332f92d0df12bb16503ed64861
C35 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\stage_wrapper_r2.py | 100 | contains "returncode=rc"
N01 | nocode | 本轮实况、边界、未核事实与准备文本。
```
