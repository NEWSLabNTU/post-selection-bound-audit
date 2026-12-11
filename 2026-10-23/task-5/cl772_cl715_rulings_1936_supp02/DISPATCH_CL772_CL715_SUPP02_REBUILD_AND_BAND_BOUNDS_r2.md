# CL715 补充 02：负责人 19:36 裁定后的三件事（共卡期分片在独占卡上重建 28 窗；各带两端在两种装批之间可能移动的严格范围；两颗种子的标注与一条记忆）

级别 1 - 写错的代价是用不对的界判“读法不变”，或把共卡造成的数值差当成没有；恢复途径是两份账本、已存评分与逐窗界都在，无标签，可在同机重做。
Action: run [C01]
写于 2026-11-29 19:49，审查方（写把关记录 [C02] 与裁定记录 [C03] 的审查会话），skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C04]。收件：交付了 `REPORT_CL715_FINAL_20261129.md` [C05] 的执行会话。与派发 [C06]、补充 01 [C07]、读法 [C08]、裁定 CL742 [C09] 一起读，它们都不改。

输入：241 上你任务目录 `/home/thsxw/cl131/cl715_batch_shape` 里的三颗种子 K 输出与 X 输出、种子 20261008 的单行前向账本；第 6 节表里逐个点名的任务目录之外的文件。写入目标：241 上你任务目录下新建的子目录；本机你的任务目录。可能的花费：241 上一张无他人进程的显卡几分钟（估计，按约 150 个动作/秒与 28 窗的动作数），加等卡时间；处理器时间若干分钟。

## 0 发出条件、服务的句子、通用规定

- 负责人发出本补充，即批准第 2、3 节在 241 上运行，并同意裁定记录 [C03] 第 3 节的三条审查方补充。
- 仍然不批准：打开任何真值或标签文件、解锁、调用打分、读留出集或确认集的任何东西、训练、删除任何东西、改动任何已有账本、分片或已交付文件的字节。派发 [C06] 第 4 节的约束照旧。
- 服务的论文句子：“开发集上每个登记读数在正式装批与逐动作单行前向之间的差有上限，读法不变”；以及 20261008 的单行前向账本可以作这一句的参照。
- 子代理与工作流可以用；代理的结论由存成文件的脚本重新得出才进交付；交付附代理工具调用的范围记录。
- 第 0 步照纪律 C：核本文件与裁定记录 [C03] 的摘要与 CLAIMS 回执；对第 1 节每条理由，指出与之矛盾的文件或读数。
- 看不懂或拿不准某一条是否触及停下的类别：停下问，不要猜。

## 1 审查方的错与这份补充为什么有

- 读法 CL716 第 3 节第 3 条只写了“把已存的带两端各放宽 b”。由此 `cl715_cert.py` 的读法判定只看带端向外移动 [C10]：一条含 0 的带向外放宽永远含 0，这一方向的检查不可能失败；带端向内移动跨过 0 或 Δ 的情形没有查。我在把关记录 [C02] 里把这一项当成核过，是我的错。
- 同一条还把带端的移动当成不超过 b。登记的带是 θ̂ ± q·ŝe（stat_inference 的 `analyze_effect`，B=1）[C11][C12][C13]，ŝe 与 q 也随装批变，带端可以移动超过 b。
- 负责人 19:36 裁定：两颗种子进入科学判读、照偏离披露；补做两个方向的检查，读法改变即停下报告；共卡一条用测量代替推断，并加 m 最大的 5 窗 [C03]。

## 2 R 项：共卡期分片在独占卡上重建（GPU，种子 20261008）

**第 1 步（只读，一起报）：** 首条命令 `nvidia-smi`；两张卡各自的计算进程与属主。选一张上面没有任何人计算进程的卡。没有就每 10 分钟只读地看一次，6 小时内等不到即停下报告。

**窗口名单（任何重建之前写定，名单与它的 SHA-256 写进记录）：**

1. 0.862 mm 那一窗：`2021.09.20.17.42.50_veh-08|1632161010000014|ego`。
2. 两个共卡之前写成的对照窗：`2021.06.10.17.18.58_veh-26|1623362309986539|ego`（Top-1 翻转那一窗）、`2021.05.13.17.53.42_veh-35|1620932265000377|ego`。两者的分片时间见 [C14]。
3. 共卡期的总体：`b/s20261008/ledger` 里文件时间不早于 2026-11-28 22:33:54（+08:00）的分片所属窗口。从中去掉第 1 项，取窗口编号 UTF-8 字节 SHA-256 最小的 20 个。
4. 同一总体里，去掉第 1、3 项后，每窗的 m 最大的 5 个。m 取窗内全部动作、六个模态、前 30 帧 xy 上正式账本 `/home/thsxw/cl131/formal_s20261008/ledger` 与单行前向账本之差的绝对值的最大值，与 K0 的 m 同一定义；并列时取窗口编号 SHA-256 较小者。这一步只读两份账本。

