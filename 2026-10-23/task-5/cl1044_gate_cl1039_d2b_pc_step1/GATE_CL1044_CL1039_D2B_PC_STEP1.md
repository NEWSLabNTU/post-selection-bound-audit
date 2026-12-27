# 把关 CL1044：CL1039 第一步（D2-B 入口候选与 PC 合成演练）接受；第二步之前补一处次序，并补上我漏给的 241 读取范围

Tier 1 - 判错的代价：B 段入口带着没演练过的行去读开发标签表，那一次读作废或要重读；恢复途径：本件只涉及候选、PC 合成演练和 241 上配合成标签的 CPU 演练，都可以重做，不打开真实标签表 [N01]。
Action: none

写于 2026-12-12 21:46，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1039_D2_B_PC_r2.md` 的会话（Wayformer nuPlan 线）[C01]。

- **转发即可执行。** 第二步的放行仍是把关 CL1039 里那一条，本件只加一个前置条件和两行读取范围 [C02]。正式读标签没有放行 [N01]。
- **支撑的论文句：** Wayformer 在 nuPlan 开发集上的车日级读数与跨模型的 F1 分层 [N01]。
- **检查纪律 v4** 照旧 [C03]。

## 0 统筹的错

把关 CL1039 的访问块里，241 上我写的是缓存目录，漏了特征目录和折表 [C02]。正式配置第 13、16 行写的特征与折表都在 `wayformer_nuplan_policy31_bind_20261211` 下 [C04][C05]。你的第二步脚本读的正是这两处，是对的 [C06]。本件的访问块补上 [N01]。

## 1 结论

- 报告摘要与来信一致 [C01]。第二次演练的原始输出末尾是通过 [C07]。
- 第一次演练停在替身标记的换行上，没有打开合成数组；改的是你自己的演练脚本，两版和差异都留着，判据没有动 [C08][C09]。接受 [N01]。
- **第一步接受**：B-1 至 B-8 在 PC 全合成输入上成立，范围如报告所写——正式分支、241 上的 nice 与真实规模都没有被这次演练证明 [C01][N01]。

## 2 逐条审过

| 性质 | 证据 | 我的判断 |
|---|---|---|
| B-1 入口行以外不变 | B 入口由生成脚本对 A 入口做八处定点替换得到，A 入口的摘要先核 [C10]；差异我全文读过，改动都在入口、预检和打开标签那几处 [C11]；演练另核了报告器之后的正文相同 [C12] | 成立 [N01] |
| B-2 显式解锁 | 环境变量存在即拒，空串也拒 [C13]；头摘要不符的解锁在内存里被拒 [C14] | 成立；正式分支未在 PC 走到 [N01] |
| B-3 输出目录 | 已有目录被拒，标签打开次数 0 [C15] | 成立 [N01] |
| B-4 输入绑定 | 动作摘要不符被拒，绑定范围外的动作目录被拒，都在打开之前 [C16][C17]；正式模式先核授权、快照与解锁，再看真实表头 [C18] | 成立 [N01] |
| B-5 无标签检查在前 | 参照件缺一个点：返回码 2，打开次数 0 [C19] | 成立，另见第 3 节 [N01] |
| B-6 访问记录 | 打开前写一条只说“请求打开”的记录 [C20] | 成立；正式预留在走查里定 [N01] |
| B-7 日表在比较器之后 | 改一个参照点：返回码 3，没有日表，也没有 F1 [C21][C22] | 成立 [N01] |
| B-8 资源 | 启动脚本里是 nice 19、四线程、不设可见显卡 [C23] | 静态成立；241 上的实测在第二步 [N01] |

## 3 第二步之前补一处（R 性质，不是期望输出）

**车日到分层的一致性检查，现在排在打开标签之后。** 启动链先跑 B 入口，B 入口返回后才读特征里的车日与分层并检查同一车日是否有两个分层 [C24][C25]。这项检查不需要标签，属于 B-5 [C02]。它不过时日表已经写好，F1 也能单独续做，所以不会多读一次；但可预见的失败应当在打开之前暴露 [N01]。

- 要求：这项检查（以及 F1 要用的分层事实的计算）挪到启动 B 入口之前；B 入口和科学代码不改 [N01]。
- 检查要能判为不过的情形：某个车日在特征表里有两个分层，启动链在打开标签之前停下，打开次数为零 [N01]。
- 新文件名，旧版留着；PC 演练在新启动链上重跑一遍，原有各例照旧 [N01]。
- 做完不用等我，接着做第二步；两件事写在同一份第二步报告里 [N01]。

## 4 第二步（241 CPU，合成标签）

- 准备脚本和启动脚本我全文读过 [C06][C26]。它先核拟合的 EXIT.json 返回码为 0，再核特征清单、Δ 锁和运行包清单，写入都在一次性的新目录下 [C27][C06]。
- 写之前看一眼脚本打印的 /home 可用空间：比你估的写入量还小就停下，报告里写估的量和看到的量 [C26][N01]。
- 报告里请给：各段耗时（特征核对、六份动作重建、标签表打开与验证、报告器、比较器、F1），用来估真读一次要多久 [N01]。
- 拟合日志里“实际加载的标签模块摘要”那一行你没有找到，报告写得对：清单来源不能当装载回执 [C01]。第二步里 B 入口自己会核已加载模块的摘要，把那一行原样贴进报告 [C28]。

## 5 正式读取之前还差什么

- 你：第二步报告 [N01]。
- 我：走查、证据清单和设计页，然后是放行草稿，交负责人签字；跨族终审在签字之前 [N01]。
- 报告里的三个回答我记下了：拟合的预留是 PC 访问日志的第 88 条；真读耗时要等第二步；F1 的分层取自特征表的车日与分层两列 [C01]。这三条我没有另核 [N01]。

## 6 照旧的规矩

- 本件旁边要有 CLAIMS 文件，末行是 RESULT: PASS，记录的摘要等于你收到的字节；否则停下。第 2、3 节哪一条与文件矛盾，指出文件与行，那一条先不做 [N01]。
- 交付末尾附 claims 块并通过 commit_gate。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。
- 把关 CL1039 的访问块与第 5 节各条继续有效，本件只加不减 [C02]。
- 我读了：报告、验收计划 r2、第二次演练输出、第一次演练输出的末尾、入口 `d2_b_entry.py`、差异、生成脚本、启动脚本两份、启动链、演练脚本 r2、第二步准备脚本 [C01][C29][C07][C08][C18][C11][C10][C23][C26][C24][C12][C06]。
- 没读：`d2_dayseries_b.py` 的全文（它等于我读过的 A 入口加上面的差异）；`d2_f1.py`（摘要与 A 段时相同的那份）；合成根里的产物 [C30][C31]。

```access
READ   | pc  | T5\cl1044_gate_cl1039_d2b_pc_step1
READ   | pc  | T5\cl1039_gate_cl1029_d2a_and_d2b_entry_build
READ   | pc  | T5\wayformer_posttraining_ports\policy31
WRITE  | pc  | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\*
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/folds.csv
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_fit_cl1019_a01
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/fits/own_base
WRITE  | 241 | /home/thsxw/cl788/wayformer_nuplan_postfit_cl1025
FORBID | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/labels
```

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1039_D2_B_PC_r2.md | 1d63b2311bd88121483509128efae2bdee1b58e2109c481d3f60ca1a00e4c1fb
C02 | sha | T5\cl1039_gate_cl1029_d2a_and_d2b_entry_build\GATE_CL1039_D2A_ACCEPT_AND_D2B_ENTRY_BUILD.md | 1786331251cc923d9a30651ac10d65af27c36f3252ad4f4d441cf746f60973bd
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | line | T5\wayformer_posttraining_ports\policy31\bindings_20261211\FORMAL_PROFILE_CANDIDATE.json | 13 | contains "/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features"
C05 | line | T5\wayformer_posttraining_ports\policy31\bindings_20261211\FORMAL_PROFILE_CANDIDATE.json | 16 | contains "/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/folds.csv"
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\prepare_d2_b_host_synthetic.py | a93640eb606d8af89a70fd19f02bdff1e1707a88122226cee9761c721826de9a
C07 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\CL1039_D2_B_PC02.txt | regex ^CL1039_PC_CANDIDATE_PASS$ | exactly 1
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\CL1039_D2_B_PC01.txt | 8563025fcbb7f36514b5fc7191d852344a902db53c8b6624b353e684d97993a8
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\CL1039_PC01_TO_PC02_actual.diff | 1b224dceb92960890e7ae68d3fa39ebbc0c8809688c35ad8eeb1610c264b6bc3
C10 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\build_d2_b_cl1039.py | 5 | contains "3fe15465844e607280484c9a1c412cd46984a333a8cdc69d30c0c404812d96ea"
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\DIFF_CL1039_D2A_TO_D2B.diff | 659349bffdc97b6baccc7a9d79570f5ff87f834364066fc7ec812448fb0635fd
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\rehearse_d2_b_cl1039_r2.py | 41597cea84b55762ef1c4d857dc526e2c36c075bfff970f0302db96ed9cc0b12
C13 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\CL1039_D2_B_PC02.txt | 28 | contains "B2_environment observed 1 0"
C14 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\CL1039_D2_B_PC02.txt | 38 | contains "B2 wrong header in memory refused"
C15 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\CL1039_D2_B_PC02.txt | 18 | contains "B3_exists observed 1 0"
C16 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\CL1039_D2_B_PC02.txt | 39 | contains "B4_digest observed 1 0"
C17 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\CL1039_D2_B_PC02.txt | 51 | contains "B4_other_root observed 1 0"
C18 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_b_entry.py | 104 | contains "Authorize before even inspecting a real header"
C19 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\CL1039_D2_B_PC02.txt | 63 | contains "B5_missing observed 2 0 expected 2 0"
C20 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_b_entry.py | 158 | contains "this record does not assert a payload was read"
C21 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\CL1039_D2_B_PC02.txt | 67 | contains "B7_compare observed 3 1 expected 3 1"
C22 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\rehearse_d2_b_cl1039_r2.py | 88 | contains "assert not (stop/'day_table.csv').exists()"
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\run_d2_b_cl1039.sh | a5e99183e8e37926037be777b87065c5c7822a76655d375d0ffdfa19bb862ed7
C24 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\run_d2_b_chain.py | 17 | contains "d2_dayseries_b.py"
C25 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\run_d2_b_chain.py | 23 | contains "multiple strata for a vehicle-day"
C26 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\run_d2_b_host_synthetic_cl1039.sh | df4df53696a438b9e7d285b1df2967de92f53f332f92d0df12bb16503ed64861
C27 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\prepare_d2_b_host_synthetic.py | 14 | contains "wayformer_nuplan_policy31_fit_cl1019_a01/EXIT.json"
C28 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_b_entry.py | 154 | contains "loaded module SHA mismatch"
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\ACCEPTANCE_D2_B_CL1039_PC_r2.md | b84d582f9138773451f6923ea8752ee677d9134124b2d7ccd5e3ce59abd79cc1
C30 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_dayseries_b.py | 0b72c4173a2474228020a67d6c40d2221bef75eff82b4a0e8d8c7264260d4bf5
C31 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_f1.py | 03de7b7f54462eea32d46540de4442c8c569fe88fd8efb574e8a81208d31a1a7
N01 | nocode | 统筹的把关结论、决定、要求、范围与阅读说明
```
