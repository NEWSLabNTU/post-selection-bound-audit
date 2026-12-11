# 派发 CL982：盲终拟合 W2 补核（W2b，终审 CL975 的三项 MUST 里尚未覆盖的无标签核对）

Tier 1 - 只读、无标签、不占 GPU，可重做；写错的代价是真实运行在真值阶段起点因静态问题记一次 FAILED（可重启并计数）。本件不放行真实运行、任何真值读取、封存或访问日志追加。[N01]
Action: run
写于 2026-12-06 10:29，会话「留出线7b」。收件方：交付了 `T5\cl977_heldout7b_blindfit_w0_w2\exec\REPORT_CL977_2.md` 的执行会话 [C01]。依据：终审 CL975 的结论 REVISE [C02]，统筹对它的逐条处置 [C03]；你的 W2 预检脚本 [C04] 已覆盖其中一部分。交付发给「留出线7b」。[N01]

## 0 为什么补

真实运行从 worker 第 247 行起任何停止都记 FAILED [C05]。紧接着的几步：读解锁并核摘要、调 `check_split`、核 H5 摘要、构造真实读取器 [C06][C07]。这几步里能在无标签条件下事先排除的静态问题，统筹已从终审意见里挑出四项 [C03]，都还没做。[N01]

## 1 要做的（三个系统各做一遍，用 W0 部署的 `code_v5` 里的冻结代码）

1. 解锁文件字节：读绑定 `labels.unlock_path` 的字节，摘要等于绑定 `labels.unlock_sha256`。[C20][N02]
2. 直接调用冻结代码的 `cl131.common.check_split('dev', 'scoring', token)`，token 是上一步按 UTF-8 解出的 JSON；不要手写复现。该函数只核 split、purpose、phrase 与登记文件摘要，不打开 H5，也不写访问日志 [C08][C09]。另断言 token 里的 `registration_path` 是绝对路径：worker 的工作目录是私有目录，与预检不同 [C10]。[C21][N02]
3. 逐窗组名：按冻结读取器读缓存的方式，即 `cache_build.cache_index(cache_dir)` 加逐窗 `load_window(cache_dir, dict(row, npz_file=None))` [C11]，核拟合要读的 2,915 个 dev 窗口 [C12] 在缓存元数据里都有非空的 `h5_group`，且两两不同。dev 窗口集合优先用部署代码里 `inputs.LabelFree` 实际加载出来的那一份；太慢的话，可用绑定里摘要已核的 `eval_windows.csv`，报告写明用的哪一种。只读元数据，不打开 H5。[C22][N02]
4. 运行依赖与 H5 文件元数据：
   - 用绑定运行环境的解释器、隔离模式（`-I -B`），在一个临时工作目录里、以与 worker 相同的环境变量 [C13] 导入一次 `h5py`，报出 h5py 与 HDF5 的版本。[C23][N02]
   - 绑定的 H5 路径是常规文件，当前用户可读（`os.access(path, os.R_OK)`）；只看文件系统元数据，并照 W2 再报大小与修改时刻。[C23][N02]

## 2 验收性质（写进验收计划，摘要在第一次运行前记下）

- P1 解锁字节摘要相符 [C20]。应失败的情形：把一个系统期望的解锁摘要换成另一系统的值，必须报错 [C24]。[N03]
- P2 冻结 `check_split` 放行三个系统的 token，`registration_path` 为绝对路径 [C21]。应失败的情形：token 副本的 phrase 改一个字符，`check_split` 必须拒绝 [C25]。[N03]
- P3 2,915 个 dev 窗口组名非空且唯一 [C22]。应失败的情形：在元数据副本里令一个窗口的组名为空，或与另一窗口相同，必须报错 [C26]。[N03]
- P4 h5py 在 worker 等效环境里可导入；H5 是常规文件且可读 [C23]。应失败的情形：对一个不存在的路径做同样检查，必须报错 [C27]。[N03]

## 3 约束