共 28 窗。

**重建：** 用与续建脚本 `b/run_b_resume_s20261008.sh`（第 6 节）相同的工具、缓存、检查点、精度与确定性设置，批 1，只把输出改到新目录、只建这 28 窗。重建前、中、后各记一次所用卡上的计算进程；期间有别人的进程上卡，这次作废，空出来后重做一次；第二次又被打断即停下报告。

**比较：** 逐窗把新分片与 `b/s20261008/ledger` 里已存分片的数组（轨迹、模态概率、Top-1、动作身份）逐位比较，报每窗相同或不同，不同时报最大差与所在动作。

**各结果之后（事先写定，照把关记录 [C02] 第 3.3 节）：**
- (a) 28 窗全部逐位相同：照实报，20261008 照裁定进入。
- (b) 两个对照窗相同，有共卡期的窗不同：报告后停下，不自行重建其余分片。
- (c) 有对照窗不同：报告后停下。

## 3 M 项：各带两端在两种装批之间可能移动的严格范围（处理器，三颗种子）

**性质（定义照此，不改）：** 设每个车日 d 的读数值 y_d 在两种装批之间至多动 β_d。β_d 由该读数的逐窗界按登记的三级平均（窗 → 录制 → 车日）聚到车日，与 K3 的 b 是同一组数的车日层。带由 `analyze_effect` 按 θ̂ ± q·ŝe 给出。对每条带算两个端点各自的取值范围：

- b = Σ_c w_c·mean_{d∈c}(β_d)，w_c = n_c/N（它应等于 K3 已报的 b，逐读数核对）。
- S = sqrt(Σ_c w_c²·Σ_{d∈c} β_d²/(n_c(n_c−1)))，ŝe 至多动 S。
- 对登记的一万次分层重抽（同一索引，`make_index_bundle`，种子 20261021，摘要须等于已存带的 `bootstrap_index_sha256`）中的每一次 r：b*_r 与 S*_r 是同一公式用这次抽到的车日算出的值；t*_r、se*_r 照 `analyze_effect` 算；Δ_r = (b*_r + b + |t*_r|·S*_r)/(se*_r − S*_r)，se*_r ≤ S*_r 时 Δ_r 记为无穷。
- 取与 `analyze_effect` 相同的次序号（0 起算第 9,874 个）：q_hi = ord(|t*| + Δ)，q_lo = ord(max(|t*| − Δ, 0))。
- 上端的范围：[θ̂ − b + q_lo·max(ŝe − S, 0), θ̂ + b + q_hi·(ŝe + S)]；下端的范围：[θ̂ − b − q_hi·(ŝe + S), θ̂ + b − q_lo·max(ŝe − S, 0)]。
- 判为读法不变的条件：每个端点的整个范围都与该端点在同一侧 [C10]：相对 0 与相对 Δ 各看一次，严格大于，与已存读法的判法相同。点值另查 θ̂ ± b 两个方向。

推导与合成数据上的核对见裁定记录 [C03] 第 3 节与 [C15][C16]。

**范围：**
- 九个登记读数 × 三颗种子（负责人裁定）。
- 三系统的 8 个读数（P7 的 mean_of_systems 与顶层 θ；带由三颗车日值的平均序列给出，β_d 取三颗 β_d 的平均）与六个迁移方向（cl168 的带；β 用 X4m 的逐窗 b_full）（审查方补充，发出即同意）。H 的三系统没有已存带，只查点值。

**先重现，再用：** 每条带先由车日值 y_d 用 `analyze_effect` 重算，θ̂、ŝe、q、两端与 `bootstrap_index_sha256` 须与已存的带相同（相对 1e-12；摘要逐位相同）。任一条重现不了即停下报告，不改车日值、城市映射或索引去凑。

**停下：** 任一读数在这一步读法改变，或任一端点的范围无定义（无穷）：停下报告，列出该读数的 θ̂、ŝe、q、b、S、q_lo、q_hi 与两端范围。不改披露句，不自行换算法。

**输出：** 每条带一行：已存两端、b、S、q_lo、q_hi、两端的范围、最大可能移动与 b 之比、读法是否不变；另报无定义的重抽次数。

## 4 N 项：标注与记忆

