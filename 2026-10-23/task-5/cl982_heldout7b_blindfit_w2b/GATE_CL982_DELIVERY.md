# 把关记录 CL982：W2b 无标签补核

Tier 1 - 写错的代价是真实运行在真值阶段起点因一项本可预检的静态问题记一次 FAILED（可重启并计数）；恢复途径：按本表所列原件重核。本件不放行任何运行或真值读取。
Action: none
写于 2026-12-06 10:41，会话「留出线7b」。对象：报告 [C01]，回执 PASS [C02]；派发 [C03]；处置依据是统筹对终审的逐条判断 [C04]。[N01]

## 1 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| 报告摘要与回执 | 本机重算 [C01]；回执末行 [C02] | 相符，PASS |
| 脚本与运行身份 | 原始输出里脚本摘要核对为 OK [C05]；结果文件逐系统一行 [C06] | 属实；原始 stderr 为空 [C07] |
| P1 解锁字节 | 脚本按绑定的解锁摘要核字节，负例换成另一系统的摘要 [C08] | 三系统 PASS，负例被拒 [C06] |
| P2 冻结 gate | 脚本从部署目录导入 `cl131.common`，直接调 `check_split('dev','scoring',token)`，并断言登记路径为绝对路径 [C09][C10] | 三系统 PASS；登记摘要 9bc95cf8… [C06]；phrase 首字符改动的负例被拒 |
| P3 组名 | 窗口集合取自摘要已核的 `eval_windows.csv`，再按冻结读取器的读法取逐窗元数据 [C11]；要求 2,915 个非空且唯一 | 三系统各 2,915 个 [C06]；空名与重名两个负例分别被拒 |
| P4 依赖与文件 | 用冻结的 `_worker_env` 生成环境变量、在私有目录形状的临时目录里以 `-I -B` 导入 h5py [C12]；H5 只做 `os.stat` 与 `os.access` [C13] | h5py 3.16.0，HDF5 2.0.0；H5 为可读常规文件，大小与 W2 相同 [C06] |
| 验收计划先于运行 | 计划摘要记在运行前的文件里 [C14] | 按文件内容相符 |
| 未碰禁区 | 脚本里没有打开 H5、构造读取器、启动 supervisor 或写访问日志的调用（全文已读）[C08] | 属实 |

## 2 评注

- P3 用的是 `eval_windows.csv`，不是 `LabelFree` 实际加载的窗口集合；派发允许这样做，报告写明了 [C01]。两者都来自同一份摘要已核的特征目录，我判这一点不影响结论。[N02]
- P3 的期望数 2,915 由执行方从命令行传入，没有从规格里读；数值与规格第 110 行相同 [C15]。[N02]
- 运行时 GPU 0 已用 9,539 MiB，剩余显存高于 W5 门槛 7,449 MiB [C16][C17]；这只是当时的读数，真实启动前照 W5 再读。[N02]

## 3 结论

接受。终审 CL975 的三项 MUST，按统筹 CL981 的处置，至此都已补齐 [C04]。签署前只剩启动前提 P1。[N01]

```claims
C01 | sha | T5\cl982_heldout7b_blindfit_w2b\exec\REPORT_CL982.md | a5c37080581726e43fb85b5a8121e3ee2ce8c5d32a2a5d357fdd7db033e7b4a8
C02 | output | T5\cl982_heldout7b_blindfit_w2b\exec\CLAIMS_REPORT_CL982_2.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | T5\cl982_heldout7b_blindfit_w2b\DISPATCH_CL982_BLINDFIT_W2B.md | 050c71645ecab295293d8a1ff031ac2016fba554e0bf1f7e155021fe6f56b503
C04 | sha | T5\cl981_keyan3_check_cl975_review\CHECK_CL981_CL975_REVIEW.md | c6561bb981e38a2edae55593448a52e982cf2fc8d9a46d8afa8007ede6dc1f3d
C05 | output | T5\cl982_heldout7b_blindfit_w2b\exec\stdout_241.txt | regex ^check_w2b.py: OK$ | exactly 1
C06 | sha | T5\cl982_heldout7b_blindfit_w2b\exec\results_w2b.jsonl | 97c135ab6eadb9271105f9c5c041e5af96122b08e319f5a32cba5a7959a3cf39
C07 | sha | T5\cl982_heldout7b_blindfit_w2b\exec\stderr_241.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C08 | sha | T5\cl982_heldout7b_blindfit_w2b\exec\check_w2b.py | f3d03b9f4ebb9cd3bb22ec38868e3f5396fe193a72bb655d18f37e8bff2693bf
C09 | line | T5\cl982_heldout7b_blindfit_w2b\exec\check_w2b.py | 63 | contains "gate = common.check_split("
C10 | line | T5\cl982_heldout7b_blindfit_w2b\exec\check_w2b.py | 61 | contains "is_absolute()"
C11 | line | T5\cl982_heldout7b_blindfit_w2b\exec\check_w2b.py | 80 | contains "metadata, _ = cache_build.load_window(cache, dict(index[wid], npz_file=None))"
C12 | line | T5\cl982_heldout7b_blindfit_w2b\exec\check_w2b.py | 88 | contains "env = worker_env(binding, root, system)"
C13 | line | T5\cl982_heldout7b_blindfit_w2b\exec\check_w2b.py | 42 | contains "if not stat.S_ISREG(info.st_mode) or not os.access(path, os.R_OK):"
C14 | line | T5\cl982_heldout7b_blindfit_w2b\exec\PLAN_SHA256.txt | 1 | contains "6928e686cd4b9101475272bcd3429f7d447d46e9135844b1b269a5b5d8f8717f"
C15 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 110 | contains "2,915 unique dev gets per successful full pass"
C16 | output | T5\cl982_heldout7b_blindfit_w2b\exec\stdout_241.txt | regex 9539MiB /  32607MiB | exactly 1
C17 | line | T5\cl979_keyan3_check_w5_threshold\CHECK_CL979_W5_THRESHOLD.md | 9 | contains "核定 W5 门槛为 GPU 0 剩余显存不少于 7,449 MiB"
N01 | nocode | 把关的范围与结论
N02 | nocode | 评注与判断，依据在句中所绑原件
```
