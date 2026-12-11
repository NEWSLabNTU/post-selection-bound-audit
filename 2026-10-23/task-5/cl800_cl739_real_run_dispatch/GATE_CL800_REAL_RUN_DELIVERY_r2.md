# 把关（r2）：CL800 植入信号对照真实运行交付

级别 3 - 写错的代价是用一份不完整或绑错的运行去读登记读数；恢复途径是无，真实表已读，这一轮只此一次，所以读数之前把运行本身核清。
Action: none
写于 2026-12-02 10:02，审查CL739。对象：报告 [C01]；派发 [C02]；裁定 [C03]。

## 1 结论

接受。驱动退出码 0 [C05]，阶段 0–3 都结束，61 组各 1 次尝试全部 complete，恒等核对全同 [C07]，B = 19 [C08]；取回的 995 个文件我在 PC 上逐个重算摘要，与两边清单都相同。监视的空白与偏离照实记下，都不影响读数（理由见第 3 节）。读数文件 `readout.json` 还没有人打开，下一步由审查方第一次读。

## 2 核对表

| # | 项 | 来源 | 我的核对 | 结果 |
|---|---|---|---|---|
| 1 | 取回完整 | 两份清单 [C04] | 我用脚本比较两份清单：各 995 项、键相同、摘要无一不同；再对本机 995 个文件逐个重算，0 个不符 | 符 |
| 2 | 驱动结束 | `driver_rc.txt` [C05] | 内容 0 | 符 |
| 3 | 各阶段 | `state.json` | 阶段 0–3 都有 end；阶段 1 起止 2026-11-30 11:36:55 至 12-01 07:18:51 | 符 |
| 4 | 组与尝试 | 各组 `STATUS.json` | 我用脚本数：61 组，outcome 全为 complete，每组 1 次尝试，rc 全 0 | 符 |
| 5 | 组数与登记规则 | 补充说明 05 第 3 节 [C06] | 阶段 1 15 组；阶段 2 为抽次 2–19 的两项零档 36 组加抽次 2 的 G_direct 主形式 4 个 Δ 1 组；阶段 3 9 组；合计 61 | 符 |
| 6 | 恒等核对 | `identity_check.json` [C07] | `all_same` = true | 符 |
| 7 | B 的决定 | 选择记录 [C08] 的 `B_decision` | B = 19；E1 = 19.699 h，与第 3 项的阶段 1 起止相符；外推 85.26 h = E1 × 212,120 ÷ 49,010，低于 168 h | 符 |
| 8 | 阶段 0 重跑 | 取回的 `stage0.json` | 摘要 cd3f2dae…，等于签字摘要 | 符 |
| 9 | 访问日志 | 访问日志末尾 | CL800 共 64 行：开始前 1 行、读后登记 61 行（组名无重复）、第一次打开登记 1 行；第一次打开的只有选择记录里的 B 与恒等结果 | 符 |

## 3 监视的空白与偏离

- 恒等组那一段间隔超过 60 s 的 41 处 [N01]：启动后约 5 min 没有轮询；11:41–12:25 间隔 66–68 s（执行方的轮询循环开销，12:25 换成按开始时刻排程的循环后为 59 s 左右）；一次轮询本身 94.7 s；14:18–14:30 断网。其中断网那段正好包住 G_direct 恒等组第 3 节的开始（进程第 10,316.8 s），S 取第一次看到的时刻，按附页只会更晚触发。
- 后果：监视是看门狗失效时的兜底。两个恒等组的看门狗在第 3 节期间都在，第 3 节分别 29.4 s 与 304.4 s 正常完成，没有需要人工结束的情形。空白没有改变任何组的结果或读数。
- 前 44 分钟 66–68 s 的间隔不合裁定的“相邻开始不超过 60 s”，是执行方工具的问题，照实记下。之后每 30 min 一次的阶段里，VPN 与会话退出造成的空白（最长约 4.7 h）都在恒等组之后，驱动不依赖轮询。
- 执行方自己的过程问题（两次在命令行做检查、删去一份自己的失败输出、结束本机自己的轮询进程）：都不涉及 241 与运行。

```claims
C01 | sha | T5\cl800_cl739_real_run_dispatch\REPORT_CL800.md | f08b84e6d4e55a96469dd8e8188286d95ff2264ff9a409c00a4b964384935630
C02 | sha | T5\cl800_cl739_real_run_dispatch\PROMPT_CL800_CL739_REAL_RUN_r2.md | 3428ad0d7f126164df68eff4739f80cd349966e7344759fb0410a74e74066951
C03 | sha | T5\cl800_cl739_real_run_dispatch\RULING_CL800_POLL_AND_START_r2.md | b1577e1e8e3057b7cdfc5fd2ce2ce159cb0bd924a0e761da233572e0e8ab0885
C04 | sha | T5\cl800_cl739_real_run_dispatch\fetch\FETCH_SHA256_LOCAL.txt | 667a9bae1e2e81a91c2c38d147374294b14cfce2f1a8194345d7a802d978be65
C05 | sha | T5\cl800_cl739_real_run_dispatch\fetch\real_v13\driver_rc.txt | 9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa
C06 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | dcd7b4bc21eae945ad4af6d9cb3ef4cf82164aff4f6d9751096ae8035e51a40e
C07 | sha | T5\cl800_cl739_real_run_dispatch\fetch\real_v13\run\identity_check.json | 1a69bc0bd478d09c009b95512f0ab62c498bfc601e82f62f88cecdf196a2ca67
C08 | sha | T5\cl800_cl739_real_run_dispatch\fetch\real_v13\run\driver\selection_record.json | 39b507f23c9e761cb176cb857f0221e0f2183b17f49e876fecae3c0653768d9b
N01 | nocode | a timeline of the executor's monitoring polls taken from its SSH records, not a statement about what the package code does
```