- 新写一份标注文件，两颗种子各三句：前两句照最终报告 [C05] 第 1 节第 8 条；第三句改为“负责人 2026-11-29 19:36 裁定进入科学判读，照偏离披露”。不改已交付的报告。
- 你记忆里“以后不再因别人的进程上卡而停下”一条，改为“只适用于 CL715 那一次运行；以后以派发为准”。负责人原话：只适用于那一次运行 [C03]。
- 20261008 的吞吐读数在交付里标为“受共卡影响，不用于排卡”。

## 5 验收

你写验收计划（每条性质一行：检查脚本的路径与摘要、对照值来源、一个必须通过的用例、一个只改一处就必须失败的用例），第一次运行前记下计划摘要。

| # | 性质 | 它保护什么 | 检查必须失败的情形 |
|---|---|---|---|
| R1 | 名单按第 2 节规则生成，名单摘要先于任何重建记下 | 选窗不看重建结果 | 人造的分片时间表上，第 3、4 项规则给出已知名单 |
| R2 | 逐位比较能分出不同 | 第 2 节的结论 | 已存分片副本里改一个数的末位，须报不同 |
| R3 | 重建期间所用卡上没有别人的进程 | “独占卡”这一条件 | 进程记录里有别人的进程时，这次须判作废 |
| M1 | 每条带由车日值重现已存的带 | 范围用的是登记的带 | 车日值改动相对 1e-6 时，须报重现不了 |
| M2 | 范围是上界：在每个读数的真实车日值上，各车日在 ±β_d 内扰动（含逐日取 ±β_d 的符号组合），按 `analyze_effect` 重算的两端都落在范围内 | 范围的严格性 | 把范围收窄到 b（只留 θ̂ ± b）时，至少一次扰动落在范围外；若一次也没有，照实报出，不改扰动 |
| M3 | 两个方向都查 | 向内跨线的情形 | 人造带：上端为 −0.5·(范围半宽)、0 在范围内，须报读法改变 |
| M4 | b 等于 K3 已报的 b | 车日层聚合与 K3 一致 | 少算一个车日时须报不等 |

可另加至多三行“未列的性质”，各写它防的损失。

## 6 任务目录之外的输入（逐个点名；不在表里的不读，需要时停下问）

| 用途 | 241 上的路径 | SHA-256 |
|---|---|---|
| 城市映射 | `/home/thsxw/cl131/cl152_desc/inputs/development_v2_full_recordings.csv` | 见 [C17] |
| 带的函数 | 本机 `T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py`，部署进你的任务目录 | 见 [C18] |
| P7（逐系统与三系统的带） | `/home/thsxw/cl131/policy_real_cl231/runs/own/report_P7.json` | 见 [C19] |
| H 的带 | 种子 20261007 `/home/thsxw/cl131/cl152_desc/out/T1_B1.csv`；20261006 `/home/thsxw/cl131/formal_s20261006/cl182/desc/out/T1_B1.csv`；20261008 `/home/thsxw/cl131/formal_s20261008/cl167/desc/out/T1_B1.csv` | 见 [C20][C21][C22] |
| 迁移的带 | 本机 CL742 点名的三份 `BANDS.json` 与 `T3_oracle_transfer.csv` | 见 CL742 [C09] |
| 正式账本（只读，第 2 节第 4 项） | `/home/thsxw/cl131/formal_s20261008/ledger` | 头摘要照你第 1 步读数 |
| 重建所用的工具、缓存、检查点 | 与续建脚本 `b/run_b_resume_s20261008.sh` 相同（脚本见 [C23]） | 检查点见 [C24] |

逐窗的值与界取自你任务目录里的 `b/s<seed>/k/per_window.npz`（摘要见最终报告第 7 节）与 X 输出；它们缺迁移的逐窗值时，用已记摘要的 `cl715_x_run.py` 的函数在同一输入上重算，不改函数。

## 7 要防的失误

(1) 看了重建结果再定名单；(2) 重现不了已存的带时改车日值、城市映射或重抽索引去凑；(3) 范围只算一个方向，或漏掉 q 与 ŝe 两项；(4) 检查不过时改检查脚本去迁就；(5) 与别人的进程同卡重建却不判作废；(6) 改写已交付的报告或任何已有分片；(7) 读第 6 节表之外的任务目录之外的文件。看不懂或拿不准的地方停下问，不要猜。

## 8 交付与授权

