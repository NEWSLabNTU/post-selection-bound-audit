# 派发 CL995：盲终拟合封存摘要推送（三份回执、放行文件、绑定、签署，带外部时间戳）

Tier 3 - 推送不可收回；写错的代价是推上去的字节与签署、回执不同，或推送晚于 7b 与任何留出集读取；恢复途径：推错由后一次推送点名更正，不改历史。
Action: push push_cl995.py [C01]
写于 2026-12-06 20:54，会话「留出线7b」。收件方：交付了 `T5\cl984_heldout7b_blindfit_real_run\exec\REPORT_CL984.md` 的执行会话 [C02]。依据：O2 裁定要求封存摘要随外部时间戳推送 [C03]；CL984 把关记录接受三个系统的交付 [C04]；推送路径的 WALK 与证据清单 [C05][C06]。[N01]

**负责人把本派发发出，即构成他对这次推送的批准，包括清单所列 14 个文件的确切字节。** [N01]

输入：准备好的文件夹 `T5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06\`（14 个文件加清单），本地仓库当前 HEAD。写出：仓库里一个新文件夹、一次提交、一次推送；脚本旁的报告与新克隆的 verify 文件夹。下游：7b 凭据第 3、4、11 项引用本次提交。花费：服务器无，不读任何标签或数据。[N01]

```access
READ   | pc | T5\cl995_push_blindfit_seals
WRITE  | pc | T5\cl995_push_blindfit_seals\REPORT_CL995_PUSH.md
WRITE  | pc | T5\cl995_push_blindfit_seals\verify
WRITE  | pc | T5\cl141_timestamp_repo\repo
RUN    | pc | T5\cl995_push_blindfit_seals\push_cl995.py
FORBID | 241 | *
FORBID | 243 | *
```

## 1 要做的事

第 0 步：脚本摘要等于 C01；本派发旁的 CLAIMS 回执末行是 PASS 且记录的摘要等于你收到的字节；清单摘要等于 C07。不符即停。[N01]

1. 在 PC 上用本机已配置的 git 运行 `python push_cl995.py --check-only`。它什么也不改。报告“all pre-checks passed”才继续。[N01]
2. 不带参数运行 `python push_cl995.py`。脚本依次：核源文件夹清单（14 行、文件数 15、7 个绑定文件摘要）；核仓库配置、干净状态、目标文件夹不存在；核 ef4f62c8 是 HEAD 的祖先且其后提交只新增文件；拉取，远端若更新且只新增文件则快进，否则停；复制、复核、暂存（恰好 15 个新增）；用固定两行信息提交；普通推送；拉取核远端等于新提交；新克隆后逐行复核 [C01][C05]。
3. 回报：40 位提交哈希与提交时刻、推送输出末几行、脚本写出的 REPORT_CL995_PUSH.md 全文。[N01]

脚本体取自 12-05 成功运行的 CL945 推送脚本，改动只在常量与起点条件（固定父提交改为祖先检查加只新增的快进）[C08]。[N01]

## 2 约束

- 只运行这个脚本。不手动执行任何改动仓库的 git 命令；不用 force、amend、rebase、reset；不建分支、标签或 PR；不改全局配置，不新建 token，不把凭据写进任何文件或输出。[N01]
- 脚本任何一处停下：报告停的消息，停止。不修复、不换凭据重试、不改脚本、文件夹或仓库。不要改一个失败的核对直到它通过。[N01]
- 唯一预先授权的例外：第 149 行推送因网络原因被拒（不是要求登录、不是被远端拒绝历史），可对同一提交手动再执行一次 `git push origin HEAD`，然后照常报告；再失败即停 [C09]。[N01]
- 要求登录或凭据时停下报告。不改任何文件的换行或编码。[N01]
- 不连服务器。不打开名字含 truth、sealed、封存、confirmation、judgement 的路径，不打开开发集访问日志。[N01]
- 提交时刻要紧：推送后尽快回报。看不懂就经负责人问，不要猜。[N01]

```claims
C01 | exec | T5\cl995_push_blindfit_seals\push_cl995.py | 92b3f0dfba277fcd3a6845326db07d1f296136dd61811db2b823bf1b97acbdf3
C02 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\REPORT_CL984.md | fcf809ab432c148d9e7b8a165d58a166e72da7ba99c09bf805d56cbdb3dbead3
C03 | line | T5\cl445_gate_spec_v0_2_survey_wayformer_plan\RULINGS_2026-11-21_0008_wayformer_womd_o2_o4.md | 13 | contains "摘要推送时间戳"
C04 | sha | T5\cl984_heldout7b_blindfit_real_run\GATE_CL984_DELIVERY.md | 3470a88a641488e3374bb0cdb92f93f9b5d8f5ec2ac8bd63ed8c007c99c32edc
C05 | sha | T5\cl995_push_blindfit_seals\WALK_CL995_PUSH_20261206.md | 906e7ee8381f44090b48739e9cd3a89bb81bba95ba35079a26fa3b4cbb29e856
C06 | sha | T5\cl995_push_blindfit_seals\EVIDENCE_CL995_PUSH_20261206.md | aa13c1537a1968feaf78d33f56c7141a8f5aaf8572dc984ef00e05025c72952d
C07 | sha | T5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06\SHA256SUMS_push_cl995.txt | dcb5ddcff30bc4a7cc41bc73caf374fbe3d96be40918315e12a3824750c70553
C08 | sha | T5\cl945_keyan2_womd_addendum05_erratum01_freeze\push_cl945.py | 3629d7ae25393928931e77b4985dd2f75d47b8c415695df4e0f6fcd1fcc3f0e8
C09 | line | T5\cl995_push_blindfit_seals\push_cl995.py | 149 | contains "out, r = git('push', 'origin', 'HEAD', ok=False)"
N01 | nocode | scope, steps and constraints of a fixed-script push; the script carries the exec claim
```
