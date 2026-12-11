# 派发 CL998：7b 批准记录与签署存档推送（带外部时间戳，在受保护构建开始之前）

Tier 3 - 推送不可收回；写错的代价是推上去的字节与签署不同，或推送晚于受保护构建；恢复途径：推错由后一次推送点名更正，不改历史。
Action: push push_cl998.py [C01]
写于 2026-12-06 23:21，会话「留出线7b」。收件方：执行了 CL995 推送、交付 `T5\cl995_push_blindfit_seals\REPORT_CL995_PUSH.md` 的执行会话 [C02]。依据：负责人 23:12 签 7b [C03]；23:17 要求已签批准记录和签署存档随下一次推送加时间戳，在受保护构建开始之前完成 [C04]。[N01]

**负责人把本派发发出，即构成他对这次推送的批准，包括清单所列 13 个文件的确切字节。** [N01]

输入：准备好的文件夹 `T5\cl998_push_7b_approval\staging\push_cl998_2026-12-06\`（13 个文件加清单），本地仓库当前 HEAD。写出：仓库里一个新文件夹、一次提交、一次推送；脚本旁的报告与新克隆的 verify 文件夹。花费：服务器无，不读任何标签或数据。[N01]

脚本体与 CL995 推送脚本相同，只改常量 [C05]；CL995 的走查与证据清单对本脚本的控制流照样适用 [C06][C07]，那次在同一仓库上成功推送并新克隆复核 [C08]。[N01]

```access
READ   | pc | T5\cl998_push_7b_approval
WRITE  | pc | T5\cl998_push_7b_approval\REPORT_CL998_PUSH.md
WRITE  | pc | T5\cl998_push_7b_approval\verify
WRITE  | pc | T5\cl141_timestamp_repo\repo
RUN    | pc | T5\cl998_push_7b_approval\push_cl998.py
FORBID | 241 | *
FORBID | 243 | *
```

## 1 要做的事

第 0 步：脚本摘要等于 C01；本派发旁的 CLAIMS 回执末行是 PASS 且记录的摘要等于你收到的字节；清单摘要等于 C09。不符即停。[N01]

1. 在 PC 上运行 `python push_cl998.py --check-only`，报告 all pre-checks passed 才继续 [C01]。
2. 不带参数运行 `python push_cl998.py`：核清单 13 行与 3 个签署文件摘要、仓库干净、e552bae0 是 HEAD 的祖先且其后只新增，拉取后必要时只新增快进，复制、暂存恰好 14 个新增、提交、普通推送、远端核对、新克隆逐行复核 [C01][C06]。
3. 回报：40 位提交哈希与提交时刻、推送输出末几行、REPORT_CL998_PUSH.md 全文。[N01]

## 2 约束

- 只运行这个脚本。不手动执行任何改动仓库的 git 命令；不用 force、amend、rebase、reset；不建分支、标签或 PR；不改全局配置，不新建 token，不把凭据写进任何文件或输出。[N01]
- 脚本任何一处停下：报告停的消息，停止；不修复、不换凭据重试、不改脚本、文件夹或仓库；不要改一个失败的核对直到它通过。唯一例外：推送因网络原因被拒（不是要求登录、不是远端拒绝历史），可对同一提交再执行一次 `git push origin HEAD`，再失败即停 [C10]。[N01]
- 不连服务器。不打开名字含 truth、真值、sealed、封存、confirmation、judgement 的路径（清单里摘录文件只含它们的摘要行，不要另去找原文件）。看不懂就经负责人问，不要猜。[N01]

```claims
C01 | exec | T5\cl998_push_7b_approval\push_cl998.py | 0d0eb7fe2eca80520b7bbe57ca75398570676b515040fe7d94806f8a5e01a5f5
C02 | sha | T5\cl995_push_blindfit_seals\REPORT_CL995_PUSH.md | 9505dcd425fa683ee2ec2ce1d44a5913647fce92e83ed61d9cf47c41dc249257
C03 | sha | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_SIGNED.md | 14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a
C04 | ruling | T5\cl998_push_7b_approval\OWNER_MESSAGE_2026-12-06_2317.txt | 2 | contains "已签批准记录和签署存档随下一次推送加时间戳，在受保护构建开始之前完成"
C05 | sha | T5\cl995_push_blindfit_seals\push_cl995.py | 92b3f0dfba277fcd3a6845326db07d1f296136dd61811db2b823bf1b97acbdf3
C06 | sha | T5\cl995_push_blindfit_seals\WALK_CL995_PUSH_20261206.md | 906e7ee8381f44090b48739e9cd3a89bb81bba95ba35079a26fa3b4cbb29e856
C07 | sha | T5\cl995_push_blindfit_seals\EVIDENCE_CL995_PUSH_20261206.md | aa13c1537a1968feaf78d33f56c7141a8f5aaf8572dc984ef00e05025c72952d
C08 | sha | T5\cl995_push_blindfit_seals\GATE_CL995_PUSH.md | 118090ddab274addd57654de8228c07df4efae0e42c2758eecb7057fa38ff0b9
C09 | sha | T5\cl998_push_7b_approval\staging\push_cl998_2026-12-06\SHA256SUMS_push_cl998.txt | 1ac9dc71a7ed36ff3b87142ff60a3e7e92e523b29819809a852c78fd4f4f89a3
C10 | line | T5\cl998_push_7b_approval\push_cl998.py | 145 | contains "out, r = git('push', 'origin', 'HEAD', ok=False)"
N01 | nocode | scope, steps and constraints of a fixed-script push; the script carries the exec claim
```
