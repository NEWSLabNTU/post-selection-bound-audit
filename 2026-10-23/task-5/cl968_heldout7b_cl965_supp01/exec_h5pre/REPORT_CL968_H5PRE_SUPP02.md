# 补充 02 交付（CL968 留出 H5 前提只读检查）：三个候选根下 dev 的数据库文件一个都不在，按补充停下

Tier 1 - 写错的代价是 7b 凭据第 9 项把场景转换的数据来源写错；恢复途径是按本文所列 SSH 记录与原始输出重核，或换一个候选根重跑同一脚本。
Action: none
写于 2026-12-05 17:56，执行会话「留出H5前提」。补充 02 [C01]，前一份交付是补充 01 的报告 [C04]。交给「留出线7b」把关。[N01]

## 0 第 0 步

- 补充旁的 `CLAIMS_SUPPLEMENT_02_CL968_H5_PRECHECK.txt` 最后一行是 `RESULT: PASS`，记录的填时后摘要等于我收到的补充摘要 [C02][C03][C01]。[N01]
- 与补充前提不符的文件：补充第 2 节第 2 条按“dev 146 段录制各自的 member_path”设计，计数范围写作 0 至 146 [C05][C06]。dev 清单 `dev2915.cbound.json` 里 146 段录制共用了 1273 个不同的 `member_path`，每段 1 至 20 个数据库文件 [C07][C14][C08]。我的第一版生成脚本按 146 个路径检查，在这里停下，没有生成任何要发送的文件 [C09][C10]。[N01]
- 我的处理（工程修正，不改补充的判定规则）：脚本带上全部 1273 个路径，每个路径只配一个录制序号 1 至 146、不带录制名；对每个候选根同时报“在的文件数（0 至 1273）”和“全部文件都在的录制数（0 至 146）”，补充的判定规则用在录制数上 [C11]。理由写在新文件开头，第一版保留 [C12][C13]。如果把关方认为应改按每段录制取一个路径，只需在同一份输出上看“至少有一个文件在的录制数”，本轮三个根这一栏也都是 0 [C52][C53][C54]。[N01]
- 补充列的是要读的项目，没有列验收性质，所以本次没有验收计划。[N01]

## 1 结果：三个候选根都是 0（SSH #5895，243 时钟 17:49:36）

- 发送前的检查：脚本带的清单 1273 行、录制序号 146 个、形状不符 0 行 [C16]；录制名过滤的服务器端自检 PASS [C15]。[N01]
- `data/raw/nuplan`：在的文件 0 of 1273，全部文件都在的录制 0 of 146 [C17][C49]。[N01]
- `extracted/nuplan-v1.1/trainval`：0 of 1273，0 of 146 [C18][C50]。[N01]
- `data/extracted`：0 of 1273，0 of 146 [C19][C51]。[N01]
- 三个根的阴性对照（一个合成的不存在路径）都是 0 [C55][C56][C57]。没有一个根是 146 [C20]，按补充“若没有一个是 146，或不止一个，停下报告各自的个数” [C06]，脚本在这里停下 [C21]：第 2 节第 4 条的分片计数、第 5 条的地图文件检查都没有做。[N02]
- 这个 0 不是脚本读错路径造成的，依据是本机替身演练：同一份脚本在替身树上，全部文件都在的根报 1273 与 146 并被选中，少一个文件的根报 1272 与 145，两个根都齐时停下；17 项检查 0 项失败 [C22][C23][C24]。演练不能排除 243 上的差别（如权限），这一点未查。[N03]

## 2 可能的下一步（我的提议，待定）

1. 项目根本身 `/mnt/disk1/thsxw/unitraj_av2_v1`：清单里的路径以 `data/cache/` 开头，而项目根下有 `data/cache` 目录 [C25]。同一份脚本把它加为第四个候选即可，只报个数。第 2 轮的目录列表只列真目录，若分片目录是符号链接就不会出现在那里；`[ -f ]` 会跟随链接。[N02]
2. 10-23 启动 Task D 转换那次运行的本机记录（`research_execution_2026-10-23`，不在读取范围内，未打开）；启动命令若被记下，`--dbroot` 就在里面。[N02]
3. 数据库文件在 10-23 之后被移走或删掉也是一种可能；那样的话第 1 条也会是 0，只能靠第 2 条的记录。[N03]

