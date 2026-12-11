# CL765 M_Y 训练终态原件交付

Tier 1
Action: read-only
Written 2026-11-29 09:56 UTC+08

**结论。** 241 单次只读取回 #3131 于 11 月 29 日台北 09:55:10–09:55:12 返回 0。三份原件保存于 `originals_3131`，首次本机复核 PASS。M_Y 终态为 `completed_finished`，结果为 `finished`，100 轮共 411,100 步，与 #3130 一致 [C03][C04][C05][C06][C07][C10][C13]。

| 原件 | 字节数 | SHA-256 |
|---|---:|---|
| terminal.json | 822 | `f127abe6d512ffb6fff3db580389e2f04349dc697654d17bb0114a17805a61ae` [C07] |
| run_record.json | 52,445 | `13ebe8d65664a25d30fea01a75c70d24b6175bdafa90ab8820d4852e31cfd03b` [C08] |
| RUN_LINEAGE.jsonl | 65,129 | `c641300e5f3cb133f7aeb1c01a688977ca75e525e8dff95ef66bd1f75b8e2da3` [C09] |

P2/T1 原记录已在本机 `cl417_exposure_retraining/lists/P1_P2_RESULT.json`，SHA-256 `3012b9d0b12479edce7cc24c6979d44719cb14564dc1169c60038ee531fb467d`。其中训练样本数 M_X 529,498、M_Y 526,206，`r_samples` 为 `823/131963`；计划更新数为 413,700 和 411,100，`r_steps` 为 `13/2062` [C16][C24]。

## 第 2 节两句回答

- 甲。已有登记的 `cmp_smoke_cl612_241.sh`（SHA-256 `d7a272705519bc033d948c81a6153621e52d82a35e9d429b3e17794e66c39972`）及 `judge_smoke_cl612_r2.py`（SHA-256 `53f5e4d0c4d9a75bafb6d67dc9716bc473d195dd4d2c5bbd24201fc98a8d5775`）验收 M_Y 前 73 行步日志与暴露日志，`cl131_post_seed2_tools/phase_b/ssh_log/3040_10.4.42.241/stdout.txt`（SHA-256 `33de72eb9c117bed7cefcdf6d63cd22cf2d4a5c3130a7f80ab3235702a9cdb91`）及 `cl650_cl417_my_launched/comparison_r4_smoke_3040/judge_stdout.txt`（SHA-256 `0e3bc6ce1d31fe2cf8b8036a943e1aa2af9d616f664eb9a847929f5ae250e4d2`）记录 `ALL_HOLD`，已核材料中没有全程验收记录 [C17][C18][C19][C20]。
- 乙。原值为 `"disturbed": true`，`"affected_epochs": {"1": ["433382", "566744"], "between_or_outside_epochs": ["3162412", "433382", "566744"]}` [C07]。

## 第 3 节本机复核

| 性质 | 首次实件结果 |
|---|---|
| 传输完整 | 三件字节数与远端 SHA 匹配。SSH 请求、stdout、stderr 摘要及 rc 自洽 [C05][C06][C10][C13][C28] |
| 终态一致 | `completed_finished`、`finished` 与 #3130 一致 [C03][C07][C13] |
| 身份一致 | `run_record.json` 身份为 `cl417-my-s20261007-v3`，原件路径、唯一 `run_start` 及 #3130 绑定同一个 native ID `7c6db4d36cb24edea677b09ab14d1b18` [C03][C08][C09][C13] |
| 检查点记录完整 | 1–100 轮各一条，每轮 4,111 步，各轮累计步数及 64 位摘要字段均通过 [C09][C13] |
| 末轮摘要一致 | 两份原件的末轮路径、步数和摘要相合，摘要原值见首次输出 [C07][C09][C13] |
| lineage 末尾完整 | 最后一字节为换行，JSONL 全文通过解析 [C09][C13] |

验收计划与脚本先固定摘要再运行。替身的一个正例和 12 个单项反例均得到预期结果，实件首次输出另存 [C12][C13][C14][C15]。

## 第 0 步与前提清单

派发摘要与相邻 PASS 相合。#3130 的原输出和回执摘要匹配，未见与取回理由冲突的已有记录 [C01][C02][C03][C04][C26]。

| 角色 | 支撑项及路径 |
|---|---|
| 前提 | #3130 stdout 与 meta 绑定正式实例、步数和终态 [C03][C04] |
| 前提 | #3131 的原始请求、stdout 第 1–4 行、stderr 和回执绑定连接与三件原始字节 [C05][C06][C10][C11][C28] |
| 前提 | 三件原件、传输清单和首次复核输出支撑终态、身份、完整轮次和两栏原值 [C07][C08][C09][C10][C13] |
| 前提 | 本地 P2/T1 记录及设计支撑样本数和两项 r [C16][C24] |
| 前提 | 登记工具及 #3040 支撑甲项验收范围 [C17][C18][C19][C20] |
| 背景和工具 | 派发、验收计划、替身输出、核对器和原日志包装器 [C01][C02][C11][C12][C14][C15][C25][C26] |

共享扫描器从本次 Codex 工具记录的格式投影生成底单，原样附录与 Codex 核对并存。共享扫描不直接支持 Codex 原格式。运行时形成的路径及 SSH 行范围见上表，审计文件中记录覆盖范围。本轮无远端写入、删除或训练控制动作 [C21][C22][C23][C27]。

## 未核范围