1. 只读：解锁文件、登记文件、缓存的 HEADER 与逐窗元数据、H5 的文件系统元数据。不打开 H5，不对 H5 计算摘要，不构造 `H5Truth` 或真实读取器，不启动 supervisor，不写访问日志，不改绑定与放行单。[N04]
2. 冻结代码字节不改；只从部署目录导入。[N04]
3. 只用 CPU，`nice -n 19`；SSH 经包装器 [C14]，只连 241，每次先执行 `nvidia-smi` 与 `free -g`。[N04]
4. 任一项不过就停下报告，不改判据去让它通过；看不懂或两处原文相抵，停下问。工程问题在本节约束内自行解决，记进报告。[N04]

交付放在 `T5\cl982_heldout7b_blindfit_w2b\exec\`：脚本与摘要、原始输出、三个系统各一行结果、验收计划及其摘要、前提清单、报告（中文，最前面写四项各自是否通过）。报告带声明块并过提交检查，交付后停下。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同 CL965 派发
SUPERSEDED-OK REPORT_CL977.md 第 2 版即本件绑定的交付，第 1 版不作依据
```access
READ   | pc  | T5\cl982_heldout7b_blindfit_w2b\*
READ   | pc  | T5\cl977_heldout7b_blindfit_w0_w2\*
READ   | pc  | T5\cl975_keyan3_dispatch_w12_final_review\REVIEW_CL975_W12.md
READ   | pc  | T5\cl981_keyan3_check_cl975_review\*
READ   | pc  | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py
READ   | pc  | T5\cl449_heldout_blind_fit_entry\code\cl449\supervisor.py
READ   | pc  | T5\cl449_heldout_blind_fit_entry\code\cl449\inputs.py
READ   | pc  | T5\cl449_heldout_blind_fit_entry\code\frozen\cl131\cl131\*
READ   | pc  | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl982_heldout7b_blindfit_w2b\exec\*
READ   | 241 | /home/thsxw
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env
WRITE  | 241 | /home/thsxw/cl131/cl982_w2b
```

```claims
C01 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\REPORT_CL977_2.md | b9a23e27d9cc50d4798f3cc89ccfa9d09c5fc21be1c764d7368a45da56d3e70f
C02 | sha | T5\cl975_keyan3_dispatch_w12_final_review\REVIEW_CL975_W12.md | 4c059ad8db4e781883f351188422dc70f7092570812701475646eddfde4a2e6b
C03 | sha | T5\cl981_keyan3_check_cl975_review\CHECK_CL981_CL975_REVIEW.md | c6561bb981e38a2edae55593448a52e982cf2fc8d9a46d8afa8007ede6dc1f3d
C04 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\precheck_w2.py | e2ef951112c2d7bc135d2dd51b246720e9134773b36d17c188b7014cd546dd93
C05 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 247 | contains "truth phase (from here every stop is FAILED)"
C06 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 257 | contains "CM.check_split('dev', 'scoring', unlock)"
C07 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 261 | contains "tr = TR.RealTruth(SC, lab['h5_path'], b['inputs']['cache_dir'], unlock)"
C08 | line | T5\cl449_heldout_blind_fit_entry\code\frozen\cl131\cl131\common.py | 56 | contains "def check_split(split, purpose, unlock=None):"
C09 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 114 | contains "The gate returns metadata and does not append a journal entry"
C10 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\supervisor.py | 302 | contains "cwd=priv"
C11 | line | T5\cl449_heldout_blind_fit_entry\code\frozen\cl131\cl131\scoring.py | 65 | contains "meta, _ = CB.load_window(cache_dir, dict(row, npz_file=None))"
C12 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 110 | contains "2,915 unique dev gets per successful full pass"
C13 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\supervisor.py | 174 | contains "def _worker_env(b, run_root, system):"
C14 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C20 | plan | CL982.P1
C21 | plan | CL982.P2
C22 | plan | CL982.P3
C23 | plan | CL982.P4
C24 | plan | CL982.P1-fail
C25 | plan | CL982.P2-fail
C26 | plan | CL982.P3-fail
C27 | plan | CL982.P4-fail
N01 | nocode | 派发的范围、依据与交付要求
N02 | nocode | 要做的核对；期望值由执行方脚本从所绑原件读出
N03 | nocode | 验收性质与应失败情形，由执行方写进验收计划
N04 | nocode | 约束
```