## 3 申报与工程记录

- **dev 录制名随脚本发到了 243**：按补充第 2 节第 2 条，1273 个 dev 路径写在脚本的 here-document 里，SSH 包装器把脚本原样存在本机的 `ssh_log\5895_10.4.42.243\request.txt`；这是开发集。输出里没有任何路径或名字：事后统计形如录制名的片段为 0 [C26]。[N01]
- **分片名的打印规则**：补充只放行 `train_*`、`val_*`、`test_*`、`mini_*` [C27]。dev 清单里有一个叫 `test`（不带下划线）的分片，13 段录制 [C28]；照字面它属于“其余名字只计数”。本轮没走到分片计数，这条没有生效；下一轮若走到，`test` 会被计入“其余”，请把关方定是否放行。[N02]
- **本机演练第一版跑得太慢，被我停掉**：第一版逐个文件起进程建替身树，10 分钟建了约 955 个文件；我用 TaskStop 停掉后台任务，又在本机 `kill` 了它留下的两个 bash 子进程（我自己的演练进程，不在服务器上）。它的输出文件是空的 [C29]。第二版只改建树方式（批量 mkdir/touch），检查项不变，开头写明理由 [C30]。[N01]
- 每次 SSH 先执行 `nvidia-smi` 与 `free -g`：243 的 GPU 上有别人的负载（15269 MiB，38%）[C31][C32]。服务器上没有写入。[N01]
- SSH 记录的请求摘要等于本机脚本摘要，rc 0 [C33][C34]。#5891 至 #5894 是其他会话对 241 的调用，不是我的。[N01]
- 241 没有连接（本件访问块禁止）。没有用子代理或工作流。[N01]

## 4 前提文件节

底单由共用扫描脚本生成：`records\scan_session_03.txt`，覆盖从读补充 02 起的 38 次工具调用 [C35]。之后的调用不在其中。[N01]

| 行 | 标记 | 支撑 |
|---|---|---|
| 补充 02 与其回执 | 前提 | 第 0 节；若不同，第 0 节结论不成立 [N01] |
| `cl133...\deploy\inputs\dev2915.cbound.json` | 前提 | 清单的来源；若不同，第 1 节的计数对象不同 [N01] |
| `scripts\make_r5b_script.py` 的输出 `records\make_r5b_01.txt` 与生成的清单、脚本 | 前提 | 第 0、1 节 [N01] |
| SSH #5895（`records\r5b_243_console.txt`） | 前提 | 第 1 节 [N01] |
| `records\rehearse_r5b_local_02.txt` | 前提 | 第 1 节最后一条 [N01] |
| `records\r2_243_console.txt` 第 2 节第 1 条引用的那一行（约定不再打开的一段之外） | 前提 | 第 2 节第 1 条 [N01] |
| 补充 01 的报告 | 背景 | 候选根的出处 [N01] |
| `ssh_log.py`、`scan_session.py`、`scan_rec_tokens.py`、提交检查工具 | 工具 | SSH、扫描、提交检查 [N01] |

应有却不存在：dev 转换实际用的根目录（三个候选下都没有 dev 的数据库文件）。[N02]

## 5 破坏性命令扫描