- 交付：一份带日期的报告：第 1 步读数、名单与摘要、R 项的逐窗结果与卡上进程记录、M 项的表与停下情况、N 项的标注文件、验收计划与结果、前提文件节、破坏性命令扫描、241 上新留下的文件清单与体积。交付后停下。
- 授权：环境与工程问题在本补充与派发 [C06] 第 4 节的约束内自己解决，事后记录；不向别人的进程发信号，不用 sudo，不删任何东西。

```claims
C01 | exec | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C02 | sha | T5\cl771_gate_cl715_final\GATE_CL771_CL715_FINAL.md | d528217f233672b291aa95f0e12b1698c1cc1b09b68ae5a53b6c7cb3698fa321
C03 | count | T5\cl772_cl715_rulings_1936_supp02\RULINGS_2026-11-29_1936_cl715_r2.md | 1
C04 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C05 | sha | T5\cl715_autobot_single_sample_ledger\REPORT_CL715_FINAL_20261129.md | 42ce58e5d1bb6f46fe9582f1bd6aa41b0767ecb71cda67a2e7cfbc5193c293f9
C06 | sha | T5\cl715_autobot_single_sample_ledger\DISPATCH_CL715_AUTOBOT_BATCH_SHAPE_CHECKS_241.md | 9975bdc96748115ecab24d6d1ce9d5ecc8e56e38d8c22e9520ecc1b60d9aa39c
C07 | sha | T5\cl716_batch_position_answers_gate\SUPPLEMENT_01_CL715_PACKING_CERTIFICATE.md | 4ff094edeceb54d0339bbb08b81bdfba0d261db238a13eab59532017f2ecd8ae
C08 | sha | T5\cl716_batch_position_answers_gate\READING_RULE_CL716_PACKING_CERTIFICATE.md | a0d1b29aea0ddd00822f5c08453a7be8c27d34dcb5dd035f4199fa5490375b83
C09 | sha | T5\cl742_cl715_s21_stop_ruling\RULING_CL742_CL715_S21_SCOPE_AND_THREE_ITEMS.md | 9c3920a6973e5f0488ac5aed06b2ac7cdce8018498c6e0be2af5ab9c6a087141
C10 | line | T5\cl715_autobot_single_sample_ledger\code\cl715_cert.py | 78 | contains "flags(low, delta) == flags(wl, delta) and flags(high, delta) == flags(wh, delta)"
C11 | line | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py | 260 | contains "theta - q * se"
C12 | line | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py | 253 | contains "quantile_index = math.ceil(BONFERRONI_TAIL_QUANTILE * replicates) - 1"
C13 | line | T5\cl162_policy_pipeline_code\code\cl162\report.py | 74 | contains "r = self.SI.analyze_effect(rows"
C14 | line | T5\cl715_autobot_single_sample_ledger\records\s29_shard_times_s20261008_out.txt | 3 | contains "written=2026-11-28 20:58:17"
C15 | sha | T5\cl772_cl715_rulings_1936_supp02\check_bound_cl772.py | 4e07743e9bba8828ea2c589f3f7d106640a3f3f336301e63025d9cf0533c336f
C16 | sha | T5\cl772_cl715_rulings_1936_supp02\check_bound_cl772_run1.txt | a2bd6d9d9e83ef577ed6cdfe6fc5bae31e0ee2226fbfeb7ec142cf34aa3cda62
C17 | line | T5\cl152_seed2_oracle_descriptives\cl152_desc.py | 46 | contains "'city_csv': '8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df'"
C18 | exec | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py | f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df
C19 | sha | T5\cl231_policy_stage_real_run\results\runs\own\report_P7.json | e6ab9d689eeaa9ac9c6090aafe93f607a910ec9cef93114b6423c978b37385e3
C20 | sha | T5\cl152_seed2_oracle_descriptives\results\out\T1_B1.csv | f2b12f726994726ad575fd245d76448580b3fb3e40bc8b39d0e5c99f58bc1f67
C21 | sha | T5\cl182_seed1_scoring_store_b6\results\desc_fetch\desc\out\T1_B1.csv | 943cc123af36976213473b165d41212ca613e4793c9865a76fabf7eb91209a49
C22 | sha | T5\cl167_seed3_scoring_and_descriptives\results\out\T1_B1.csv | 630c9a2cd42f1eaded9074ee0eae0b0620196cfaca854927b21c116856473f8e
C23 | line | T5\cl715_autobot_single_sample_ledger\records\s26_resume_b_s20261008_out.txt | 12 | contains "665b097d59f3791a06082b53c0804a631419c21f3b1cd82a9497c7ef6d8d66a0"
C24 | line | T5\cl715_autobot_single_sample_ledger\records\s26_resume_b_s20261008_out.txt | 25 | contains "2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381"
```
