# 处置记录：CL975 W12 终审（REVISE）的逐条判断

Tier 1 - 判断错的代价是签署前少做一项能事先排除的检查，真实运行多记一次 FAILED（可重启并计数），或多做一轮无用的工程；恢复途径是按本记录补一次 W2 核项，不再回终审。
Action: none
统筹「科研（3）」记于 2026-12-06 10:24，skills 发布 `T5\cl635_skills_release_active` [C01]。所判的是终审报告 [C02]。终审写报告时没有拿到 W2 的实际脚本与输出（报告第 6 节自己写明），所以下面逐条对照 CL977 实际跑过的预检脚本 [C03] 来判断。

## 1 结论

三项 MUST 里，有一部分 W2 已经做了，剩下的是几行代码就能补的无标签核对。合成一次补跑（W2b），由「留出线7b」交执行会话在 241 上做，结果由留出线7b 把关、我核一次，不再送终审。终审其余意见不进执行。

## 2 逐条

| 终审意见 | 实际状况 | 处置 |
|---|---|---|
| M1 解锁文件：token 可能指向旧的登记路径 | W2 已从绑定的解锁文件解析 token [C04]，用 token 自己的 registration_path 读登记文件并核摘要 [C05]，这个担心已排除。没做的有三点：解锁文件字节摘要等于绑定值、purpose 与 phrase 逐字、路径是否绝对 | 补：核解锁文件字节摘要；用部署的冻结代码直接调用 check_split('dev','scoring',token)，不手写复现；断言 registration_path 是绝对路径（worker 的工作目录与预检不同） |
| M2 缓存头里的 H5 摘要 | W2 已核，不符即报错 [C06] | 无需再做 |
| M2 逐窗 h5_group 映射 | 读取器构造时跳过没有组名的窗口 [C07]，要到逐窗读取时才报错；LabelFree 不检查组名，终审说得对 | 补：dev 的 2,915 个窗口在缓存元数据里都有非空组名，且两两不同。只读元数据，不碰 H5 |
| M2 用独立的无标签身份核每窗对应关系 | 缓存由冻结的缓存构建器产出，身份已由 LabelFree 逐窗核对 | 不做：钻牛角尖，W2 没有独立参照可比 |
| M3 h5py 在 worker 的解释器里能否导入 | 真实读取器在构造时才导入 [C08]；W1 与 R1 走替身分支，从未导入过 | 补：用绑定运行环境的解释器、隔离模式导入一次 |
| M3 H5 的路径、类型与读权限 | W2 只做了 stat | 补：常规文件、当前用户可读（os.access），只看元数据 |
| M3 父目录逐级可遍历、guard_path 细节、worker 身份模拟 | 可读检查已经覆盖实际后果 | 不做 |
| H5 字节摘要是否在 W2 预算 | 规格写明 H5 字节只在授权访问内绑定与核对 [C09] | 同意终审：W2 不算。剩下的风险接受：字节不符记一次 FAILED |
| 真实读取器是否抬高显存（第 4 问） | 终审指出真实读取器路径没有显式的 GPU 分配，增加的是主机内存 | 统筹 CL979 的附带条件没有触发，W5 门槛 7,449 MiB 照旧 [C10]；241 主机可用内存远大于需要，不另设门槛 |
| SHOULD 余量的推导口径 | 终审写报告时没有 W1 的采样；CL979 已按整卡已用量重算 | 无需再做 |
| 第 1、2 节其余 NOTE（畸形掩码、损坏的压缩块、close 抛错、异常类型等） | 都只能在授权读取内才会暴露，冻结入口已按 FAILED 处置 | 不做 |

## 3 给 W2b 的约束（留出线7b 写进对执行会话的派发）

- 只读：解锁文件、登记文件、缓存的 HEADER 与逐窗元数据、H5 的文件系统元数据。不打开 H5，不对 H5 计算摘要，不写访问日志，不改绑定与放行单。
- 必须能失败的情形：把任一系统的解锁摘要换成另一系统的值，或令一个窗口的组名为空或与另一窗口相同，脚本必须报错。
- 交付：脚本、原始输出、三个系统各一行结果。全部通过即补齐 W2；任一不过就停下来报告。

```claims
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C02 | sha | T5\cl975_keyan3_dispatch_w12_final_review\REVIEW_CL975_W12.md | 4c059ad8db4e781883f351188422dc70f7092570812701475646eddfde4a2e6b
C03 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\precheck_w2.py | e2ef951112c2d7bc135d2dd51b246720e9134773b36d17c188b7014cd546dd93
C04 | line | T5\cl977_heldout7b_blindfit_w0_w2\exec\precheck_w2.py | 14 | contains "unlock = json.loads(Path(labels['unlock_path']).read_bytes())"
C05 | line | T5\cl977_heldout7b_blindfit_w0_w2\exec\precheck_w2.py | 17 | contains "registration = Path(unlock['registration_path'])"
C06 | line | T5\cl977_heldout7b_blindfit_w0_w2\exec\precheck_w2.py | 22 | contains "if header['h5_sha256'] != expected_h5:"
C07 | line | T5\cl449_heldout_blind_fit_entry\code\frozen\cl131\cl131\scoring.py | 66 | contains "if meta.get('h5_group'):"
C08 | line | T5\cl449_heldout_blind_fit_entry\code\frozen\cl131\cl131\scoring.py | 60 | contains "import h5py"
C09 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 114 | contains "Bind/verify H5 bytes only within the authorized access."
C10 | sha | T5\cl979_keyan3_check_w5_threshold\CHECK_CL979_W5_THRESHOLD.md | cf7af4f0a91e2c79b6e20c288daa32a76c1ce2c012be6c9eb951a8a70f026ea6
```