扫描标出 15 次调用 [C35]：写本任务 `scripts\` 下的新文件、把输出重定向到 `records\` 下的新文件、发送 SSH，以及上面申报的一次本机 `kill`。演练替身树建在本机临时目录。没有删除，没有改动交付过的文件。[N01]

## 6 文件

- 脚本：`scripts\r5_243_dev_root.sh.in` [C36]，`scripts\make_r5_script.py` [C37]（第一版，未生成输出）；`scripts\r5b_243_dev_root.sh.in` [C38]，`scripts\make_r5b_script.py` [C39]，生成的 `scripts\dev1273_member_paths.txt` [C40] 与发送的 `scripts\r5b_243_dev_root.sh` [C41]；演练 `scripts\rehearse_r5b_local.sh` [C42]（第一版，已停）与 `scripts\rehearse_r5b_local_b.sh` [C43]。[N01]
- 原始输出：`records\r5b_243_console.txt` [C44]；SSH 记录 #5895 在 `cl131_post_seed2_tools\phase_b\ssh_log\`。[N01]
- 检查输出：`records\make_r5_01.txt` [C45]，`records\make_r5b_01.txt` [C46]，`records\rehearse_r5b_local_01.txt`（空）[C29]，`records\rehearse_r5b_local_02.txt` [C47]，`records\scan_rec_tokens_02.txt` [C48]，`records\scan_session_03.txt` [C35]。[N01]

本报告交付后停下，等把关方的决定。[N01]

SUPERSEDED-OK make_r5_script.py 有意绑定第一版，它是第 0 节所述停下的出处；生成以 make_r5b_script.py 为准
SUPERSEDED-OK rehearse_r5b_local.sh 有意绑定第一版，它是第 3 节申报的被停演练；演练以 rehearse_r5b_local_b.sh 为准
SUPERSEDED-OK rehearse_r5b_local_01.txt 第一版演练的空输出，作为第 3 节申报的证据；结果以 rehearse_r5b_local_02.txt 为准
SUPERSEDED-OK make_r5_01.txt 第一版生成的停止输出，作为第 0 节的证据；生成以 make_r5b_01.txt 为准

```claims
C01 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_02_CL968_H5_PRECHECK.md | 29ede38987f246e3e078fca59f2a76eac734c354fbc3a76465ad2294f811c4d0
C02 | line | T5\cl968_heldout7b_cl965_supp01\CLAIMS_SUPPLEMENT_02_CL968_H5_PRECHECK.txt | 2 | contains "draft sha256 after fill: 29ede38987f246e3e078fca59f2a76eac734c354fbc3a76465ad2294f811c4d0"
C03 | line | T5\cl968_heldout7b_cl965_supp01\CLAIMS_SUPPLEMENT_02_CL968_H5_PRECHECK.txt | 14 | contains "RESULT: PASS"
C04 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP01.md | 4911acc3848eba4a7e40389168fe14752767651e1f9c24f489194a5fe3c20db0
C05 | line | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_02_CL968_H5_PRECHECK.md | 16 | contains "取出 dev 146 段录制各自的"
C06 | line | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_02_CL968_H5_PRECHECK.md | 17 | contains "若没有一个是 146，或不止一个，停下报告各自的个数"
C07 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\make_r5b_01.txt | 1 | contains "distinct recording_id: 146 (expected 146)"
C08 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\make_r5b_01.txt | 2 | contains "files per recording: min 1, max 20"
C09 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\make_r5_01.txt | 1 | contains "distinct: 1273 (expected 146)"
C10 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\make_r5_01.txt | 2 | contains "STOP: dev list check failed"
C11 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r5b_243_dev_root.sh | 7 | contains "decision rule is applied to the recording count"
C12 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r5b_243_dev_root.sh | 3 | contains "Revision b of r5_243_dev_root.sh.in (never sent)"
C13 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\make_r5b_script.py | 1 | contains "Revision b of make_r5_script.py"
C15 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r5b_243_console.txt | 5 | contains "SELFTEST PASS"
C16 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r5b_243_console.txt | 15 | contains "lines 1273 (expected 1273), recording indices 146 (expected 146)"
C17 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r5b_243_console.txt | 18 | contains "root data/raw/nuplan: files present 0 of 1273"
C18 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r5b_243_console.txt | 20 | contains "root extracted/nuplan-v1.1/trainval: files present 0 of 1273"
C19 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r5b_243_console.txt | 22 | contains "root data/extracted: files present 0 of 1273"
C20 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r5b_243_console.txt | 24 | contains "roots with 146 of 146 recordings: 0"
C21 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r5b_243_console.txt | 26 | contains "no single root holds all 146: stop after counts"
C22 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_r5b_local_02.txt | 4 | contains "PASS rootA"
C23 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_r5b_local_02.txt | 17 | contains "PASS stop"
C24 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_r5b_local_02.txt | 19 | contains "failures: 0"
C25 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r2_243_console.txt | 314 | contains "/mnt/disk1/thsxw/unitraj_av2_v1/data/cache"
C26 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_rec_tokens_02.txt | 4 | contains "files: 2, failures: 0"
C27 | line | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_02_CL968_H5_PRECHECK.md | 18 | contains "train_*`、`val_*`、`test_*`、`mini_*"
C28 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\make_r5b_01.txt | 3 | contains "dev list shard test: 104 files, 13 recordings"
C29 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_r5b_local_01.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C30 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\rehearse_r5b_local_b.sh | 2 | contains "Revision b of rehearse_r5b_local.sh"
C31 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r5b_243_console.txt | 9 | contains "15269 MiB, 32607 MiB, 38 %"
C32 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r5b_243_console.txt | 12 | contains "Mem:              60"
C33 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\5895_10.4.42.243\meta.json | 5 | contains "0c6aa8152aa34fd51ecdbc5f211a7d024f1c92d46cf3e226b392abeff18e0e4b"
C34 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r5b_243_console.txt | 29 | contains "#5895 host=10.4.42.243 rc=0"
C35 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_session_03.txt | 7f63c19311ec5ca17729ac3e958ffb50338c88b68c4f695dbaecf6a1be4d2d47
C36 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r5_243_dev_root.sh.in | 5689681623f9990867ac28bc7b05813362a2cad34232dc89adf4a6a94a49f212
C37 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\make_r5_script.py | edecb194c4b499c3c5370bbd82a31b641ac4efcb35cb8eeda17c1f9f6a039e0f
C38 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r5b_243_dev_root.sh.in | 9d2df136111df483886c0fab6b0df7d13c740dabdb89b8b1859357171f30992d
C39 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\make_r5b_script.py | 468af823d40a0ce2ba054f3593362b394f016f65a3070dd6b930eefb40ae8b33
C40 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\dev1273_member_paths.txt | ccba894776d6cd46f272721884048cc82174b3214455be78d504d33b9452b80c
C41 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r5b_243_dev_root.sh | 0c6aa8152aa34fd51ecdbc5f211a7d024f1c92d46cf3e226b392abeff18e0e4b
C42 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\rehearse_r5b_local.sh | 0239f2795fbc2104c849550158df810946f2a34544bdbb4f1058811f33c73ed0
C43 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\rehearse_r5b_local_b.sh | 4f6b45a79b8104406b9cd88029ff0d213031dd03be28e011fed641ae3ef02f3b
C44 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r5b_243_console.txt | 00a3ae4b50f22e9f5251f73b9a24e2e30553c5302e7248f028253bdd2da83f93
C45 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\make_r5_01.txt | 8d717b7c5d8ebfc5641804b60298b373c1e89cbf34eb219e175bdf59c66d4963
C46 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\make_r5b_01.txt | 17baec94b51aa80020924401e6c530d6c9a29887821dc60ae79f1409ab3e0113
C47 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_r5b_local_02.txt | 41fbca7f48ea4e43d9629cf3c6b1b1dccf3d26940c700b1c723ba6f09956cca0
C48 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_rec_tokens_02.txt | b1d56232b044f924d500bd03a45a7726facbc0d18b95d457c4717c01b200f069
C14 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\make_r5b_01.txt | 1 | contains "distinct member_path: 1273 (expected 1273)"
C49 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r5b_243_console.txt | 18 | contains "recordings with all files present 0 of 146"
C50 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r5b_243_console.txt | 20 | contains "recordings with all files present 0 of 146"
C51 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r5b_243_console.txt | 22 | contains "recordings with all files present 0 of 146"
C52 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r5b_243_console.txt | 18 | contains "recordings with any file present 0 of 146"
C53 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r5b_243_console.txt | 20 | contains "recordings with any file present 0 of 146"
C54 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r5b_243_console.txt | 22 | contains "recordings with any file present 0 of 146"
C55 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r5b_243_console.txt | 18 | contains "found: 0 (expected 0)"
C56 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r5b_243_console.txt | 20 | contains "found: 0 (expected 0)"
C57 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r5b_243_console.txt | 22 | contains "found: 0 (expected 0)"
N01 | nocode | 执行方的读数出处、申报与工作记录；不是对代码行为的断言
N02 | nocode | 停下的位置、未做的项与执行方提议的下一步；不是对代码行为的断言
N03 | nocode | 由演练与时间推出的判断，标为推断或未查
```