checkpoint 内容及实际文件哈希未重算。未重做训练日志验收、评估、打分，也未读取受保护标签。未另行重算 P2/T1，只引用已有记录 [C01][C09][C11][C16][C22]。

```claims
C01 | sha | cl765_cl417_my_terminal_and_handoff/DISPATCH_CL765_CL417_MY_TERMINAL_ORIGINALS.md | 8a3ef613f6109f0b1c17d6a90aa9f5fa87d8cb29d1a97d53c82f8c56f0d24eeb
C02 | sha | cl765_cl417_my_terminal_and_handoff/CLAIMS_DISPATCH_CL765_CL417_MY_TERMINAL_ORIGINALS.txt | 428f082a5c318828cad16fb4552a4ced02c2fd55f532ee6c3d965ff771aa1c87
C03 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3130_10.4.42.241/stdout.txt | 9559e52c843e2aed7cbf6bbf398a7b367c07dc96c778ea4a75a544a4020e746e
C04 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3130_10.4.42.241/meta.json | 8a5247ed62945b4d8ed9e787370b6bc3d715868f2f2140ea2e44e6c829887524
C05 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3131_10.4.42.241/stdout.txt | 03e4ac93218f9342f3870fc6354b978a0631a07a4eb73d356e113de465d58ea4
C06 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3131_10.4.42.241/meta.json | 7bf262d4f66adca97da5828f17d655f3176841bbc756cc9ece462850a08dc1da
C07 | sha | cl765_cl417_my_terminal_and_handoff/originals_3131/terminal.json | f127abe6d512ffb6fff3db580389e2f04349dc697654d17bb0114a17805a61ae
C08 | sha | cl765_cl417_my_terminal_and_handoff/originals_3131/run_record.json | 13ebe8d65664a25d30fea01a75c70d24b6175bdafa90ab8820d4852e31cfd03b
C09 | sha | cl765_cl417_my_terminal_and_handoff/originals_3131/RUN_LINEAGE.jsonl | c641300e5f3cb133f7aeb1c01a688977ca75e525e8dff95ef66bd1f75b8e2da3
C10 | sha | cl765_cl417_my_terminal_and_handoff/originals_3131/SHA256_MANIFEST.json | d396444b8000873c46163ddc5ee17b26aef3be32d186bd22a706910ba04bbff8
C11 | exec | cl765_cl417_my_terminal_and_handoff/read_241_my_terminal_originals_once.sh | 1b466f50757d19e0c3ad3dd19383c0321118ce5fe68c5d23a0b6ab0a6e659062
C12 | exec | cl765_cl417_my_terminal_and_handoff/verify_my_terminal_originals.py | bfd2916af7790f40f923b7d621f0b0cbe6543a402645ec609bdaea931163429d
C13 | sha | cl765_cl417_my_terminal_and_handoff/verify_my_terminal_3131_first.txt | d0f27e5a012ff402af3f00da069eb3a4c0605bdd857aa06f6fdc6ba8024b8bef
C14 | sha | cl765_cl417_my_terminal_and_handoff/ACCEPTANCE_PLAN_CL765.md | 35d453044deb815dbf68de4edc1c17d9735321815a8004b35c2d900873a77493
C15 | sha | cl765_cl417_my_terminal_and_handoff/verify_my_terminal_fixture.txt | 4282ba5d119981afe08ff38bcc1e2fa282a13060fb4aff0a809d40275415c95c
C16 | sha | cl417_exposure_retraining/lists/P1_P2_RESULT.json | 3012b9d0b12479edce7cc24c6979d44719cb14564dc1169c60038ee531fb467d
C17 | exec | cl417_exposure_retraining/checks/20261123_cl612/script/cmp_smoke_cl612_241.sh | d7a272705519bc033d948c81a6153621e52d82a35e9d429b3e17794e66c39972
C18 | exec | cl417_exposure_retraining/checks/20261123_cl612/compare/judge_smoke_cl612_r2.py | 53f5e4d0c4d9a75bafb6d67dc9716bc473d195dd4d2c5bbd24201fc98a8d5775
C19 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3040_10.4.42.241/stdout.txt | 33de72eb9c117bed7cefcdf6d63cd22cf2d4a5c3130a7f80ab3235702a9cdb91
C20 | sha | cl650_cl417_my_launched/comparison_r4_smoke_3040/judge_stdout.txt | 0e3bc6ce1d31fe2cf8b8036a943e1aa2af9d616f664eb9a847929f5ae250e4d2
C21 | sha | cl765_cl417_my_terminal_and_handoff/scope_shared_3131.txt | 8a586b43bc5952d1ccd81f0ef4944a9f8824c80f661c9412184b85f8fb73143e
C22 | sha | cl765_cl417_my_terminal_and_handoff/scope_codex_3131.txt | 3db66ae94bc4b2404219ced2e97beb8f882efeca40ac9be660933764a68ae843
C23 | sha | cl765_cl417_my_terminal_and_handoff/scope_codex_projected_3131.jsonl | c30a94eb74588244b9e8581c7a1dd8688aa746f1db234f145fb3c6f04e8e6b8e
C24 | sha | cl410_rulings_1539_freeze_exposure/EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C25 | exec | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C26 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C27 | exec | cl637_reviewer_tools_v4/scan_session.py | 9b46d3408d719d824a60cd29ccaa2697c0f6b32c646394d31f97895c5f8aec03
C28 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3131_10.4.42.241/stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```
